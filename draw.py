#!/usr/bin/env python3
"""Draw the 4 December 2026 world-news front page, 1024x1024 PNG.

Deterministic: fixed layout, fixed fonts, fixed colours, no timestamps,
no randomness, no network. Run: python3 draw.py  -> entry.png
"""
import textwrap
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (246, 241, 231)
INK = (17, 17, 17)
RED = (178, 34, 34)
NAVY = (18, 38, 66)
TEAL = (14, 90, 86)
GOLD = (176, 124, 24)
WHITE = (255, 255, 255)
PANEL = (255, 255, 255)
GREY = (90, 86, 78)

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, width):
    """Greedy word wrap to pixel width."""
    lines, cur = [], ""
    for word in text.split(" "):
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def draw_center(draw, y, text, fnt, fill):
    draw.text((W // 2, y), text, font=fnt, fill=fill, anchor="ma")


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    m = 36  # margin

    # ---- masthead ----
    d.rectangle([m, 28, W - m, 34], fill=RED)
    draw_center(d, 44, "THE WORLD IN ONE DAY", font(SERIF_B, 62), INK)
    draw_center(d, 122, "FRIDAY, 4 DECEMBER 2026", font(SANS_B, 34), RED)
    d.line([m, 172, W - m, 172], fill=INK, width=3)
    d.line([m, 178, W - m, 178], fill=INK, width=1)

    # ---- lead story: Hormuz ----
    ly0, ly1 = 192, 428
    d.rectangle([m, ly0, W - m, ly1], fill=(226, 236, 240), outline=NAVY, width=3)
    d.rectangle([m, ly0, W - m, ly0 + 34], fill=NAVY)
    d.text((m + 14, ly0 + 4), "LEAD STORY  •  STRAIT OF HORMUZ", font=font(SANS_B, 20), fill=WHITE)
    # ship pictogram, bottom-right corner of the lead panel
    sx, sy = 905, 348
    d.polygon([(sx - 70, sy + 18), (sx + 75, sy + 18), (sx + 58, sy + 44), (sx - 53, sy + 44)], fill=(60, 60, 60))
    d.rectangle([sx - 55, sy - 6, sx + 20, sy + 18], fill=(178, 34, 34))
    d.rectangle([sx + 24, sy - 6, sx + 62, sy + 18], fill=(18, 38, 66))
    d.rectangle([sx - 32, sy - 26, sx - 8, sy - 6], fill=(60, 60, 60))
    # explosion starburst above ship
    cx, cy = sx + 15, sy - 48
    pts = []
    import math
    for i in range(16):
        r = 26 if i % 2 == 0 else 11
        a = math.pi * i / 8
        pts.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    d.polygon(pts, fill=(232, 148, 32))
    d.text((m + 14, ly0 + 48), "THREE TANKERS HIT MINES", font=font(SERIF_B, 46), fill=INK)
    d.text((m + 14, ly0 + 100), "IN THE STRAIT OF HORMUZ", font=font(SERIF_B, 46), fill=INK)
    body = ("Iran says the ships caught fire overnight; the claim is "
            "unverified. US forces say they destroyed a drone laying "
            "mines in the strait.")
    y = ly0 + 158
    for line in wrap(d, body, font(SANS, 22), 800):
        d.text((m + 14, y), line, font=font(SANS, 22), fill=(40, 40, 40))
        y += 29

    # ---- 2x2 grid ----
    gy0, gh, gap = 444, 208, 16
    gw = (W - 2 * m - gap) // 2
    stories = [
        ("SAROV, RUSSIA", RED, "BLAST KILLS 5 AT RUSSIA'S",
         "NUCLEAR CENTRE",
         "Fire at the Sarov research site; officials say the site was "
         "non-nuclear and no radiation leaked."),
        ("PAPUA, INDONESIA", TEAL, "62 KILLED IN PAPUA RIOTS,",
         "POLICE SAY",
         "69 hurt and 11,000 evacuated after unrest marking Papua's "
         "independence anniversary."),
        ("VENEZUELA", GOLD, "GONZALEZ BACK AFTER",
         "27 MONTHS IN EXILE",
         "Opposition leader welcomed in Caracas; he presses for a "
         "2027 election date."),
        ("MANILA, PHILIPPINES", NAVY, "DUTERTE TESTIFIES AT",
         "IMPEACHMENT TRIAL",
         "Vice-president answers questions over an unexplained-wealth "
         "charge."),
    ]
    for i, (kicker, col, h1, h2, body) in enumerate(stories):
        x0 = m + (i % 2) * (gw + gap)
        y0 = gy0 + (i // 2) * (gh + gap)
        d.rectangle([x0, y0, x0 + gw, y0 + gh], fill=PANEL, outline=(180, 175, 165), width=2)
        d.rectangle([x0, y0, x0 + gw, y0 + 6], fill=col)
        d.text((x0 + 14, y0 + 14), kicker, font=font(SANS_B, 19), fill=col)
        d.text((x0 + 14, y0 + 44), h1, font=font(SANS_B, 27), fill=INK)
        d.text((x0 + 14, y0 + 76), h2, font=font(SANS_B, 27), fill=INK)
        y = y0 + 114
        for line in wrap(d, body, font(SANS, 20), gw - 28):
            d.text((x0 + 14, y), line, font=font(SANS, 20), fill=(55, 55, 55))
            y += 26

    # ---- bottom strip: also on 4 December ----
    by0, by1 = 888, 976
    d.rectangle([m, by0, W - m, by1], fill=NAVY)
    d.text((m + 14, by0 + 8), "ALSO ON 4 DECEMBER", font=font(SANS_B, 19), fill=(255, 214, 90))
    strip = ("US prosecutors seek 5 years for ex-adviser John Bolton  •  "
             "UN urges human control of weapons as AI spreads")
    y = by0 + 34
    for line in wrap(d, strip, font(SANS_B, 20), W - 2 * m - 28):
        d.text((m + 14, y), line, font=font(SANS_B, 20), fill=WHITE)
        y += 25

    # ---- footer ----
    draw_center(d, 986, "Reported Friday 4 December 2026  •  Sources: AP, Reuters, AFP, Al Jazeera",
                font(SANS, 17), GREY)

    img.save("entry.png", format="PNG", optimize=True)


if __name__ == "__main__":
    main()
