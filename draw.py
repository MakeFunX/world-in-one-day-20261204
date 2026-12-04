#!/usr/bin/env python3
"""news-image-20261204 T2: T1 plus enlarged key figures.

T2 vs T1: standalone key figures enlarged (+3.6°C 34->44pt, vote
177-65 34->42pt, M5.5 54->66pt, brief figures 26->28pt); text,
headlines, graphics and news selection unchanged from T1.

T1 notes:

T1 vs v2A: body and brief text enlarged (main cells 19-21pt -> 21-24pt,
briefs 20pt -> 22pt) with copy shortened to fit the same cell budgets;
headlines, key figures, graphics, chips and news selection unchanged.
All facts and numbers identical to v2A.

v2A notes:

Fixes vs v1A (measured, not eyeballed):
- All four cells use a fixed vertical budget; chips are anchored to the
  cell bottom (divider - 34) so they can never cross a divider or cover
  the next cell's title. Every text block end is asserted <= chip_top - 8.
- India cell tightened (19pt body = 3 measured lines) so the red
  ratification line and its chip stay inside row 1.
- Türkiye title set at 34pt Black so it fits one measured line.
- Briefs strip rebuilt: 22pt bold headers (all measured <=182px),
  a 26pt key-figure line per brief, 20pt body. Figures carry the
  numbers from the v1 sentences (each brief number appears once,
  in the figure line); all facts/numbers unchanged from v1A/v1B.
- Glyph fixes: "543 to 850" (was a missing-glyph arrow), ASCII
  hyphen in Canada "-25% vs -45%" (was a missing-glyph minus).

Outputs: v2A.png (1024x1024) and v2A_300.png (300x300, LANCZOS).
Deterministic: no randomness, no network.
"""
import math
import os

from PIL import Image, ImageDraw, ImageFont

W = H = 1024
F = "/usr/share/fonts/truetype/noto/"
SANS_BLK = F + "NotoSans-Black.ttf"
SANS_B = F + "NotoSans-Bold.ttf"
SANS = F + "NotoSans-Regular.ttf"
SERIF_B = F + "NotoSerif-Bold.ttf"

PAPER = (250, 247, 240)
INK = (20, 20, 20)
RED = (190, 30, 25)
NAVY = (15, 45, 85)
ORANGE = (225, 95, 20)
TEAL = (10, 110, 105)
GOLD = (165, 118, 8)
GREY = (95, 95, 95)
RULE = (200, 195, 185)

# Fixed grid (all y in px). Chips: height 24, top = divider - 34.
R1_TOP, R1_DIV = 150, 502
R2_TOP, R2_DIV = 516, 786
BRIEF_TOP, FOOTER_Y = 800, 986
CHIP_H = 24


def font(p, s):
    return ImageFont.truetype(p, s)


def wrap(d, text, fnt, max_w):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=fnt) <= max_w:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def block(d, x, y, text, fnt, max_w, fill, leading):
    """Draw wrapped text; return y just below the last line."""
    for ln in wrap(d, text, fnt, max_w):
        d.text((x, y), ln, font=fnt, fill=fill)
        y += leading
    return y


def chip(d, x, y, label, bg, fg, outline=None):
    f = font(SANS_B, 16)
    w = int(d.textlength(label, font=f)) + 16
    if outline is None:
        d.rounded_rectangle([x, y, x + w, y + CHIP_H], 6, fill=bg)
    else:
        d.rounded_rectangle([x, y, x + w, y + CHIP_H], 6, fill=bg,
                            outline=outline, width=2)
    d.text((x + 8, y + 3), label, font=f, fill=fg)
    return x + w


def check(name, end_y, limit_y):
    assert end_y <= limit_y, f"{name} overflows: ends {end_y} > limit {limit_y}"
    print(f"  {name}: text ends y={end_y}, limit {limit_y}, slack {limit_y - end_y}px")


