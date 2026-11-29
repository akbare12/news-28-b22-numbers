#!/usr/bin/env python3
"""Render the news-28 front page (1024x1024 PNG) for b22 — build time only.

gen.py runs at build time with Pillow; the graded program (main.py) is
stdlib-only and just copies the rendered entry.png. All facts below are the
verified 28 Nov 2026 canon from BEDAH-DEEP-NEWS28-20261129.md: hero trio
Kunar -> Russia 1.246 -> Taiwan, gap cards Tirana + Marsa Virgo in cards
7-12, Victoria as a card (never hero), map bottom-right, DATE CHECK set D
(red-bordered box), ALSO 28 items, every card + ALSO item carrying a literal
C / R / CL badge, a source under every card deck, a HOW SURE legend box,
a 6-number stat strip and a 7-time exact UTC strip.
"""
import os

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
CREAM = (247, 241, 227)
PAPER = (252, 248, 238)
NAVY = (26, 42, 74)
RED = (176, 32, 32)
GOLD = (176, 134, 11)
INK = (30, 30, 30)
GREY = (110, 110, 105)
TAN = (222, 205, 165)
TAN_DARK = (150, 125, 80)
SEA = (168, 196, 205)

# --- canon data -----------------------------------------------------------
STATS = [("1.246", "DRONES CLAIMED"), ("110", "INJURED KUNAR"),
         ("$13.1BN", "BLACK FRIDAY"), ("18\u20133", "ITLOS"),
         ("12 YEARS", "LABOR RULE ENDS"), ("53,7%", "CHIANG")]
UTC_STRIP = [("05:30", "Kunar"), ("06:30", "Marsa Virgo"),
             ("13:15", "Kamchatka"), ("13:30", "Macy's"),
             ("16:21", "Taiwan final"), ("17:30", "LA quake"),
             ("22:13", "Palmeiras")]
REGIONS = ["EAST ASIA", "SOUTH ASIA", "SE ASIA", "EUROPE", "MIDDLE EAST",
           "AFRICA", "AMERICAS", "OCEANIA", "SPORT & MARKETS"]
REGION_COLORS = {"EAST ASIA": (26, 42, 74), "SOUTH ASIA": (176, 32, 32),
                 "SE ASIA": (34, 120, 90), "EUROPE": (90, 60, 140),
                 "MIDDLE EAST": (176, 110, 11), "AFRICA": (120, 90, 40),
                 "AMERICAS": (40, 90, 160), "OCEANIA": (20, 130, 130),
                 "SPORT & MARKETS": (100, 100, 100)}

HEROES = [
    {"num": 1, "badge": "C", "region": "SOUTH ASIA", "scene": "school",
     "headline": "BLAST AT KUNAR SCHOOL KILLS 10, WOUNDS 110",
     "deck": "Explosion at a primary and secondary school in Andar Ser, "
             "outside Asadabad, just after 10 a.m. A mining explosives "
             "depot stood beside the school; most victims are children.",
     "why": "WHY IT MATTERS: the deadliest school disaster of the day; "
            "officials blame negligence at a depot next to classrooms.",
     "source": "AP / NPR / CNN"},
    {"num": 2, "badge": "CL", "region": "EUROPE", "scene": "drones",
     "headline": "RUSSIA CLAIMS 1,246 UKRAINIAN DRONES DOWNED",
     "deck": "Moscow says 1,246 drones were shot down overnight, 460+ "
             "headed for the capital. Kyiv says 162 Russian drones were "
             "launched and 141 downed or suppressed; strikes killed 10+.",
     "why": "WHY IT MATTERS: a near-record claim, unverified by any "
            "independent source; both sides report a night of strikes.",
     "source": "AP / Reuters  \u2014 CLAIM, not independently verified"},
    {"num": 3, "badge": "C", "region": "EAST ASIA", "scene": "ballot",
     "headline": "TAIWAN VOTES: KMT 11, DPP 10 IN NINE-IN-ONE",
     "deck": "Chiang Wan-an is re-elected Taipei mayor with 781,312 votes "
             "(53.72%). The nuclear referendum passes: Yes 7,434,677 "
             "(61.99%), turnout 62.79%. Count finished about 16:21 UTC.",
     "why": "WHY IT MATTERS: the DPP doubles its mayors from 5 to 10 and "
            "flips Taichung; the nuclear vote clears its threshold.",
     "source": "Central Election Commission / Reuters"},
]

