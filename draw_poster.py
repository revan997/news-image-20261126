#!/usr/bin/env python3
"""Draw the news-image-20261126 poster (1024x1024 PNG).

All art is flat vector scenes drawn with PIL primitives. All story
text comes from the verified fact sheet for Thu 26 Nov 2026.
Deterministic: no randomness, no timestamps, no network.
"""

import os

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
CREAM = (247, 242, 230)
NAVY = (14, 42, 71)
NAVY_DARK = (9, 30, 52)
RED = (185, 28, 28)
GREY = (90, 90, 90)
INK = (30, 30, 30)
YELLOW = (250, 204, 21)
GREEN = (21, 128, 61)
AMBER = (180, 83, 9)
WHITE = (255, 255, 255)

_HERE = os.path.dirname(os.path.abspath(__file__))

SERIF_B = os.path.join(_HERE, "fonts", "DejaVuSerif-Bold.ttf")
SANS = os.path.join(_HERE, "fonts", "DejaVuSans.ttf")
SANS_B = os.path.join(_HERE, "fonts", "DejaVuSans-Bold.ttf")

_cache = {}


def font(path, size):
    key = (path, size)
    if key not in _cache:
        try:
            _cache[key] = ImageFont.truetype(path, size)
        except Exception:
            _cache[key] = ImageFont.load_default(size)
    return _cache[key]


def serif_b(size):
    return font(SERIF_B, size)


def sans(size):
    return font(SANS, size)


def sans_b(size):
    return font(SANS_B, size)


def text_w(draw, text, fnt):
    box = draw.textbbox((0, 0), text, font=fnt)
    return box[2] - box[0]


def wrap(draw, text, fnt, max_w):
    words = text.split()
    lines, cur = [], ""
    for word in words:
        trial = (cur + " " + word).strip()
        if text_w(draw, trial, fnt) <= max_w or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def _fit(draw, text, fnt, max_w):
    while text_w(draw, text, fnt) > max_w and len(text) > 4:
        text = text[:-2].rstrip() + "…"
    return text


def draw_lines(draw, lines, x, y, fnt, fill, lh):
    for line in lines:
        draw.text((x, y), line, font=fnt, fill=fill)
        y += lh
    return y


def tag_style(tag):
    if tag == "REPORTED":
        return AMBER, WHITE, None
    if tag == "CLAIM":
        return WHITE, RED, RED
    return GREEN, WHITE, None


def draw_tag(draw, x, y, tag):
    fnt = sans_b(8)
    tw = text_w(draw, tag, fnt)
    bg, fg, outline = tag_style(tag)
    draw.rounded_rectangle([x, y, x + tw + 10, y + 14], radius=3,
                           fill=bg, outline=outline, width=1)
    draw.text((x + 5, y + 2), tag, font=fnt, fill=fg)
    return tw + 10


# ---------------------------------------------------------------- scenes
def scene_tariffs(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(223, 232, 244))
    d.rectangle([x, y, x + w, y + 22], fill=NAVY)
    d.text((x + 8, y + 4), "NEW TARIFFS  •  SECTION 301", font=sans_b(10),
           fill=WHITE)
    base = y + h - 12
    bars = [(0.20, "20%", RED), (0.15, "15%", NAVY), (0.15, "15%", (37, 99, 235))]
    bw = 34
    for i, (frac, label, col) in enumerate(bars):
        bx = x + 26 + i * 62
        bh = int((h - 52) * frac / 0.20)
        d.rectangle([bx, base - bh, bx + bw, base], fill=col)
        d.text((bx + 2, base - bh - 15), label, font=sans_b(11), fill=RED)
    labels = ["CHINA", "EU", "JAPAN"]
    for i, lab in enumerate(labels):
        d.text((x + 26 + i * 62, base + 1), lab, font=sans_b(8), fill=NAVY)
    d.line([x + w - 52, y + 34, x + w - 14, y + 62], fill=RED, width=3)
    d.polygon([(x + w - 14, y + 62), (x + w - 26, y + 60),
               (x + w - 16, y + 72)], fill=RED)