def version_a(path):
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    L, R = 36, 988

    # ---------- Masthead ----------
    d.text((L, 12), "THE WORLD IN ONE DAY", font=font(SERIF_B, 38), fill=INK)
    d.text((L, 56), "FRIDAY 4 DECEMBER 2026", font=font(SANS_BLK, 48), fill=RED)
    d.line([(L, 124), (R, 124)], fill=INK, width=5)
    d.line([(L, 134), (R, 134)], fill=RED, width=2)

    chip1_y = R1_DIV - 34          # 468
    chip2_y = R2_DIV - 34          # 752
    lim1, lim2 = chip1_y - 8, chip2_y - 8

    # ---------- Row 1 left: El Niño ----------
    hx, hw = L, 588
    y = block(d, hx, R1_TOP, "GLOBAL CLIMATE", font(SANS_B, 19), hw, ORANGE, 22)
    y = block(d, hx, y, "Strongest El Niño on record", font(SANS_BLK, 40), hw, INK, 46)
    y = block(d, hx, y, "WMO: Pacific forecast +3.6°C above normal, Dec–Feb. "
                        "November first topped 2°C (2.05°C).",
              font(SANS, 24), hw, INK, 29)
    y += 8
    y = block(d, hx, y, "2015–16 peak  +2.6°C", font(SANS_B, 20), hw, GREY, 23)
    d.rectangle([hx, y, hx + 311, y + 15], fill=(240, 170, 90))   # 430*2.6/3.6
    y += 15 + 5
    y = block(d, hx, y, "2026–27 forecast  +3.6°C", font(SANS_B, 20), hw, RED, 23)
    d.rectangle([hx, y, hx + 430, y + 15], fill=RED)
    big = font(SANS_BLK, 44)
    bw_ = d.textlength("+3.6°C", font=big)
    d.text((hx + hw - bw_, y - 31), "+3.6°C", font=big, fill=RED)
    y += 15 + 6
    y = block(d, hx, y, "Near-100% chance through March 2027. "
                        "“A planetary pressure cooker.” — UN chief Guterres",
              font(SANS, 22), hw, INK, 27)
    check("El Niño", y, lim1)
    cx = chip(d, hx, chip1_y, "FACT · WMO", NAVY, (255, 255, 255))
    cx = chip(d, cx + 12, chip1_y, "FORECAST LABELLED", (255, 255, 255), NAVY,
              outline=NAVY)
    assert cx <= hx + hw, "El Niño chips overflow cell width"

    # ---------- Row 1 right: India ----------
    ix, iw = 656, 332
    d.line([(640, R1_TOP), (640, R1_DIV)], fill=RULE, width=2)
    y = block(d, ix, R1_TOP, "INDIA · POLITICS", font(SANS_B, 19), iw, TEAL, 22)
    y = block(d, ix, y, "33% of seats for women", font(SANS_BLK, 36), iw, INK, 40)
    # donut row (80px): donut r38 + vote numbers
    ccx, ccy, r = ix + 42, y + 40, 38
    d.pieslice([ccx - r, ccy - r, ccx + r, ccy + r], -90, 270, fill=(215, 225, 220))
    d.pieslice([ccx - r, ccy - r, ccx + r, ccy + r], -90, -90 + 119, fill=TEAL)
    d.ellipse([ccx - 22, ccy - 22, ccx + 22, ccy + 22], fill=PAPER)
    d.text((ccx, ccy), "33%", font=font(SANS_BLK, 20), fill=TEAL, anchor="mm")
    d.text((ix + 96, y + 2), "177–65", font=font(SANS_BLK, 42), fill=INK)
    d.text((ix + 96, y + 50), "upper-house vote", font=font(SANS, 19), fill=GREY)
    y += 76 + 2
    y = block(d, ix, y, "Parliament passes the package: Lok Sabha ceiling 543 to 850; "
                        "about 273 seats for women.",
              font(SANS, 21), iw, INK, 25)
    y = block(d, ix, y + 4, "Not yet law: half of 28 states must ratify.",
              font(SANS_B, 21), iw, RED, 25)
    check("India", y, lim1)
    cx = chip(d, ix, chip1_y, "FACT · PARLIAMENT", TEAL, (255, 255, 255))
    assert cx <= ix + iw, "India chip overflows cell width"

    d.line([(L, R1_DIV), (R, R1_DIV)], fill=INK, width=3)

    # ---------- Row 2 left: Kyiv ----------
    kx, kw = L, 460
    y = block(d, kx, R2_TOP, "UKRAINE · WAR", font(SANS_B, 19), kw, RED, 22)
    y = block(d, kx, y, "Kyiv mall hit: 4 killed", font(SANS_BLK, 38), kw, INK, 44)
    gy = y + 6                      # graphic band: gy .. gy+56
    base = gy + 56
    for i, (bx, bh) in enumerate([(0, 30), (52, 44), (104, 26), (150, 40),
                                  (205, 24), (250, 36)]):
        d.rectangle([kx + bx, base - bh, kx + bx + 42, base],
                    fill=NAVY if i != 3 else RED)
    d.arc([kx + 55, gy, kx + 305, gy + 54], 195, 335, fill=RED, width=5)
    d.ellipse([kx + 196, gy + 12, kx + 212, gy + 28], fill=ORANGE)
    y = block(d, kx, base + 6, "Missile hit the Obolon mall roof; 26 injured, "
                               "city officials said. Third day of daytime attacks.",
              font(SANS, 22), kw, INK, 27)
    check("Kyiv", y, lim2)
    cx = chip(d, kx, chip2_y, "FACT · CITY OFFICIALS", RED, (255, 255, 255))
    assert cx <= kx + kw, "Kyiv chip overflows cell width"

    # ---------- Row 2 right: Türkiye ----------
    tx, tw = 528, 460
    d.line([(512, R2_TOP), (512, R2_DIV)], fill=RULE, width=2)
    y = block(d, tx, R2_TOP, "TÜRKIYE · DISASTER", font(SANS_B, 19), tw, GOLD, 22)
    y = block(d, tx, y, "M5.5 quake shakes centre", font(SANS_BLK, 34), tw, INK, 40)
    ry = y + 4                      # big-number row: ry .. ry+64
    d.text((tx, ry), "M5.5", font=font(SANS_BLK, 66), fill=GOLD)
    pts = []
    for i in range(0, 270, 6):
        amp = 22 * math.exp(-i / 90) * math.sin(i / 4.5)
        pts.append((tx + 175 + i, ry + 40 + amp))
    d.line(pts, fill=INK, width=4)
    y = block(d, tx, ry + 72, "Çorum province, 15:01, 12 km deep (AFAD). Felt in "
                              "Ankara; no deaths reported; aftershocks warned.",
              font(SANS, 22), tw, INK, 27)
    check("Türkiye", y, lim2)
    cx = chip(d, tx, chip2_y, "FACT · AFAD", GOLD, (255, 255, 255))
    assert cx <= tx + tw, "Türkiye chip overflows cell width"

    d.line([(L, R2_DIV), (R, R2_DIV)], fill=INK, width=3)

    # ---------- Briefs strip ----------
    # (header, key figure, figure colour, body). Numbers from the v1
    # sentences live in the figure line; wording otherwise preserved.
    briefs = [
        ("SUDAN", "$2.8bn", NAVY,
         "UAE quits Quad group; UN aid gap, 19m+ hungry."),
        ("CHESS · GENEVA", "5–3", TEAL,
         "Sindarov leads Gukesh; Game 9 today."),
        ("BANGLADESH", "$350m", ORANGE,
         "ADB approves education package."),
        ("NEPAL", "5,366", RED,
         "Revised August flood death toll."),
        ("CANADA", "-25% vs -45%", GOLD,
         "Will miss 2030 target vs pledge."),
    ]
    col_w, step = 182, 192
    for i, (h, fig, fc, t) in enumerate(briefs):
        x = L + i * step
        if i > 0:
            d.line([(x - 5, BRIEF_TOP), (x - 5, FOOTER_Y - 6)], fill=RULE, width=1)
        hf = font(SANS_B, 22)
        assert d.textlength(h, font=hf) <= col_w, f"brief header {h} too wide"
        d.text((x, BRIEF_TOP), h, font=hf, fill=NAVY)
        ff = font(SANS_BLK, 28)
        assert d.textlength(fig, font=ff) <= 186, f"brief figure {fig} too wide"
        d.text((x, BRIEF_TOP + 26), fig, font=ff, fill=fc)
        end = block(d, x, BRIEF_TOP + 58, t, font(SANS, 22), col_w, INK, 26)
        check(f"brief {h}", end, FOOTER_Y - 6)

    d.text((L, FOOTER_Y),
           "Figures as reported: WMO · Reuters · AFAD · UN · FIDE. Forecasts labelled.",
           font=font(SANS, 15), fill=GREY)
    img.save(path)
    return path


if __name__ == "__main__":
    p = version_a("entry.png")
    print(p, Image.open(p).size, os.path.getsize(p), "bytes")