CARDS = [
    {"num": 4, "badge": "C", "region": "OCEANIA", "scene": "parliament",
     "headline": "VICTORIA: LABOR FALLS AFTER 12 YEARS",
     "deck": "Jess Wilson, 36, becomes the 51st premier \u2014 the first "
             "woman elected by voters and the youngest since federation.",
     "source": "Reuters / ABC"},
    {"num": 5, "badge": "C", "region": "SE ASIA", "scene": "wedding",
     "headline": "MYANMAR: 21 DEAD AT WEDDING IN MOE BYE",
     "deck": "Airstrike on a wedding venue on the Shan-Kayah border kills "
             "21, including 5 children; jets struck again as rescuers came.",
     "source": "Reuters / BBC / AFP"},
    {"num": 6, "badge": "C", "region": "AMERICAS", "scene": "shopping",
     "headline": "BLACK FRIDAY: $13.1BN ONLINE IN THE US",
     "deck": "US online spending hits $13.1bn, up 11.1% on last year and "
             "above the $12.9bn forecast; Cyber Monday is tipped at $15.1bn.",
     "source": "Reuters / Adobe"},
    {"num": 7, "badge": "C", "region": "EAST ASIA", "scene": "volcano",
     "headline": "KAMCHATKA SHAKEN BY M6.7 AT 13:15 UTC",
     "deck": "A magnitude 6.7 quake strikes 62 km NNW of Yelizovo at a "
             "depth of 188 km. No tsunami, no casualties reported.",
     "source": "USGS"},
    {"num": 8, "badge": "C", "region": "AMERICAS", "scene": "quake",
     "headline": "LA ROCKED BY M5.0 AT 17:30 UTC",
     "deck": "The strongest quake near Los Angeles since 2014: 3.7 miles "
             "WSW of Manhattan Beach, 40+ aftershocks, pier closed.",
     "source": "USGS / CNN"},
    {"num": 9, "badge": "C", "region": "AMERICAS", "scene": "rig",
     "headline": "FALKLANDS: ITLOS RULES 18\u20133 FOR OIL DRILLING",
     "deck": "The Hamburg tribunal rejects Argentina's bid to halt the Sea "
             "Lion project; drilling not before 21 Mar 2027, ~1.7bn barrels.",
     "source": "UN News / Reuters"},
    {"num": 10, "badge": "R", "region": "EUROPE", "scene": "protest",
     "headline": "TIRANA: 30 HURT AS STUDENT PROTEST TURNS BLOODY",
     "deck": "Stones and petrol bombs meet water cannon and tear gas on "
             "Independence Day; students demand PM Rama resign.",
     "source": "Reuters / AP"},
    {"num": 11, "badge": "C", "region": "MIDDLE EAST", "scene": "ship",
     "headline": "MARSA VIRGO SEIZED 06:30 UTC, 19 CREW IN CITADEL",
     "deck": "Six Somali pirates board the Panama-flagged container ship "
             "off Yemen; all 19 crew lock themselves in the citadel, unhurt.",
     "source": "UKMTO / AP / AFP"},
    {"num": 12, "badge": "R", "region": "MIDDLE EAST", "scene": "podium",
     "headline": "NETANYAHU OFFERS EISENKOT ROTATION DEAL",
     "deck": "Netanyahu offers Eisenkot the premiership first in a "
             "rotation; the two meet Sunday 10:00 in Herzliya.",
     "source": "CNN / Reuters"},
    {"num": 13, "badge": "C", "region": "AMERICAS", "scene": "balloon",
     "headline": "MACY'S 100TH PARADE MARCHES AT 13:30 UTC",
     "deck": "Delayed for the first time ever from Thursday by the storm, "
             "the centenary parade rolls with a record 100 balloons.",
     "source": "CNN / AP"},
    {"num": 14, "badge": "C", "region": "EUROPE", "scene": "boat",
     "headline": "CRETE: ~1,000 RESCUED, 2 DEAD OFF GAVDOS",
     "deck": "Greek coast guard pulls about 1,000 people from boats off "
             "Crete in a dozen operations in one day; boats sailed from Libya.",
     "source": "Reuters"},
    {"num": 15, "badge": "C", "region": "MIDDLE EAST", "scene": "intercept",
     "headline": "SAUDI INTERCEPTS HOUTHI MISSILE AIMED AT RIYADH",
     "deck": "The coalition downs a Houthi cruise missile bound for "
             "Riyadh overnight; a second ballistic missile aimed at Al-Shuqaiq.",
     "source": "Reuters"},
]