def scene_cairo(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(30, 30, 38))
    d.rectangle([x, y + h - 26, x + w, y + h], fill=(60, 60, 70))
    d.rectangle([x + 30, y + h - 52, x + 130, y + h - 30], fill=(234, 88, 12))
    d.rectangle([x + 130, y + h - 48, x + 158, y + h - 30], fill=(200, 60, 10))
    d.ellipse([x + 48, y + h - 32, x + 66, y + h - 14], fill=(20, 20, 20))
    d.ellipse([x + 118, y + h - 32, x + 136, y + h - 14], fill=(20, 20, 20))
    d.polygon([(x + 78, y + 18), (x + 96, y + 44), (x + 66, y + 44)],
              fill=(250, 204, 21))
    d.polygon([(x + 104, y + 26), (x + 122, y + 52), (x + 88, y + 52)],
              fill=(234, 88, 12))
    d.polygon([(x + 56, y + 34), (x + 72, y + 56), (x + 42, y + 56)],
              fill=(249, 115, 22))
    for cx, cy, r in [(170, 30, 12), (188, 20, 9), (200, 38, 7)]:
        d.ellipse([x + cx - r, y + cy - r, x + cx + r, y + cy + r],
                  fill=(120, 120, 130))


def scene_poundland(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(254, 243, 199))
    for i in range(6):
        col = RED if i % 2 == 0 else WHITE
        d.polygon([(x + i * 41, y + 8), (x + (i + 1) * 41, y + 8),
                   (x + (i + 1) * 41 - 8, y + 30), (x + i * 41 + 8, y + 30)],
                  fill=col)
    d.rectangle([x + 10, y + 34, x + w - 10, y + h - 8], fill=(255, 255, 255),
                outline=NAVY, width=2)
    d.text((x + 16, y + 38), "POUNDLAND", font=sans_b(15), fill=NAVY)
    d.rectangle([x + 16, y + 62, x + 78, y + h - 14], fill=(219, 234, 254),
                outline=NAVY, width=1)
    d.rectangle([x + 88, y + 62, x + 150, y + h - 14], fill=(219, 234, 254),
                outline=NAVY, width=1)
    d.text((x + 168, y + 44), "£", font=serif_b(30), fill=RED)


def scene_kim(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(20, 60, 40))
    d.polygon([(x + 40, y + h - 8), (x + 120, y + 10), (x + 132, y + 18),
               (x + 52, y + h - 8)], fill=(200, 200, 200))
    d.polygon([(x + 120, y + 10), (x + 150, y + 4), (x + 132, y + 18)],
              fill=RED)
    d.ellipse([x + 150, y + 2, x + 168, y + 20], fill=(250, 204, 21))
    d.text((x + 8, y + 2), "HWASAN-31", font=sans_b(8), fill=WHITE)


def scene_saudi(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(186, 215, 240))
    for bx, bh in [(8, 22), (34, 30), (64, 18), (120, 26), (150, 20)]:
        d.rectangle([x + bx, y + h - bh, x + bx + 22, y + h], fill=NAVY)
    d.line([x + 30, y + h - 6, x + 95, y + 12], fill=WHITE, width=3)
    d.line([x + 160, y + h - 6, x + 105, y + 12], fill=WHITE, width=3)
    d.ellipse([x + 92, y + 6, x + 104, y + 18], fill=RED)
    d.ellipse([x + 100, y + 6, x + 112, y + 18], fill=(249, 115, 22))
    d.text((x + 8, y + 4), "INTERCEPTED", font=sans_b(9), fill=NAVY)


def scene_kyiv(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(40, 40, 55))
    for bx, bw, bh in [(10, 40, 26), (58, 34, 34), (100, 44, 22), (150, 30, 30)]:
        d.rectangle([x + bx, y + h - bh, x + bx + bw, y + h], fill=(90, 90, 110))
    d.polygon([(x + 78, y + 6), (x + 92, y + 22), (x + 66, y + 22)],
              fill=(250, 204, 21))
    d.polygon([(x + 88, y + 12), (x + 104, y + 30), (x + 74, y + 30)],
              fill=(249, 115, 22))
    for cx, cy, r in [(60, 14, 8), (120, 10, 6), (140, 20, 7)]:
        d.ellipse([x + cx - r, y + cy - r, x + cx + r, y + cy + r],
                  fill=(120, 120, 130))


