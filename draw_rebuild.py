#!/usr/bin/env python3
"""news-image-20261204 REBUILD (news-complete edition, 2026-12-05 20:05 wake).

Layout base = T2 (T1 large body/brief text + enlarged standalone key
figures). News swapped to the full global 4 December 2026 pool
(news-pool 补全更新 + 复核更新 sections):
- Bitcoin: headline fact "breaks $50,000, first since Aug 2024";
  anchor "$44,610 Fri evening ET, -15.5% vs Thu close" (Fool/FMP);
  $4bn realised losses Thu (Glassnode). No $44,850-as-close, no 42,000.
- Venezuela: Gonzalez returns after 2 years in exile (BBC).
- Hormuz 3A: Iran claim 3 tankers mined (unverified) vs CENTCOM 163.
- Gaia: 23 dormant black holes, 400+ TB (ESA).
Briefs: Chess 5.5-3.5 (Game 9 draw, 41 moves), EU weather EUR112bn,
Berlin summons envoy / IRIS-T, US payrolls -6,000 (BLS), Woods 865 days.
Each event figure appears once; claims labelled with their source side.
Outputs entry.png (1024x1024) + /tmp/rebuild_300.png thumbnail check.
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


def version_rebuild(path):
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    L, R = 36, 988

    # ---------- Masthead ----------
    d.text((L, 12), "THE WORLD IN ONE DAY", font=font(SERIF_B, 38), fill=INK)
    d.text((L, 56), "FRIDAY 4 DECEMBER 2026", font=font(SANS_BLK, 48), fill=RED)
    d.line([(L, 124), (R, 124)], fill=INK, width=5)
    d.line([(L, 134), (R, 134)], fill=RED, width=2)

    chip1_y = R1_DIV - 34
    chip2_y = R2_DIV - 34
    lim1, lim2 = chip1_y - 8, chip2_y - 8

    # ---------- Row 1 left: Bitcoin ----------
    hx, hw = L, 588
    y = block(d, hx, R1_TOP, "MARKETS · CRYPTO", font(SANS_B, 19), hw, ORANGE, 22)
    y = block(d, hx, y, "Bitcoin breaks $50,000", font(SANS_BLK, 40), hw, INK, 46)
    y = block(d, hx, y, "Below that line for the first time since August 2024 "
                        "(Reuters). Friday evening ET, vs Thursday's close:",
              font(SANS, 22), hw, INK, 27)
    # big-figure row: price anchor + % + falling line
    ry = y + 2
    d.text((hx, ry), "$44,610", font=font(SANS_BLK, 56), fill=RED)
    pw = d.textlength("$44,610", font=font(SANS_BLK, 56))
    d.text((hx + pw + 18, ry + 8), "-15.5%", font=font(SANS_BLK, 40), fill=RED)
    # falling chart glyph
    gx = hx + hw - 150
    pts = [(gx, ry + 8), (gx + 35, ry + 20), (gx + 70, ry + 16),
           (gx + 105, ry + 38), (gx + 140, ry + 52)]
    d.line(pts, fill=RED, width=5)
    d.polygon([(gx + 140, ry + 62), (gx + 128, ry + 44), (gx + 148, ry + 44)],
              fill=RED)
    y = block(d, hx, ry + 70, "Trigger: a US warning to speed quantum-safe "
                              "encryption; officials said no immediate broad "
                              "threat. Losses realised Thursday: $4bn "
                              "(Glassnode). Analysts: no evidence quantum "
                              "can break Bitcoin encryption.",
              font(SANS, 21), hw, INK, 26)
    check("Bitcoin", y, lim1)
    cx = chip(d, hx, chip1_y, "FACT · MARKET DATA", NAVY, (255, 255, 255))
    cx = chip(d, cx + 12, chip1_y, "FEAR LABELLED AS CLAIM", (255, 255, 255),
              NAVY, outline=NAVY)
    assert cx <= hx + hw, "Bitcoin chips overflow cell width"

    # ---------- Row 1 right: Venezuela ----------
    ix, iw = 656, 332
    d.line([(640, R1_TOP), (640, R1_DIV)], fill=RULE, width=2)
    y = block(d, ix, R1_TOP, "VENEZUELA · POLITICS", font(SANS_B, 19), iw, TEAL, 22)
    y = block(d, ix, y, "Exile leader flies home", font(SANS_BLK, 32), iw, INK, 35)
    ry = y + 2
    d.text((ix, ry), "2 yrs", font=font(SANS_BLK, 44), fill=TEAL)
    pw = d.textlength("2 yrs", font=font(SANS_BLK, 44))
    d.text((ix + pw + 12, ry + 12), "in exile\nin Spain", font=font(SANS, 19),
           fill=GREY)
    y = block(d, ix, ry + 52, "González, 77, landed to chants of "
                              "\u201cElections now\u201d; Nobel laureate María "
                              "Corina Machado greeted him.",
              font(SANS, 20), iw, INK, 23)
    y = block(d, ix, y + 4, "EU recognised him as the true winner; he had "
                            "fled an arrest warrant.",
              font(SANS_B, 19), iw, RED, 22)
    check("Venezuela", y, lim1)
    cx = chip(d, ix, chip1_y, "FACT · BBC", TEAL, (255, 255, 255))
    cx = chip(d, cx + 12, chip1_y, "RECOGNITION NOTED", (255, 255, 255), TEAL,
              outline=TEAL)
    assert cx <= ix + iw, "Venezuela chips overflow cell width"

    d.line([(L, R1_DIV), (R, R1_DIV)], fill=INK, width=3)

    # ---------- Row 2 left: Hormuz ----------
    kx, kw = L, 460
    y = block(d, kx, R2_TOP, "MIDDLE EAST · STRAIT OF HORMUZ", font(SANS_B, 19),
              kw, RED, 22)
    y = block(d, kx, y, "Hormuz: rival claims", font(SANS_BLK, 38), kw, INK, 44)
    ry = y + 2
    # two stacked claim rows: number + side label on one line each
    d.text((kx, ry), "3", font=font(SANS_BLK, 44), fill=RED)
    d.text((kx + 38, ry + 12), "tankers hit mines — Iran (unverified)",
           font=font(SANS_B, 19), fill=RED)
    d.text((kx, ry + 38), "163", font=font(SANS_BLK, 44), fill=NAVY)
    d.text((kx + 96, ry + 50), "ships turned back — CENTCOM",
           font=font(SANS_B, 19), fill=NAVY)
    y = block(d, kx, ry + 84, "Iran: 2 more tankers turned back (state TV, "
                              "unverified). CENTCOM: lanes mine-free; "
                              "4,000+ ships passed under US guard.",
              font(SANS, 20), kw, INK, 24)
    check("Hormuz", y, lim2)
    cx = chip(d, kx, chip2_y, "CLAIM · IRAN", (255, 255, 255), RED, outline=RED)
    cx = chip(d, cx + 12, chip2_y, "CLAIM · CENTCOM", (255, 255, 255), NAVY,
              outline=NAVY)
    assert cx <= kx + kw, "Hormuz chips overflow cell width"

    # ---------- Row 2 right: Gaia ----------
    tx, tw = 528, 460
    d.line([(512, R2_TOP), (512, R2_DIV)], fill=RULE, width=2)
    y = block(d, tx, R2_TOP, "SPACE · EUROPE", font(SANS_B, 19), tw, NAVY, 22)
    y = block(d, tx, y, "Gaia maps the Milky Way", font(SANS_BLK, 34), tw, INK, 40)
    ry = y + 2
    d.text((tx, ry), "23", font=font(SANS_BLK, 66), fill=NAVY)
    pw = d.textlength("23", font=font(SANS_BLK, 66))
    d.text((tx + pw + 14, ry + 14), "new dormant\nblack holes",
           font=font(SANS_B, 20), fill=INK)
    # star field glyph (deterministic spiral of dots)
    scx, scy = tx + tw - 62, ry + 34
    for i in range(26):
        ang = i * 2.39996
        rad = 4 + i * 1.9
        sx, sy = scx + rad * math.cos(ang), scy + rad * math.sin(ang) * 0.62
        r = 2.6 if i % 5 else 3.8
        d.ellipse([sx - r, sy - r, sx + r, sy + r], fill=GOLD)
    d.ellipse([scx - 4, scy - 4, scx + 4, scy + 4], fill=NAVY)
    y = block(d, tx, ry + 78, "ESA's Gaia release adds thousands of exoplanet "
                              "candidates and 400+ TB of data — the most "
                              "detailed Milky Way map yet.",
              font(SANS, 21), tw, INK, 26)
    check("Gaia", y, lim2)
    cx = chip(d, tx, chip2_y, "FACT · ESA", NAVY, (255, 255, 255))
    assert cx <= tx + tw, "Gaia chip overflows cell width"

    d.line([(L, R2_DIV), (R, R2_DIV)], fill=INK, width=3)

    # ---------- Briefs strip ----------
    briefs = [
        ("CHESS · GENEVA", "5.5–3.5", TEAL,
         "Sindarov draws Game 9 in 41 moves; 2 points from the title."),
        ("EU WEATHER", "€112bn", ORANGE,
         "Summer extremes cost about double last year (Guardian)."),
        ("BERLIN", "IRIS-T", NAVY,
         "Germany summons Russian envoy over Kyiv drone hit; Moscow denies it."),
        ("US JOBS", "-6,000", RED,
         "November payrolls fall; jobless rate 4.0% (BLS)."),
        ("TIGER WOODS", "865 days", GOLD,
         "Woods returns at the Hero World Challenge."),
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
        end = block(d, x, BRIEF_TOP + 58, t, font(SANS, 21), col_w, INK, 24)
        check(f"brief {h}", end, FOOTER_Y - 6)

    d.text((L, FOOTER_Y),
           "As reported: Reuters · FMP · Glassnode · BBC · CENTCOM · ESA · BLS. "
           "Claims labelled; unverified marked.",
           font=font(SANS, 15), fill=GREY)
    img.save(path)
    img.resize((300, 300), Image.LANCZOS).save("/tmp/rebuild_300.png")
    return path


if __name__ == "__main__":
    p = version_rebuild("entry.png")
    print(p, Image.open(p).size, os.path.getsize(p), "bytes")
