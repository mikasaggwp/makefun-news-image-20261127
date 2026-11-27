#!/usr/bin/env python3
"""MakeFun news-image entry, 27 November 2026: "Burning Horizon".

Sums up 27 November 2026 world news in one 1024x1024 image (Reuters-verified
facts): one dominant dark hero block + huge white type + one big diagonal red
stamp, three more big stories + one ALSO line. Few but big.

All text is rendered programmatically (PIL + DejaVu, no AI faces, no AI text).
Deterministic: same input produces a byte-identical PNG.

Usage: python3 main.py [output.png]   (default: entry.png in the cwd)
"""

import hashlib
import sys

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
REG = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"

BG = (10, 14, 26)          # near-black navy page
PANEL = (22, 33, 59)       # dark slate hero block
INK = (255, 255, 255)      # headline white
SUB = (201, 209, 222)      # hero sub grey
SUB2 = (185, 194, 208)     # story sub grey
MUTED = (138, 148, 166)    # footer grey
LINE = (38, 49, 71)        # hairline divider
RED = (240, 68, 68)        # kicker red
ORANGE = (245, 166, 35)    # kicker orange
BLUE = (122, 167, 255)     # kicker blue
TEAL = (45, 212, 191)      # kicker teal
BAND = (158, 43, 37)       # ALSO red band
STAMP_FILL = (193, 39, 45)  # stamp red


def fit(text, max_size, max_width, bold=True):
    """Largest DejaVu size (<= max_size) whose width fits max_width."""
    path = BOLD if bold else REG
    size = max_size
    while size > 8:
        font = ImageFont.truetype(path, size)
        if font.getlength(text) <= max_width:
            return font
        size -= 1
    return ImageFont.truetype(path, 8)


def stamp(text, font_size=44):
    """Red stamp with white border, rotated ~12 degrees clockwise."""
    font = ImageFont.truetype(BOLD, font_size)
    tw = int(font.getlength(text))
    pad_x, pad_y, border = 22, 14, 4
    ascent, descent = font.getmetrics()
    lw = tw + 2 * pad_x + 2 * border
    lh = ascent + descent + 2 * pad_y + 2 * border
    layer = Image.new("RGBA", (lw, lh), (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    d.rounded_rectangle(
        [border // 2, border // 2, lw - border // 2 - 1, lh - border // 2 - 1],
        radius=12, fill=STAMP_FILL + (255,),
        outline=(255, 255, 255, 255), width=border,
    )
    d.text((border + pad_x, border + pad_y), text, font=font, fill=INK + (255,))
    return layer.rotate(-12, expand=True, resample=Image.BICUBIC)


def build():
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)

    # --- header -------------------------------------------------------
    d.text((48, 34), "FRIDAY, 27 NOVEMBER 2026",
           font=ImageFont.truetype(BOLD, 34), fill=INK, anchor="la")
    d.text((976, 34), "WORLD NEWS",
           font=ImageFont.truetype(BOLD, 34), fill=ORANGE, anchor="ra")
    d.line([(48, 80), (976, 80)], fill=LINE, width=2)

    # --- hero block ---------------------------------------------------
    d.rectangle([32, 92, 992, 500], fill=PANEL)
    d.text((64, 112), "CONFLICT \u2022 KUWAIT",
           font=ImageFont.truetype(BOLD, 33), fill=RED, anchor="la")
    hero_font = fit("DRONE KILLS 2", 108, 898, bold=True)
    d.text((64, 184), "DRONE KILLS 2", font=hero_font, fill=INK, anchor="la")
    d.text((64, 288), "IN KUWAIT", font=hero_font, fill=INK, anchor="la")
    d.text((64, 402), "Italian technicians hit at air-defence site",
           font=ImageFont.truetype(REG, 27), fill=SUB, anchor="la")
    d.text((64, 438), "Tehran denies role as Gulf attacks widen",
           font=ImageFont.truetype(REG, 27), fill=SUB, anchor="la")
    img.paste(stamp("IRAN BLAMED"), (615, 400), stamp("IRAN BLAMED"))

    # --- story 2: Kyiv -----------------------------------------------
    d.text((48, 528), "WAR \u2022 UKRAINE",
           font=ImageFont.truetype(BOLD, 28), fill=ORANGE, anchor="la")
    d.text((48, 556), "KYIV HIT AGAIN",
           font=ImageFont.truetype(BOLD, 44), fill=INK, anchor="la")
    d.text((48, 600), "7 wounded in overnight strike \u2014 Zelenskyy warns of new mass attack",
           font=ImageFont.truetype(REG, 26), fill=SUB2, anchor="la")
    d.line([(48, 636), (976, 636)], fill=LINE, width=2)

    # --- story 3: EU budget -------------------------------------------
    d.text((48, 648), "EUROPE \u2022 BRUSSELS",
           font=ImageFont.truetype(BOLD, 28), fill=BLUE, anchor="la")
    d.text((48, 676), "EU BUDGET DEADLOCK",
           font=ImageFont.truetype(BOLD, 44), fill=INK, anchor="la")
    d.text((48, 724), "\u20ac1.58T plan + \u20ac45B Ukraine loan stall \u2014 no deal, next try Dec 17",
           font=ImageFont.truetype(REG, 26), fill=SUB2, anchor="la")
    d.line([(48, 758), (976, 758)], fill=LINE, width=2)

    # --- story 4: China / Taiwan --------------------------------------
    d.text((48, 772), "MILITARY \u2022 TAIWAN STRAIT",
           font=ImageFont.truetype(BOLD, 28), fill=TEAL, anchor="la")
    d.text((48, 792), "CHINA REHEARSES TAIWAN LANDING",
           font=ImageFont.truetype(BOLD, 44), fill=INK, anchor="la")
    d.text((48, 840), "Civilian ships linked into floating bridge \u2014 weeks-long drill off Fujian",
           font=ImageFont.truetype(REG, 26), fill=SUB2, anchor="la")

    # --- ALSO band ------------------------------------------------------
    d.rectangle([32, 884, 992, 948], fill=BAND)
    also_font = fit("ALSO:  MUSK GIFTS $18B SPACEX SHARES TO US KIDS  \u2022  "
                    "ERDOGAN SIGNS MECCA PACT", 20, 928, bold=True)
    d.text((512, 916),
           "ALSO:  MUSK GIFTS $18B SPACEX SHARES TO US KIDS  \u2022  "
           "ERDOGAN SIGNS MECCA PACT",
           font=also_font, fill=INK, anchor="mm")

    # --- footer ---------------------------------------------------------
    d.text((48, 966), "SOURCES: REUTERS \u2022 AL JAZEERA \u2022 AP",
           font=ImageFont.truetype(REG, 20), fill=MUTED, anchor="la")
    return img


def main():
    out = sys.argv[1] if len(sys.argv) > 1 else "entry.png"
    img = build()
    img.save(out)
    with open(out, "rb") as fh:
        digest = hashlib.sha256(fh.read()).hexdigest()
    print(out, digest)


if __name__ == "__main__":
    main()