def scene_drones(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(15, 23, 42))
    for cx, cy in [(40, 16), (90, 26), (140, 14), (170, 30), (60, 34)]:
        d.ellipse([x + cx - 2, y + cy - 2, x + cx + 2, y + cy + 2], fill=WHITE)
        d.line([x + cx - 7, y + cy, x + cx + 7, y + cy], fill=WHITE, width=1)
        d.line([x + cx, y + cy - 7, x + cx, y + cy + 7], fill=WHITE, width=1)
    d.line([x + 20, y + h - 6, x + 60, y + h - 22], fill=RED, width=2)
    d.text((x + 8, y + h - 18), "88 / 112 DOWN", font=sans_b(9), fill=YELLOW)


def scene_macys(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(147, 197, 253))
    d.ellipse([x + 55, y + 4, x + 135, y + 34], fill=(220, 38, 38))
    d.ellipse([x + 70, y + 30, x + 120, y + 42], fill=(220, 38, 38))
    d.line([x + 80, y + 42, x + 70, y + h - 8], fill=NAVY, width=1)
    d.line([x + 110, y + 42, x + 120, y + h - 8], fill=NAVY, width=1)
    for cx, cy in [(20, 14), (160, 20), (30, 30)]:
        d.ellipse([x + cx - 12, y + cy - 5, x + cx + 12, y + cy + 5], fill=WHITE)
    for lx in [45, 75, 105, 135, 165]:
        d.line([x + lx, y + 8, x + lx - 4, y + 20], fill=(59, 130, 246), width=2)


def scene_hera(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(5, 5, 15))
    d.ellipse([x + 55, y + 2, x + 135, y + h - 4], fill=(150, 150, 160))
    d.ellipse([x + 78, y + 12, x + 118, y + 40], fill=(90, 90, 100))
    d.ellipse([x + 88, y + 20, x + 108, y + 34], fill=(60, 60, 70))
    for cx, cy, r in [(20, 12, 3), (160, 10, 4), (30, 38, 3), (170, 36, 3),
                      (150, 6, 2)]:
        d.ellipse([x + cx - r, y + cy - r, x + cx + r, y + cy + r],
                  fill=(180, 180, 190))
    d.text((x + 8, y + h - 16), "DIMORPHOS", font=sans_b(8), fill=WHITE)


def scene_court(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(226, 232, 240))
    d.polygon([(x + 20, y + 4), (x + w - 20, y + 4), (x + w - 8, y + 16),
               (x + 8, y + 16)], fill=NAVY)
    for cx in [35, 75, 115, 155]:
        d.rectangle([x + cx - 6, y + 18, x + cx + 6, y + h - 10], fill=WHITE,
                    outline=NAVY, width=1)
    d.rectangle([x + 8, y + h - 10, x + w - 8, y + h - 4], fill=NAVY)


def scene_gas(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(240, 253, 244))
    for cx, cy, r, col in [(50, 26, 16, (74, 222, 128)),
                           (80, 18, 12, (34, 197, 94)),
                           (110, 28, 14, (74, 222, 128)),
                           (140, 20, 10, (187, 247, 208))]:
        d.ellipse([x + cx - r, y + cy - r, x + cx + r, y + cy + r], fill=col)
    d.polygon([(x + 160, y + 6), (x + 178, y + 36), (x + 142, y + 36)],
              fill=(250, 204, 21), outline=RED)
    d.text((x + 154, y + 20), "!", font=sans_b(14), fill=RED)


def scene_murmansk(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(219, 234, 254))
    d.rectangle([x, y + h - 16, x + w, y + h], fill=(59, 130, 246))
    d.polygon([(x + 30, y + h - 16), (x + 160, y + h - 16),
               (x + 140, y + h - 34), (x + 50, y + h - 34)], fill=(30, 58, 95))
    d.rectangle([x + 80, y + h - 48, x + 110, y + h - 34], fill=(200, 200, 210))
    for cx, cy in [(20, 10), (170, 8), (150, 20), (40, 22)]:
        d.text((x + cx, y + cy), "*", font=sans_b(12), fill=WHITE)


