#!/usr/bin/env python3
"""Render entry.png: a poster front page summing up Friday 4 December 2026.

Facts as reported by the WMO, Reuters, AFAD, the UN and FIDE; forecasts are
labelled as forecasts. Output: 1024x1024 PNG, flat colours, no photos.
Run locally with Pillow; this script is not part of the entry program.
"""
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
F = "/usr/share/fonts/truetype/noto/"
SANS_BLK = F + "NotoSans-Black.ttf"
SANS_B = F + "NotoSans-Bold.ttf"
SANS = F + "NotoSans-Regular.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap into lines that fit max_w pixels."""
    words, lines, cur = text.split(), [], ""
    for word in words:
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def block(draw, x, y, text, fnt, max_w, fill, leading=None):
    """Draw wrapped text; return the y just below it."""
    if leading is None:
        leading = int(fnt.size * 1.24)
    for line in wrap(draw, text, fnt, max_w):
        draw.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


def main():
    bg = (12, 22, 44)
    white = (245, 245, 245)
    red = (255, 90, 60)
    orange = (255, 160, 60)
    teal = (60, 200, 190)
    gold = (255, 200, 80)
    img = Image.new("RGB", (W, H), bg)
    d = ImageDraw.Draw(img)

    # Masthead: the day this image sums up, named first and largest.
    d.text((48, 36), "FRIDAY", font=font(SANS_B, 30), fill=teal)
    d.text((48, 70), "4 DECEMBER 2026", font=font(SANS_BLK, 66), fill=white)
    d.text((48, 148), "THE WORLD IN ONE DAY", font=font(SANS_B, 28), fill=orange)

    # Lead story: the record El Nino, with a thermometer as its picture.
    d.text((48, 210), "STRONGEST", font=font(SANS_BLK, 72), fill=white)
    d.text((48, 286), "EL NIÑO", font=font(SANS_BLK, 96), fill=red)
    d.text((48, 392), "ON RECORD", font=font(SANS_BLK, 72), fill=white)
    tx, ty = 880, 220
    d.rounded_rectangle([tx, ty, tx + 54, ty + 260], 27, outline=white, width=5)
    d.rectangle([tx + 8, ty + 60, tx + 46, ty + 252], fill=red)
    d.ellipse([tx - 18, ty + 248, tx + 72, ty + 338], fill=red, outline=white, width=5)
    d.text((tx - 215, ty + 40), "+3.6°C", font=font(SANS_BLK, 52), fill=red)
    block(d, 48, 490,
          "WMO: Pacific forecast +3.6°C above normal (Dec–Feb), near-100% chance "
          "through March 2027. November: first month over 2°C above pre-industrial levels.",
          font(SANS, 26), 700, white)

    # Three story cards: politics, war, disaster.
    cards = [
        ("INDIA", "33% seats for women",
         "Parliament passes package, upper house 177–65; Lok Sabha ceiling 543 → 850. Ratification still needed.", teal),
        ("KYIV", "Mall hit: 4 killed",
         "Missile struck Obolon shopping-centre roof; 26 injured, city officials said.", red),
        ("TÜRKIYE", "M5.5 quake",
         "Çorum, 15:01, 12 km deep (AFAD). Felt in Ankara; no deaths reported.", gold),
    ]
    cy = 640
    for i, (kicker, headline, text, colour) in enumerate(cards):
        x = 48 + i * 312
        d.rounded_rectangle([x, cy, x + 296, cy + 250], 14, fill=(22, 36, 66), outline=colour, width=3)
        d.text((x + 18, cy + 16), kicker, font=font(SANS_B, 20), fill=colour)
        yy = block(d, x + 18, cy + 46, headline, font(SANS_BLK, 32), 260, white)
        block(d, x + 18, yy + 6, text, font(SANS, 21), 260, white)

    # The rest of the day in two lines.
    block(d, 48, 918,
          "Also: UAE quits Sudan Quad · UN $2.8bn aid gap · Chess: Sindarov leads Gukesh 5–3, "
          "Game 9 today · ADB $350m for Bangladesh schools · Nepal flood toll 5,366",
          font(SANS, 20), 928, (190, 200, 220), leading=25)
    d.text((48, 978), "Sources: WMO · Reuters · AFAD · UN · FIDE — forecasts labelled, figures as reported.",
           font=font(SANS, 17), fill=(150, 160, 185))
    img.save("entry.png")


if __name__ == "__main__":
    main()