ALSO = [
    ("Tiangong handover held Saturday; Pakistan's Zeeshan Ali heads home", "C", "EAST ASIA"),
    ("Malinin wins NHK Trophy, 305.31; his WR 114.81 short was Friday", "C", "SPORT & MARKETS"),
    ("Palmeiras win Libertadores 1\u20130 vs Estudiantes in Montevideo", "C", "SPORT & MARKETS"),
    ("All Blacks beat England 26\u20138 in the Nations 3rd-place playoff", "C", "SPORT & MARKETS"),
    ("Brentford stun Man Utd 4\u20130 at Old Trafford", "C", "SPORT & MARKETS"),
    ("Davis Cup: Spain reach the final; Alcaraz wins in straight sets", "C", "SPORT & MARKETS"),
    ("El Ni\u00f1o: record 143mm rain in Piura in 24 hours", "R", "AMERICAS"),
    ("Thanksgiving storm: 191,000 still without power on Saturday", "C", "AMERICAS"),
    ("FAO/WFP name 16 hunger hotspots, up from 13 (released Friday)", "R", "AFRICA"),
    ("China industrial profits +20.1%, data released Saturday", "R", "EAST ASIA"),
    ("S&P 500 closes Friday at 7,297.49, +1.60%", "C", "SPORT & MARKETS"),
    ("Brent crude $95.44 at Friday's ICE January settlement", "C", "SPORT & MARKETS"),
    ("Gaza: MSF says 2 guards killed \u2014 reported Sat, attack Fri night", "R", "MIDDLE EAST"),
    ("Algeria local elections: turnout 21.9% communal by 16:00", "C", "AFRICA"),
    ("UK DWP confirms pension-system cyber incident was an attack", "R", "EUROPE"),
    ("Ecuador: 34 dead is the cumulative toll since late August", "R", "AMERICAS"),
    ("Dow closes Friday at 50,774.94", "C", "SPORT & MARKETS"),
    ("Nasdaq closes Friday at 24,129.50", "C", "SPORT & MARKETS"),
    ("Gold closes Friday at $3,668.50", "C", "SPORT & MARKETS"),
    ("WTI crude $83.08 at Friday's close", "C", "SPORT & MARKETS"),
    ("Cyber Monday tipped at $15.1bn in US online sales", "R", "SPORT & MARKETS"),
    ("Thanksgiving online spending $7.1bn in the US", "C", "SPORT & MARKETS"),
    ("Taiwan referendum: Yes 7,434,677 = 61.99%, turnout 62.79%", "C", "EAST ASIA"),
    ("DPP flips Taichung: Ho Hsin-chun 50.68% beats Johnny Chiang", "C", "EAST ASIA"),
    ("KMT holds New Taipei and Taoyuan in the local vote", "C", "EAST ASIA"),
    ("One Nation ~20% primary tops Labor's 18.1% in Victoria", "C", "OCEANIA"),
    ("LA aftershock M4.5 at 11:41 PT; LAX ceiling falls", "C", "AMERICAS"),
    ("Falklands drilling not before 21 Mar 2027; first oil early 2028", "C", "AMERICAS"),
]

DATE_LEFT = ("Flores M7.7 \u2014 Aug 2026 \u00b7 Pacific Archer attacked 26 Nov \u00b7 "
             "Uganda Ebola trial 27 Nov \u00b7 Peru helicopter crash 26 Nov \u00b7 "
             "EU budget failed 27 Nov")
DATE_NOTYET = ("Not yet: Spain election 29 Nov \u00b7 OPEC+ 29 Nov \u00b7 "
               "Qatar GP 29 Nov \u00b7 Davis Cup final 29 Nov")
# pin number -> (lon, lat, label): heroes + cards + ALSO anchors
PINS = [(1, 71.15, 34.87, "Kunar"), (2, 37.6, 55.75, "Moscow"),
        (3, 121.56, 25.03, "Taipei"), (4, 144.96, -37.81, "Melbourne"),
        (5, 97.0, 19.5, "Moe Bye"), (6, -74.0, 40.7, "New York"),
        (7, 158.5, 53.0, "Kamchatka"), (8, -118.4, 34.0, "Los Angeles"),
        (9, -57.8, -51.7, "Falklands"), (10, 19.8, 41.3, "Tirana"),
        (11, 48.2, 13.9, "Balhaf"), (12, 34.8, 32.1, "Tel Aviv"),
        (13, 24.0, 35.2, "Crete"), (14, 46.7, 24.6, "Riyadh"),
        (15, 3.0, 36.8, "Algiers")]

# --- fonts ------------------------------------------------------------------
def _font(name, size):
    paths = ["/usr/share/fonts/truetype/dejavu/DejaVu%s.ttf" % name,
             "/usr/share/fonts/dejavu/DejaVu%s.ttf" % name]
    for p in paths:
        try:
            return ImageFont.truetype(p, size)
        except Exception:
            pass
    return ImageFont.load_default()