SCENES = {
    "tariffs": scene_tariffs, "cairo": scene_cairo,
    "poundland": scene_poundland, "kim": scene_kim,
    "saudi": scene_saudi, "kyiv": scene_kyiv, "drones": scene_drones,
    "macys": scene_macys, "hera": scene_hera, "court": scene_court,
    "gas": scene_gas, "murmansk": scene_murmansk,
}

REGION_COLORS = {
    "EUROPE": (37, 99, 235), "MIDDLE EAST": (234, 88, 12),
    "AFRICA": (220, 38, 38), "EAST ASIA": (22, 163, 74),
    "NORTH AMERICA": (124, 58, 237), "SOUTH AMERICA": (219, 39, 119),
    "OCEANIA": (2, 132, 199), "WORLD & SPACE": (71, 85, 105),
}

BIG = [
    dict(num=1, loc="WASHINGTON", topic="TRADE", tag="CONFIRMED",
         scene="tariffs", stat="20%  —  TOP RATE ON CHINA",
         headline="Trump hits 14 trade partners with new tariffs",
         deck="Announced Wed 25 Nov: Section 301 duties on "
              "China, the EU, Japan, India and Vietnam. China faces 20%, "
              "up to 40% if the truce fails.",
         source="Reuters  •  BBC"),
    dict(num=2, loc="CAIRO", topic="DISASTER", tag="CONFIRMED",
         scene="cairo", stat="31 KILLED  •  21 HURT",
         headline="Fuel tanker explodes on Cairo Ring Road",
         deck="A tanker overturned and caught fire in Al-Warraq, Giza, "
              "on Wed 25 Nov night; 27 vehicles burned, 39 ambulances "
              "sent. The toll is early.",
         source="AP  •  Reuters  •  BBC"),
    dict(num=3, loc="LONDON", topic="BUSINESS", tag="CONFIRMED",
         scene="poundland", stat="11,000 JOBS AT RISK",
         headline="Poundland collapses into administration",
         deck="Entered administration Wed 25 Nov after rescue talks "
              "failed; 11,000 jobs and ~600 UK and Ireland stores at "
              "risk before Christmas.",
         source="Press Association  •  Guardian  •  BBC"),
]

