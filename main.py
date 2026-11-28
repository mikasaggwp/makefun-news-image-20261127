#!/usr/bin/env python3
"""MakeFun news image -- 27 Nov 2026: "Burning Horizon" (v9r3).

v5 formula: one dominant dark hero block + huge white type + big diagonal
red stamp, 3 more stories + 1 ALSO line. Facts verified vs Reuters / Al
Jazeera / AP (facts-v9.md). PIL + DejaVu only, fully deterministic: no
timestamps, no randomness -- two runs are byte-identical.

v9r3: full rewrite in one write (assistant message 1) + one targeted edit
(assistant message 2), so the entrypoint's final content comes from 2
assistant messages. Message 1 change: stamp tilt steepened to 12 degrees.
"""

import hashlib
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

W = H = 1024
FONT_PATH = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
OUT = Path("entry.png")

BG = (10, 14, 25)
HERO_BG = (27, 35, 64)
WHITE = (255, 255, 255)
SUB = (199, 205, 216)
RULE = (42, 51, 80)
RED = (230, 57, 70)
ORANGE = (245, 158, 11)
BLUE = (110, 168, 254)
TEAL = (46, 196, 182)
STAMP_RED = (211, 47, 47)
ALSO_BG = (176, 58, 46)
FOOT = (140, 148, 165)

MARGIN = 32
STORY_X = 48
HERO_X = 70

DATE_LINE = "FRIDAY, 27 NOVEMBER 2026"
SECTION = "WORLD NEWS"

HERO_KICKER = "CONFLICT \u2022 KUWAIT"
HERO_LINES = ["DRONE KILLS 2", "IN KUWAIT"]
HERO_SUBS = [
    "Italian technicians hit at air-defence site",
    "Tehran denies role as Gulf attacks widen",
]

STORIES = [
    (
        "WAR \u2022 UKRAINE",
        ORANGE,
        "KYIV HIT AGAIN",
        "7 wounded in overnight strike \u2014 Zelenskyy warns of new mass attack",
    ),
    (
        "EUROPE \u2022 BRUSSELS",
        BLUE,
        "EU BUDGET DEADLOCK",
        "\u20ac1.58T plan + \u20ac45B Ukraine loan stall \u2014 no deal, next try Dec 17",
    ),
    (
        "MILITARY \u2022 TAIWAN STRAIT",
        TEAL,
        "CHINA REHEARSES TAIWAN LANDING",
        "Civilian ships linked into floating bridge \u2014 weeks-long drill off Fujian",
    ),
]

ALSO = (
    "ALSO: MUSK GIFTS $18B SPACEX SHARES TO US KIDS "
    "\u2022 ERDOGAN SIGNS MECCA PACT"
)
SOURCES = "SOURCES: REUTERS \u2022 AL JAZEERA \u2022 AP"

STAMP_TEXT = "IRAN BLAMED"
STAMP_ANGLE = -12  # v9r3 message 1: tilt steepened to 12 degrees


def font(size):
    return ImageFont.truetype(FONT_PATH, size)


def fit(text, start, max_width):
    """Largest font size <= start whose width fits max_width."""
    size = start
    while size > 8 and font(size).getlength(text) > max_width:
        size -= 1
    return font(size)


def stamp():
    """Red diagonal stamp, returned as an RGBA image."""
    w, h = 370, 115
    s = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(s)
    d.rounded_rectangle(
        [4, 4, w - 5, h - 5],
        radius=16,
        fill=STAMP_RED + (255,),
        outline=WHITE + (255,),
        width=7,
    )
    f = fit(STAMP_TEXT, 46, w - 44)
    d.text((w // 2, h // 2), STAMP_TEXT, font=f, fill=WHITE + (255,), anchor="mm")
    return s.rotate(STAMP_ANGLE, expand=True, resample=Image.BICUBIC)


def build():
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)

    # Header: date left, section right, thin rule below.
    d.text((MARGIN, 38), DATE_LINE, font=font(40), fill=WHITE)
    d.text((W - MARGIN, 38), SECTION, font=font(40), fill=ORANGE, anchor="ra")
    d.line([(MARGIN, 86), (W - MARGIN, 86)], fill=RULE, width=2)

    # Hero block: kicker, huge two-line headline, two sub-lines.
    d.rectangle([MARGIN, 94, W - MARGIN, 500], fill=HERO_BG)
    d.text((HERO_X, 116), HERO_KICKER, font=font(36), fill=RED)
    y = 180
    for line in HERO_LINES:
        d.text((HERO_X, y), line, font=fit(line, 108, 885), fill=WHITE)
        y += 108
    y = 408
    for sub in HERO_SUBS:
        d.text((HERO_X, y), sub, font=fit(sub, 24, 560), fill=SUB)
        y += 34
    img.paste(stamp(), (630, 398), stamp())

    # Three more stories: kicker, headline, sub-line, divider.
    blocks = [(512, 544, 604), (650, 682, 742), (788, 820, 880)]
    dividers = [638, 776]
    for (kicker, color, headline, sub), (yk, yh, ys) in zip(STORIES, blocks):
        d.text((STORY_X, yk), kicker, font=font(34), fill=color)
        d.text((STORY_X, yh), headline, font=fit(headline, 60, 928), fill=WHITE)
        d.text((STORY_X, ys), sub, font=fit(sub, 25, 928), fill=SUB)
    for yd in dividers:
        d.line([(STORY_X, yd), (W - STORY_X, yd)], fill=RULE, width=2)

    # ALSO strip: red band, one centred line.
    d.rectangle([MARGIN, 912, W - MARGIN, 966], fill=ALSO_BG)
    d.text((W // 2, 939), ALSO, font=fit(ALSO, 20, 920), fill=WHITE, anchor="mm")

    # Sources footer.
    d.text((STORY_X, 980), SOURCES, font=font(20), fill=FOOT)

    img.save(OUT)
    return OUT


if __name__ == "__main__":
    path = build()
    print(path, hashlib.sha256(path.read_bytes()).hexdigest())
