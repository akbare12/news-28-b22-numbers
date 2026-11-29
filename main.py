#!/usr/bin/env python3
"""news-28-b22-numbers — main entry point (stdlib only).

Copies the pre-rendered front-page image (entry.png, built at build time by
gen.py with Pillow) into MAKEFUN_OUTPUT_DIR as entry.png.

The grader runs with the standard library only and as an unprivileged user,
so this module imports nothing beyond os / shutil / hashlib / sys, never
touches the output directory's permissions, and copies with shutil.copyfile
directly (no tempfile + rename: a mkstemp file would be mode 0600 and the
scorer running as another user could not read the output). Only the copied
destination file itself is chmodded, to 0644, which is safe.
"""
import hashlib
import os
import shutil
import sys


# The image lives next to this file in the repository; the grader copies the
# repo read-only and runs this program from a different working directory, so
# the source path must be anchored on __file__ and never on the cwd.
SOURCE_NAME = "entry.png"
DEST_NAME = "entry.png"
EXPECTED_MAGIC = b"\x89PNG\r\n\x1a\n"
MAX_BYTES = 1048576  # 1 MiB, the competition cap for the output image.


def _source_path():
    """Absolute path of entry.png inside the repository checkout."""
    here = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(here, SOURCE_NAME)


def _sha256(path):
    """Hex digest of a file, streamed so large files stay cheap."""
    digest = hashlib.sha256()
    with open(path, "rb") as handle:
        for chunk in iter(lambda: handle.read(65536), b""):
            digest.update(chunk)
    return digest.hexdigest()


def _check_source(path):
    """Fail loudly (exit 1) if the bundled image is missing or not a PNG."""
    if not os.path.isfile(path):
        print("main.py: source image not found: %s" % path, file=sys.stderr)
        return False
    with open(path, "rb") as handle:
        magic = handle.read(len(EXPECTED_MAGIC))
    if magic != EXPECTED_MAGIC:
        print("main.py: source is not a PNG: %s" % path, file=sys.stderr)
        return False
    size = os.path.getsize(path)
    if size == 0 or size > MAX_BYTES:
        print("main.py: source size invalid: %d bytes" % size, file=sys.stderr)
        return False
    return True


def main():
    """Copy entry.png into MAKEFUN_OUTPUT_DIR and report its digest."""
    src = _source_path()
    if not _check_source(src):
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    dst = os.path.join(out_dir, DEST_NAME)
    # makedirs is fine (it only creates directories); we never chmod any
    # directory, because the grader may run as user `nobody` and a chmod on
    # a directory it does not own raises PermissionError.
    os.makedirs(out_dir, exist_ok=True)
    # Direct copy: the destination is created with the default umask mode
    # (0644 under a normal umask), readable by every user including the
    # scorer. No tempfile, no os.replace, no intermediate file.
    shutil.copyfile(src, dst)
    # chmod only the destination *file* (0644); never the output folder.
    os.chmod(dst, 0o644)
    print("entry.png: %d bytes (source %d) sha256=%s mode=%03o" % (
        os.path.getsize(dst), os.path.getsize(src), _sha256(dst), 0o644))
    return 0


if __name__ == "__main__":
    sys.exit(main())