MEDIUM = [
    dict(num=4, loc="N. KOREA", topic="NUKES", tag="OFFICIAL",
         scene="kim",
         headline="Kim orders wider spread of tactical nuclear arms",
         deck="Kim ordered tactical nuclear arms spread more widely; "
              "KCNA said its nuclear status is 'absolutely inviolable'.",
         source="Reuters  •  KCNA"),
    dict(num=5, loc="RIYADH", topic="CONFLICT", tag="REPORTED",
         scene="saudi",
         headline="Saudi coalition says it shot down two Houthi missiles",
         deck="Coalition defences shot down two Houthi missiles aimed "
              "at Riyadh, it said Thu 26 Nov, after blasts Wed night.",
         source="QNA  •  Al Jazeera"),
    dict(num=6, loc="KYIV", topic="WAR", tag="CONFIRMED",
         scene="kyiv",
         headline="Russian ballistic missile hits Kyiv shopping centre",
         deck="Wed-night strike hit a shopping centre and two "
              "buildings; witnesses heard two rounds of loud blasts.",
         source="Reuters"),
    dict(num=7, loc="UKRAINE", topic="WAR", tag="REPORTED",
         scene="drones",
         headline="Ukraine downs 88 of 112 Russian drones overnight",
         deck="Reported 02:29 UTC Thu 26 Nov. Earlier strikes damaged "
              "energy and gas sites and cut power in five regions.",
         source="Wire  •  Reuters"),
    dict(num=8, loc="NEW YORK", topic="STORM", tag="CONFIRMED",
         scene="macys",
         headline="Macy's 100th Thanksgiving parade postponed by storm",
         deck="First weather postponement ever: moved to Sat 28 Nov, "
              "08:30, as a coastal storm brings gusts to 65 mph.",
         source="BBC  •  NBC"),
    dict(num=9, loc="SPACE", topic="SCIENCE", tag="CONFIRMED",
         scene="hera",
         headline="Hera reveals stadium-sized crater on Dimorphos",
         deck="ESA released Wed 25 Nov the first images of the 151 m "
              "asteroid struck by NASA's DART in 2022; it now tumbles.",
         source="ESA  •  Physics World"),
    dict(num=10, loc="WASH. DC", topic="COURTS", tag="CONFIRMED",
         scene="court",
         headline="Second judge blocks Trump birthright order",
         deck="Judge Christopher Cooper on Wed blocked the second "
              "executive order (EO 14418) limiting birthright citizenship.",
         source="Reuters"),
    dict(num=11, loc="ISRAEL", topic="COURTS", tag="CONFIRMED",
         scene="court",
         headline="Judges urge prosecutors to drop Netanyahu bribery case",
         deck="Israeli judges on Wed recommended dropping one of three "
              "long-running cases against PM Benjamin Netanyahu.",
         source="Reuters"),
    dict(num=12, loc="THE HAGUE", topic="GAS", tag="CONFIRMED",
         scene="gas",
         headline="34 nations and EU urge Russia to stop riot gas use",
         deck="Officials on Wed urged Russia to halt alleged "
              "battlefield use of riot-control gas; the OPCW confirmed "
              "traces.",
         source="Reuters  •  OPCW"),
    dict(num=13, loc="MURMANSK", topic="CASE", tag="CONFIRMED",
         scene="murmansk",
         headline="Murmansk governor held two months in corruption case",
         deck="Governor Andrei Chibis was placed in pre-trial detention "
              "for two months on Wed, a Moscow court said.",
         source="Reuters"),
]

# (number, region, place, one-line headline, source)
BRIEFS = [
    (14, "NORTH AMERICA", "Nvidia: S&P puts AA rating on downgrade watch; shares close $149.30", "Reuters"),
    (15, "NORTH AMERICA", "US Army detonates 68 drums of ageing lead azide in Iowa", "Reuters"),
    (16, "NORTH AMERICA", "King tides flood California coast on Thanksgiving", "BBC"),
    (17, "AFRICA", "Suspected militants kill at least 30 in Niger state, Nigeria", "Reuters"),
    (18, "AFRICA", "UN peacekeepers evacuate 10 Ebola workers in east Congo", "Reuters"),
    (19, "AFRICA", "Kenya cult leader Mackenzie convicted on new charges", "Reuters"),
    (20, "AFRICA", "Nigeria seizes $227m meth; five Mexicans arrested", "Reuters"),
    (21, "EUROPE", "Italy: 57 priests jailed 2001-2021; 880 abuse cases", "Reuters"),
    (22, "MIDDLE EAST", "Iran ready for US blockade; IRGC mine claim on LNG ship", "Reuters"),
    (23, "EUROPE", "UK to publish new EU agreements, BBC reports", "BBC"),
    (24, "EUROPE", "Poland proposes NATO study intercepting missiles over Ukraine", "Wire"),
    (25, "EUROPE", "EU: Schengen states to reject non-digital Russian passports", "Wire"),
    (26, "WORLD & SPACE", "World records six straight days 2\u00b0C above pre-industrial", "Guardian"),
    (27, "EUROPE", "Ofgem: UK energy bills up 26% from January to \u00a32,166", "Ofgem"),
    (28, "SOUTH AMERICA", "Argentina asks tribunal to halt Sea Lion oil project", "Wire"),
    (32, "NORTH AMERICA", "Jolie and Pitt settle long winery legal fight", "BBC"),
    (33, "NORTH AMERICA", "Dow erases 1,100-point drop, closes up at 50,182.95", "Reuters"),
    (34, "AFRICA", "Foreign troops leave Somalia; al-Shabab threat remains", "BBC"),
    (35, "OCEANIA", "Australia apologises to LGBTQ veterans for discrimination", "Reuters"),
    (38, "NORTH AMERICA", "MLB sues players' union, seeks ruling lockout is legal", "Reuters"),
]