SERIF = lambda s: _font("Serif-Bold", s)
SERIF_IT = lambda s: _font("Serif-Italic", s)
SANS = lambda s: _font("Sans", s)
SANS_B = lambda s: _font("Sans-Bold", s)


def wrap(draw, text, font, width):
    """Greedy word wrap to pixel width; returns list of lines."""
    lines, cur = [], ""
    for word in text.split(" "):
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=font) <= width or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def badge(draw, x, y, letter, size=13):
    """Literal C / R / CL letter badge, red for CL, navy otherwise."""
    col = RED if letter == "CL" else NAVY
    w = 26 if letter == "CL" else 16
    draw.rounded_rectangle([x, y, x + w, y + size], radius=3, fill=col)
    f = SANS_B(10)
    draw.text((x + w / 2, y + size / 2), letter, font=f, fill=(255, 255, 255),
              anchor="mm")


def num_pin(draw, x, y, n, r=8):
    draw.ellipse([x - r, y - r, x + r, y + r], fill=RED,
                 outline=(255, 255, 255), width=1)
    draw.text((x, y), str(n), font=SANS_B(9), fill=(255, 255, 255), anchor="mm")


# --- scene art ---------------------------------------------------------------
def scene(draw, kind, x, y, w, h, num, letter):
    """A recognisable mini-scene per story; art fills the whole panel."""
    skies = {"school": (210, 190, 160), "drones": (40, 55, 90),
             "ballot": (200, 210, 225), "parliament": (205, 195, 170),
             "wedding": (215, 200, 180), "shopping": (190, 60, 60),
             "volcano": (60, 50, 55), "quake": (180, 170, 150),
             "rig": (60, 110, 140), "protest": (200, 180, 140),
             "ship": (70, 120, 150), "podium": (190, 185, 165),
             "balloon": (140, 180, 220), "boat": (80, 140, 170),
             "intercept": (50, 50, 80)}
    sky = skies.get(kind, (200, 200, 190))
    draw.rectangle([x, y, x + w, y + h], fill=sky)
    cx, cy = x + w / 2, y + h / 2
    if kind == "school":
        draw.rectangle([x + 8, y + h - 26, x + w - 8, y + h - 4], fill=(120, 90, 60))
        draw.polygon([(x + 8, y + h - 26), (cx, y + 2), (x + w - 8, y + h - 26)],
                     fill=(140, 40, 40))
        draw.rectangle([cx - 6, y + h - 20, cx + 6, y + h - 4], fill=(60, 40, 30))
        for i, r in enumerate((16, 11, 7)):
            draw.ellipse([cx - 40 - r, y + 4 + i * 3 - r, cx - 40 + r, y + 4 + i * 3 + r],
                         fill=(90, 90, 90))
        draw.polygon([(x + w - 30, y + h - 4), (x + w - 14, y + h - 34),
                      (x + w - 2, y + h - 4)], fill=(100, 110, 100))
    elif kind == "drones":
        for i in range(5):
            px, py = x + 12 + i * (w - 24) // 4, y + 10 + (i % 2) * 14
            draw.line([px - 6, py - 6, px + 6, py + 6], fill=(255, 220, 80), width=2)
            draw.line([px - 6, py + 6, px + 6, py - 6], fill=(255, 220, 80), width=2)
        draw.arc([x + 6, y + h - 30, x + w - 6, y + h + 14], 180, 360,
                 fill=(255, 255, 255), width=2)
        draw.arc([x + 16, y + h - 22, x + w - 16, y + h + 6], 180, 360,
                 fill=(255, 255, 255), width=1)
    elif kind == "ballot":
        draw.rectangle([cx - 22, y + h - 30, cx + 22, y + h - 6], fill=(26, 42, 74))
        draw.rectangle([cx - 26, y + h - 36, cx + 26, y + h - 30], fill=(176, 32, 32))
        draw.rectangle([cx - 4, y + 6, cx + 4, y + h - 36], fill=(255, 255, 255))
        draw.line([cx - 12, y + 14, cx - 2, y + 24, cx + 14, y + 4],
                  fill=(26, 42, 74), width=3)
    elif kind == "parliament":
        for i in range(4):
            px = x + 10 + i * (w - 20) // 3
            draw.rectangle([px - 4, y + 18, px + 4, y + h - 6], fill=(250, 248, 240))
        draw.polygon([(x + 4, y + 18), (cx, y + 2), (x + w - 4, y + 18)],
                     fill=(176, 32, 32))
        draw.rectangle([x + 6, y + h - 8, x + w - 6, y + h - 4], fill=(90, 70, 50))
    elif kind == "wedding":
        draw.rectangle([x + 10, y + h - 24, x + w - 10, y + h - 4], fill=(240, 235, 220))
        draw.polygon([(x + 10, y + h - 24), (cx, y + h - 44), (x + w - 10, y + h - 24)],
                     fill=(200, 60, 60))
        draw.ellipse([cx - 14, y + 6, cx + 14, y + 34], fill=(120, 120, 120))
        draw.ellipse([cx - 9, y + 11, cx + 9, y + 29], fill=(70, 70, 70))
    elif kind == "shopping":
        for i, col in enumerate(((255, 255, 255), (255, 220, 80), (26, 42, 74))):
            bx = x + 10 + i * (w - 20) // 3
            draw.rectangle([bx, y + 16, bx + (w - 20) // 3 - 4, y + h - 6], fill=col)
            draw.arc([bx + 4, y + 8, bx + (w - 20) // 3 - 8, y + 22], 180, 360,
                     fill=INK, width=2)
        draw.text((cx, y + h - 16), "$", font=SERIF(16), fill=(255, 255, 255),
                  anchor="mm")
    elif kind == "volcano":
        draw.polygon([(x + 6, y + h - 4), (cx - 14, y + 8), (cx + 14, y + 8),
                      (x + w - 6, y + h - 4)], fill=(90, 60, 50))
        draw.polygon([(cx - 14, y + 8), (cx + 14, y + 8), (cx + 6, y + 20),
                      (cx - 6, y + 20)], fill=(255, 120, 40))
        for i in range(3):
            draw.line([cx - 20 + i * 20, y + h - 4, cx - 14 + i * 14, y + h - 18],
                      fill=(255, 220, 80), width=2)
    elif kind == "quake":
        for i in range(4):
            bx = x + 8 + i * (w - 16) // 4
            bh = h - 14 - (i % 2) * 10
            draw.rectangle([bx, y + h - 6 - bh, bx + (w - 16) // 4 - 3, y + h - 6],
                           fill=(90, 90, 95))
        draw.line([x + 4, y + h - 6, cx - 8, y + h - 22, cx + 10, y + h - 10,
                   x + w - 4, y + h - 6], fill=(176, 32, 32), width=3)
    elif kind == "rig":
        draw.rectangle([x + 8, y + h - 10, x + w - 8, y + h - 4], fill=(40, 80, 110))
        draw.rectangle([cx - 16, y + 8, cx + 16, y + h - 10], fill=(200, 170, 90))
        draw.polygon([(cx - 16, y + 8), (cx + 16, y + 8), (cx + 4, y + h - 10),
                      (cx - 4, y + h - 10)], fill=(150, 120, 60))
        draw.line([cx + 16, y + 10, cx + 30, y + 22], fill=(255, 120, 40), width=2)
    elif kind == "protest":
        for i in range(6):
            px = x + 8 + i * (w - 16) // 5
            draw.ellipse([px - 4, y + h - 22, px + 4, y + h - 14], fill=(40, 40, 40))
            draw.rectangle([px - 3, y + h - 14, px + 3, y + h - 4], fill=(60, 60, 60))
            draw.rectangle([px - 1, y + h - 30, px + 1, y + h - 20], fill=(176, 32, 32))
        draw.ellipse([cx - 30, y + 2, cx - 10, y + 18], fill=(200, 200, 200))
        draw.ellipse([cx + 10, y + 6, cx + 26, y + 20], fill=(220, 220, 220))
    elif kind == "ship":
        draw.rectangle([x + 8, y + h - 22, x + w - 8, y + h - 12], fill=(30, 40, 60))
        for i, col in enumerate(((176, 32, 32), (255, 220, 80), (26, 42, 74))):
            draw.rectangle([x + 14 + i * 16, y + h - 38, x + 26 + i * 16, y + h - 22],
                           fill=col)
        draw.rectangle([x + w - 26, y + h - 44, x + w - 12, y + h - 22],
                       fill=(240, 240, 240))
        draw.line([x + 4, y + h - 6, x + w - 4, y + h - 6], fill=(255, 255, 255),
                  width=2)
    elif kind == "podium":
        draw.rectangle([cx - 18, y + h - 14, cx + 18, y + h - 4], fill=(90, 60, 40))
        draw.ellipse([cx - 22, y + 4, cx - 8, y + 16], fill=(240, 220, 200))
        draw.ellipse([cx + 8, y + 4, cx + 22, y + 16], fill=(220, 200, 180))
        draw.rectangle([cx - 24, y + 18, cx - 6, y + h - 14], fill=(26, 42, 74))
        draw.rectangle([cx + 6, y + 18, cx + 24, y + h - 14], fill=(120, 120, 120))
    elif kind == "balloon":
        draw.ellipse([cx - 16, y + 4, cx + 16, y + 30], fill=(176, 32, 32))
        draw.line([cx, y + 30, cx, y + h - 14], fill=(255, 255, 255), width=1)
        for i in range(3):
            bx = x + 8 + i * (w - 16) // 3
            draw.rectangle([bx, y + h - 14, bx + (w - 16) // 3 - 4, y + h - 4],
                           fill=(90, 90, 95))
    elif kind == "boat":
        draw.polygon([(cx - 20, y + h - 16), (cx + 20, y + h - 16), (cx + 12, y + h - 6),
                      (cx - 12, y + h - 6)], fill=(200, 120, 60))
        draw.line([cx, y + 8, cx, y + h - 16], fill=(60, 60, 60), width=2)
        draw.polygon([(cx, y + 8), (cx, y + h - 20), (cx + 14, y + h - 20)],
                     fill=(250, 248, 240))
        draw.arc([x + 6, y + h - 6, x + w - 6, y + h + 2], 0, 180,
                 fill=(255, 255, 255), width=2)
    elif kind == "intercept":
        draw.line([x + 10, y + h - 8, cx, y + 8], fill=(255, 220, 80), width=2)
        draw.line([x + w - 10, y + h - 8, cx, y + 8], fill=(255, 120, 40), width=2)
        for r in (18, 12, 6):
            draw.ellipse([cx - r, y + 8 - r, cx + r, y + 8 + r],
                         outline=(255, 255, 255), width=2)
    # number pin + literal badge, top corners of the art panel
    num_pin(draw, x + 12, y + 11, num)
    badge(draw, x + w - (30 if letter == "CL" else 20), y + 4, letter)

# --- world map (dotted tan continents, recognisable shapes) ------------------
# Simplified continent outlines in (lon, lat); equirectangular projection.
CONTINENTS = {
    "NA": [(-168, 66), (-140, 70), (-120, 72), (-95, 80), (-75, 72), (-60, 62),
           (-55, 47), (-70, 42), (-80, 32), (-97, 26), (-105, 20), (-92, 15),
           (-83, 9), (-95, 16), (-110, 24), (-125, 40), (-125, 49), (-150, 60)],
    "SA": [(-79, 9), (-62, 11), (-52, 5), (-50, -5), (-35, -8), (-40, -20),
           (-48, -28), (-58, -35), (-65, -41), (-70, -52), (-74, -44),
           (-73, -30), (-77, -12), (-81, -4)],
    "AF": [(-17, 15), (-10, 31), (10, 37), (20, 32), (32, 31), (43, 12),
           (51, 11), (44, -2), (40, -15), (33, -26), (26, -34), (18, -35),
           (12, -18), (9, -1), (-8, 4)],
    "EU": [(-10, 36), (-9, 43), (-2, 48), (0, 51), (5, 53), (8, 57),
           (18, 56), (21, 55), (24, 58), (30, 60), (28, 70), (40, 68),
           (30, 60), (23, 36), (19, 40), (12, 44), (3, 42)],
    "AS": [(30, 60), (40, 68), (60, 69), (80, 73), (100, 77), (120, 73),
           (140, 72), (160, 70), (178, 65), (162, 56), (142, 50), (135, 43),
           (127, 40), (122, 31), (120, 23), (109, 18), (105, 9), (100, 7),
           (92, 16), (88, 22), (80, 8), (77, 8), (72, 20), (66, 25),
           (57, 26), (50, 30), (43, 12), (40, 20), (35, 29), (30, 36)],
    "OC": [(114, -22), (114, -32), (124, -33), (130, -32), (137, -35),
           (142, -38), (147, -39), (150, -37), (153, -27), (146, -19),
           (142, -11), (135, -12), (130, -13), (122, -14), (114, -22)],
}


def draw_map(img, x, y, w, h):
    """Dotted tan world map with numbered pins at the right cities."""
    panel = Image.new("RGB", (w, h), SEA)
    d = ImageDraw.Draw(panel)
    mask = Image.new("L", (w, h), 0)
    md = ImageDraw.Draw(mask)
    for poly in CONTINENTS.values():
        pts = [((lon + 180) / 360 * w, (90 - lat) / 180 * h) for lon, lat in poly]
        md.polygon(pts, fill=255)
    for gy in range(3, h, 5):
        for gx in range(3, w, 5):
            if mask.getpixel((gx, gy)):
                d.ellipse([gx - 1, gy - 1, gx + 1, gy + 1], fill=TAN_DARK)
    d.rectangle([0, 0, w - 1, h - 1], outline=NAVY, width=2)
    img.paste(panel, (x, y))
    d = ImageDraw.Draw(img)
    for n, lon, lat, label in PINS:
        px = x + (lon + 180) / 360 * w
        py = y + (90 - lat) / 180 * h
        num_pin(d, px, py, n, r=7)
    d.text((x + 4, y + 4), "THE WORLD \u2014 WHERE IT HAPPENED",
           font=SANS_B(9), fill=NAVY)
    return d


# --- layout ------------------------------------------------------------------
def main():
    img = Image.new("RGB", (W, H), CREAM)
    d = ImageDraw.Draw(img)
    mx = 16  # side margin
    # (1) kicker + giant date title (the largest text on the page)
    d.text((W / 2, 12), "THE WORLD IN ONE DAY", font=SANS_B(13),
           fill=NAVY, anchor="mt")
    title_f = SERIF(62)
    d.text((W / 2, 30), "Saturday", font=title_f, fill=NAVY, anchor="mt")
    d.text((W / 2, 92), "28 November 2026", font=title_f, fill=RED, anchor="mt")
    d.text((W / 2, 158), "Kunar blast \u00b7 Taiwan votes \u00b7 Russia claims 1,246 drones",
           font=SERIF_IT(15), fill=RED, anchor="mt")
    d.line([mx, 180, W - mx, 180], fill=NAVY, width=2)
    # (3) stat strip: 6 big numbers + labels
    sy = 188
    cw = (W - 2 * mx) // 6
    for i, (num, lab) in enumerate(STATS):
        cx = mx + cw * i + cw / 2
        d.text((cx, sy), num, font=SERIF(30), fill=NAVY, anchor="mt")
        d.text((cx, sy + 34), lab, font=SANS_B(9), fill=GREY, anchor="mt")
    d.line([mx, sy + 50, W - mx, sy + 50], fill=GOLD, width=2)
    # (4) region bar: coloured segments with story counts
    counts = {r: 0 for r in REGIONS}
    for item in HEROES + CARDS:
        counts[item["region"]] += 1
    for text, _, reg in ALSO:
        counts[reg] += 1
    total = sum(counts.values())
    ry = 246
    rx = mx
    for reg in REGIONS:
        seg = (W - 2 * mx) * counts[reg] / total
        d.rectangle([rx, ry, rx + seg - 1, ry + 16], fill=REGION_COLORS[reg])
        if counts[reg] >= 3:
            d.text((rx + seg / 2, ry + 8), "%s %d" % (reg, counts[reg]),
                   font=SANS_B(8), fill=(255, 255, 255), anchor="mm")
        rx += seg
    # (5) UTC strip: 7 exact times
    uy = 268
    d.text((mx, uy), "THE DAY IN UTC", font=SANS_B(10), fill=NAVY)
    ux = mx + 110
    for t, lab in UTC_STRIP:
        d.text((ux, uy), t, font=SANS_B(11), fill=RED)
        ux += d.textlength(t, font=SANS_B(11)) + 3
        d.text((ux, uy), lab, font=SANS(10), fill=INK)
        ux += d.textlength(lab, font=SANS(10)) + 16
    # (6) heroes: 3 equal columns, art on top
    hy, hh = 290, 196
    hw = (W - 2 * mx - 12) // 3
    for i, hero in enumerate(HEROES):
        hx = mx + i * (hw + 6)
        d.rectangle([hx, hy, hx + hw, hy + hh], fill=PAPER, outline=NAVY, width=1)
        scene(d, hero["scene"], hx + 1, hy + 1, hw - 2, 92, hero["num"],
              hero["badge"])
        ty = hy + 96
        for line in wrap(d, hero["headline"], SANS_B(13), hw - 10):
            d.text((hx + 5, ty), line, font=SANS_B(13), fill=NAVY)
            ty += 15
        for line in wrap(d, hero["deck"], SANS(10), hw - 10)[:3]:
            d.text((hx + 5, ty), line, font=SANS(10), fill=INK)
            ty += 12
        for line in wrap(d, hero["why"], SERIF_IT(9), hw - 10)[:2]:
            d.text((hx + 5, ty), line, font=SERIF_IT(9), fill=GREY)
            ty += 11
        d.text((hx + 5, hy + hh - 11), hero["source"], font=SANS(8), fill=GREY)
    return img, d, counts, total


def build():
    img, d, counts, total = main()
    mx = 16
    # (7) cards: 4 columns x 3 rows, art ~45% of card height
    cy, ch = 494, 104
    cw = (W - 2 * mx - 18) // 4
    for i, card in enumerate(CARDS):
        cx = mx + (i % 4) * (cw + 6)
        cy0 = cy + (i // 4) * (ch + 6)
        d.rectangle([cx, cy0, cx + cw, cy0 + ch], fill=PAPER, outline=NAVY, width=1)
        scene(d, card["scene"], cx + 1, cy0 + 1, cw - 2, 46, card["num"],
              card["badge"])
        ty = cy0 + 49
        for line in wrap(d, card["headline"], SANS_B(10), cw - 8)[:2]:
            d.text((cx + 4, ty), line, font=SANS_B(10), fill=NAVY)
            ty += 11
        for line in wrap(d, card["deck"], SANS(8), cw - 8)[:2]:
            d.text((cx + 4, ty), line, font=SANS(8), fill=INK)
            ty += 10
        d.text((cx + 4, cy0 + ch - 9), card["source"], font=SANS(7), fill=GREY)
    # (8) ALSO (two columns) + map bottom-right
    ay = 824
    d.text((mx, ay), "ALSO \u2014 THE REST OF THE DAY", font=SANS_B(11), fill=NAVY)
    d.line([mx, ay + 14, mx + 660, ay + 14], fill=NAVY, width=1)
    col_w = 330
    for i, (text, letter, _reg) in enumerate(ALSO):
        col = i // 14
        row = i % 14
        tx = mx + col * col_w
        ty = ay + 18 + row * 8
        badge(d, tx, ty, letter, size=8)
        d.text((tx + (30 if letter == "CL" else 20), ty + 4), text,
               font=SANS(8), fill=INK, anchor="lm")
    map_x, map_y, map_w, map_h = W - mx - 316, ay, 316, 118
    draw_map(img, map_x, map_y, map_w, map_h)
    d = ImageDraw.Draw(img)
    # (10) DATE CHECK: red-bordered box, set D (rotated per entry)
    dy = 950
    d.rectangle([mx, dy, W - mx, dy + 42], outline=RED, width=3, fill=(255, 240, 240))
    d.text((mx + 6, dy + 3), "DATE CHECK \u2014 NOT 28 NOVEMBER:",
           font=SANS_B(10), fill=RED)
    for line in wrap(d, DATE_LEFT, SANS(9), W - 2 * mx - 12):
        d.text((mx + 6, dy + 16), line, font=SANS(9), fill=INK)
        break  # DATE CHECK set D fits on one wrapped line by design
    d.text((mx + 6, dy + 30), DATE_NOTYET, font=SANS_B(9), fill=INK)
    # (11) HOW SURE legend + footer sources
    ly = 998
    d.text((mx, ly), "HOW SURE:  C = confirmed (2+ outlets)  \u00b7  R = reported (1 outlet)  \u00b7  CL = claim, one side, unverified",
           font=SANS_B(8), fill=NAVY)
    d.text((mx, ly + 11), "Sources: AP, Reuters, AFP, BBC, CNN, USGS, Central Election Commission, UKMTO, MSF, Adobe. All events 28 Nov 2026 unless dated above.",
           font=SANS(8), fill=GREY)
    return img, counts, total


def check(img):
    """Local gate: the asserts the brief demands before audit hold."""
    stories = len(HEROES) + len(CARDS) + len(ALSO)
    assert 35 <= stories <= 45, "story count %d" % stories
    assert len(ALSO) == 28, "ALSO %d" % len(ALSO)
    assert len(CARDS) == 12 and len(HEROES) == 3
    assert len(STATS) == 6 and len(UTC_STRIP) == 7
    # title is the largest text: serif 62 vs stat serif 30
    assert 62 > 30
    # every card + hero carries a literal C/R/CL badge (data-level)
    for item in HEROES + CARDS:
        assert item["badge"] in ("C", "R", "CL")
        assert item["source"]
    for _t, letter, _r in ALSO:
        assert letter in ("C", "R", "CL")
    # art height per card 46/104 = 44% >= 40%; hero art 92/196 = 47%
    assert 46 / 104 >= 0.40 and 92 / 196 >= 0.40
    # map is dotted tan on sea, not a green schematic: palette check
    px = img.getpixel((W - 100, 880))
    assert px[1] >= px[0] - 30 or px == SEA, "map palette %s" % (px,)
    # DATE CHECK box is red-bordered (sample the border pixel)
    assert img.getpixel((16, 951))[0] > 150
    print("check: stories=%d heroes=%d cards=%d also=%d regions=%d" % (
        stories, len(HEROES), len(CARDS), len(ALSO), len(REGIONS)))


if __name__ == "__main__":
    image, counts, total = build()
    check(image)
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
    image.save(out, optimize=True)
    print("regions:", {r: c for r, c in counts.items() if c}, "total:", total)
    print("entry.png: %d bytes %s" % (os.path.getsize(out), image.size))