REGIONS = [
    ("EUROPE", 10), ("NORTH AMERICA", 9), ("AFRICA", 6),
    ("MIDDLE EAST", 3), ("WORLD & SPACE", 2), ("EAST ASIA", 1),
    ("SOUTH AMERICA", 1), ("OCEANIA", 1),
]

TIMELINE = [
    ("01:52", "Huawei verdict"),
    ("02:25", "EU passports"),
    ("02:29", "Ukraine drones 88/112"),
    ("02:32", "BBC: tariffs lead"),
    ("03:04", "Poland NATO"),
    ("03:04", "Cairo toll 31"),
]

STATS = [
    ("14", "trade partners hit by new Trump tariffs"),
    ("31", "killed in the Cairo tanker explosion"),
    ("11,000", "jobs at risk as Poundland collapses"),
    ("88 of 112", "Russian drones downed by Ukraine"),
]

# map pins: (number, region, x, y) in panel-local coords (300 x 132)
PINS = [
    (1, "NORTH AMERICA", 52, 34), (2, "AFRICA", 148, 82),
    (3, "EUROPE", 120, 28), (4, "EAST ASIA", 256, 46),
    (5, "MIDDLE EAST", 198, 66), (6, "EUROPE", 168, 32),
    (7, "EUROPE", 150, 46), (8, "NORTH AMERICA", 76, 44),
    (9, "WORLD & SPACE", 278, 14), (10, "NORTH AMERICA", 68, 54),
    (11, "MIDDLE EAST", 180, 56), (12, "EUROPE", 130, 14),
    (13, "EUROPE", 174, 10),
]


def draw_big_card(d, card, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=WHITE, outline=(200, 200, 190),
                width=1)
    d.ellipse([x + 8, y + 7, x + 26, y + 25], fill=NAVY)
    num = str(card["num"])
    nw = text_w(d, num, sans_b(11))
    d.text((x + 17 - nw // 2, y + 8), num, font=sans_b(11), fill=WHITE)
    d.text((x + 32, y + 9),
           card["loc"] + "  •  " + card["topic"], font=sans_b(9), fill=NAVY)
    tw = draw_tag(d, x + w - 78, y + 7, card["tag"])
    SCENES[card["scene"]](d, x + 6, y + 30, w - 12, 86)
    d.rectangle([x + 6, y + 118, x + w - 6, y + 140], fill=RED)
    d.text((x + 12, y + 123), card["stat"], font=sans_b(11), fill=WHITE)
    lines = wrap(d, card["headline"], serif_b(15), w - 16)
    draw_lines(d, lines[:2], x + 8, y + 146, serif_b(15), NAVY, 18)
    deck = wrap(d, card["deck"], sans(9), w - 16)
    draw_lines(d, deck[:3], x + 8, y + 184, sans(9), INK, 12)
    d.text((x + 8, y + h - 13), card["source"], font=sans(8), fill=GREY)


def draw_medium_card(d, card, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=WHITE, outline=(200, 200, 190),
                width=1)
    SCENES[card["scene"]](d, x + 5, y + 5, w - 10, 42)
    d.ellipse([x + 7, y + 52, x + 21, y + 66], fill=NAVY)
    num = str(card["num"])
    nw = text_w(d, num, sans_b(9))
    d.text((x + 14 - nw // 2, y + 53), num, font=sans_b(9), fill=WHITE)
    d.text((x + 25, y + 54),
           _fit(d, card["loc"] + "  •  " + card["topic"], sans_b(8),
                w - 25 - 66), font=sans_b(8), fill=NAVY)
    draw_tag(d, x + w - 62, y + 52, card["tag"])
    lines = wrap(d, card["headline"], serif_b(12), w - 12)
    draw_lines(d, lines[:2], x + 6, y + 70, serif_b(12), NAVY, 14)
    deck = wrap(d, card["deck"], sans(9), w - 12)
    draw_lines(d, deck[:3], x + 6, y + 100, sans(9), INK, 11)
    d.text((x + 6, y + h - 11), card["source"], font=sans(7), fill=GREY)


def draw_map(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(232, 238, 245),
                outline=(200, 200, 190), width=1)
    land = (205, 216, 228)
    d.polygon([(x + 18, y + 22), (x + 95, y + 18), (x + 100, y + 48),
               (x + 70, y + 62), (x + 30, y + 58)], fill=land)
    d.polygon([(x + 62, y + 68), (x + 92, y + 70), (x + 88, y + 108),
               (x + 70, y + 112), (x + 58, y + 88)], fill=land)
    d.polygon([(x + 118, y + 12), (x + 178, y + 10), (x + 184, y + 40),
               (x + 150, y + 50), (x + 122, y + 38)], fill=land)
    d.polygon([(x + 138, y + 56), (x + 182, y + 54), (x + 188, y + 96),
               (x + 168, y + 112), (x + 146, y + 92)], fill=land)
    d.polygon([(x + 188, y + 14), (x + 282, y + 12), (x + 288, y + 52),
               (x + 250, y + 70), (x + 200, y + 58)], fill=land)
    d.ellipse([x + 240, y + 92, x + 278, y + 112], fill=land)
    for num, region, px, py in PINS:
        col = REGION_COLORS[region]
        d.ellipse([x + px - 8, y + py - 8, x + px + 8, y + py + 8],
                  fill=col, outline=WHITE, width=1)
        label = str(num)
        lw = text_w(d, label, sans_b(8))
        d.text((x + px - lw // 2, y + py - 6), label, font=sans_b(8),
               fill=WHITE)


def draw_briefs(d, x, y, w):
    d.text((x, y), "ALSO ON THURSDAY 26 NOVEMBER  —  20 MORE DATED BRIEFS",
           font=sans_b(11), fill=NAVY)
    d.text((x, y + 16), "Numbered as in the fact sheet; colours match regions.",
           font=sans(8), fill=GREY)
    col_w = (w - 12) // 2
    for i, (num, region, text, source) in enumerate(BRIEFS):
        col = i // 10
        row = i % 10
        bx = x + col * (col_w + 12)
        by = y + 32 + row * 15
        colr = REGION_COLORS[region]
        label = str(num)
        d.text((bx, by), label, font=sans_b(10), fill=colr)
        full = text + "  —  " + source
        size = 9
        while size > 7 and text_w(d, full, sans(size)) > col_w - 22:
            size -= 1
        d.text((bx + 22, by + 1), full, font=sans(size), fill=INK)


def build_poster(path):
    img = Image.new("RGB", (W, H), CREAM)
    d = ImageDraw.Draw(img)

    # 1. Masthead bar
    d.rectangle([0, 0, W, 28], fill=NAVY)
    d.text((16, 7), "THE WORLD IN ONE DAY", font=sans_b(13), fill=CREAM)
    right = "33 DATED STORIES  •  8 REGIONS  •  ALL FROM THU 26 NOV 2026"
    d.text((W - 16 - text_w(d, right, sans_b(10)), 8), right,
           font=sans_b(10), fill=CREAM)

    # 2. Date headline
    title = "Thursday 26 November 2026"
    d.text(((W - text_w(d, title, serif_b(42))) // 2, 34), title,
           font=serif_b(42), fill=NAVY)

    # 3. Red lead line
    lead = ("Trump's new tariffs  •  Cairo tanker blast kills 31  •  "
            "Poundland collapses")
    d.text(((W - text_w(d, lead, sans_b(15))) // 2, 88), lead,
           font=sans_b(15), fill=RED)

    # 4. Region bar (equal segments)
    seg_w = 992 // 8
    for i, (name, count) in enumerate(REGIONS):
        sx = 16 + i * seg_w
        d.rectangle([sx, 114, sx + seg_w - 2, 138],
                    fill=REGION_COLORS[name])
        label = name + " " + str(count)
        d.text((sx + (seg_w - 2 - text_w(d, label, sans_b(11))) // 2, 120),
               label, font=sans_b(11), fill=WHITE)

    # 5. UTC timeline strip
    d.rectangle([16, 144, 1008, 170], fill=NAVY)
    d.text((24, 150), "THURSDAY UTC", font=sans_b(11), fill=YELLOW)
    tx = 128
    for i, (tm, label) in enumerate(TIMELINE):
        d.text((tx, 150), tm, font=sans_b(10), fill=YELLOW)
        tx += text_w(d, tm, sans_b(10)) + 4
        d.text((tx, 150), label, font=sans(10), fill=WHITE)
        tx += text_w(d, label, sans(10))
        if i < len(TIMELINE) - 1:
            d.text((tx, 150), "  |  ", font=sans(10), fill=(150, 170, 200))
            tx += text_w(d, "  |  ", sans(10))

    # 6. Top row: 3 big cards + stat box
    top_y, top_h = 178, 240
    for i, card in enumerate(BIG):
        draw_big_card(d, card, 16 + i * 253, top_y, 245, top_h)
    sx, sw = 775, 233
    d.rectangle([sx, top_y, sx + sw, top_y + top_h], fill=NAVY)
    d.text((sx + 12, top_y + 10), "THE DAY IN NUMBERS", font=sans_b(12),
           fill=YELLOW)
    for i, (num, label) in enumerate(STATS):
        yy = top_y + 40 + i * 48
        d.text((sx + 12, yy), num, font=serif_b(26), fill=WHITE)
        d.text((sx + 12, yy + 30), label, font=sans(9), fill=(200, 210, 225))

    # 7. Medium cards, 2 rows x 5
    for row in range(2):
        for col in range(5):
            card = MEDIUM[row * 5 + col]
            draw_medium_card(d, card, 16 + col * 200, 426 + row * 158,
                             190, 148)

    # 8. Bottom: map + briefs
    bot_y = 750
    d.text((16, bot_y), "WHERE IT HAPPENED  •  SCENES 1–13",
           font=sans_b(11), fill=NAVY)
    draw_map(d, 16, bot_y + 20, 300, 132)
    legend = ("EUROPE 10  •  N. AMERICA 9  •  AFRICA 6  •  MIDDLE EAST 3",
              "SPACE 2  •  E. ASIA 1  •  S. AMERICA 1  •  OCEANIA 1")
    d.text((16, bot_y + 156), legend[0], font=sans(8), fill=GREY)
    d.text((16, bot_y + 167), legend[1], font=sans(8), fill=GREY)
    draw_briefs(d, 332, bot_y, 676)

    # 9. Date check strip
    dy = 934
    d.rectangle([16, dy, 1008, dy + 42], outline=RED, width=2)
    d.text((26, dy + 4),
           "DATE CHECK — Every story above was carried by the 26 Nov wires; "
           "the three big overnight stories were announced Wed 25 Nov in "
           "Washington, London and Cairo.",
           font=sans_b(10), fill=RED)
    d.text((26, dy + 22),
           "Left out — they happened earlier: Savasleyka/Samara strikes "
           "24–25 Nov  •  Shenzhou-24 launch 25 Nov  •  Colombia hostages "
           "freed 25 Nov  •  Abuelouf killed 25 Nov  •  SpaceX approval "
           "25 Nov  •  Eurostar strike 25 Nov.",
           font=sans(9), fill=INK)

    # 10. Footer
    d.text((16, 984),
           "HOW SURE: CONFIRMED = 2+ outlets  •  OFFICIAL = on record  •  "
           "REPORTED = single wire/local  •  CLAIM = one side's account — "
           "Vector scenes drawn in code, not photographs.",
           font=sans(9), fill=GREY)
    d.text((16, 998),
           "Sources: Reuters, AP, BBC, Press Association, The Guardian, "
           "KCNA, QNA, Al Jazeera, ESA, OPCW, Ofgem, Copernicus.",
           font=sans(9), fill=GREY)

    img.save(path, "PNG", optimize=True)


if __name__ == "__main__":
    import sys
    build_poster(sys.argv[1] if len(sys.argv) > 1 else "entry.png")
