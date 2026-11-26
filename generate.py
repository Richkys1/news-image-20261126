#!/usr/bin/env python3
"""Render the front page for Thursday 26 November 2026.

Draws a 1024x1024 newspaper front page with Pillow and DejaVu fonts:
masthead, a lead story on the Gulf oil attacks, a 2x3 grid of the day's
other big stories, and an "also today" footer. Deterministic: no clock,
no randomness, no network -- the same bytes every run.
"""
import textwrap

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (247, 243, 234)
INK = (18, 18, 20)
NAVY = (16, 34, 64)
RUST = (178, 58, 32)
GOLD = (201, 148, 42)
SMOKE = (88, 84, 78)
CARD = (255, 255, 255)
RULE = (120, 110, 96)

FONT_DIR = "/usr/share/fonts/truetype/dejavu/"


def font(name, size):
    return ImageFont.truetype(FONT_DIR + name, size)


SERIF_B = lambda s: font("DejaVuSerif-Bold.ttf", s)
SERIF = lambda s: font("DejaVuSerif.ttf", s)
SANS_B = lambda s: font("DejaVuSans-Bold.ttf", s)
SANS = lambda s: font("DejaVuSans.ttf", s)


def wrap(draw, text, fnt, width):
    """Greedy word wrap measured with the real font."""
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= width or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def centre(draw, y, text, fnt, fill, x0=0, x1=W):
    draw.text(((x0 + x1 - draw.textlength(text, font=fnt)) / 2, y),
              text, font=fnt, fill=fill)


def draw_masthead(d):
    d.rectangle([0, 0, W, 148], fill=NAVY)
    d.rectangle([0, 148, W, 154], fill=GOLD)
    centre(d, 16, "THE WORLD TODAY", SERIF_B(64), (247, 243, 234))
    centre(d, 92, "THURSDAY, 26 NOVEMBER 2026  ·  THE DAY IN ONE IMAGE",
           SANS_B(22), (214, 196, 150))


def draw_refinery(d, x, y, w, h):
    """Lead illustration: refinery towers under a smoke plume, dusk sky."""
    d.rectangle([x, y, x + w, y + h], fill=(46, 32, 26))
    # dusk band
    d.rectangle([x, y + h - 58, x + w, y + h], fill=(24, 18, 16))
    # sun disc low behind smoke
    d.ellipse([x + w - 150, y + 26, x + w - 70, y + 106], fill=(224, 122, 44))
    # smoke plume
    for cx, cy, r in [(x + 150, y + 60, 46), (x + 205, y + 42, 58),
                      (x + 268, y + 62, 44), (x + 322, y + 40, 50),
                      (x + 180, y + 96, 52), (x + 250, y + 100, 56)]:
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=SMOKE)
    # flare stack flame
    d.polygon([(x + 96, y + h - 58), (x + 112, y + h - 118),
               (x + 128, y + h - 58)], fill=(232, 122, 38))
    d.polygon([(x + 102, y + h - 58), (x + 112, y + h - 96),
               (x + 122, y + h - 58)], fill=(245, 196, 66))
    # towers and tanks
    d.rectangle([x + 150, y + h - 150, x + 190, y + h - 58], fill=(30, 30, 34))
    d.rectangle([x + 210, y + h - 120, x + 250, y + h - 58], fill=(38, 38, 42))
    d.rectangle([x + 270, y + h - 168, x + 300, y + h - 58], fill=(26, 26, 30))
    d.rectangle([x + 320, y + h - 104, x + 380, y + h - 58], fill=(40, 40, 44))
    d.rectangle([x + 400, y + h - 132, x + 470, y + h - 58], fill=(34, 34, 38))
    # storage tanks
    for tx in (x + 500, x + 580, x + 660):
        d.ellipse([tx, y + h - 108, tx + 90, y + h - 58], fill=(52, 50, 48))
        d.rectangle([tx, y + h - 96, tx + 90, y + h - 58], fill=(52, 50, 48))
    # tanker on the water
    d.rectangle([x + 760, y + h - 84, x + 950, y + h - 58], fill=(20, 20, 24))
    d.rectangle([x + 800, y + h - 118, x + 840, y + h - 84], fill=(20, 20, 24))
    d.rectangle([x, y + h - 58, x + w, y + h - 52], fill=(90, 70, 60))


def draw_lead(d):
    x, y, w, h = 28, 172, 968, 330
    d.rectangle([x, y, x + w, y + h], outline=INK, width=3)
    draw_refinery(d, x + 3, y + 3, w - 6, 190)
    d.rectangle([x, y + 196, x + w, y + h], fill=CARD)
    d.text((x + 18, y + 206), "LEAD  ·  THE GULF", font=SANS_B(20), fill=RUST)
    d.text((x + 18, y + 234),
           "HOUTHIS HIT SAUDI OIL HEARTLAND", font=SERIF_B(40), fill=INK)
    deck = ("Yemen's Houthis say they struck Ras Tanura, the kingdom's biggest "
            "refinery, and Riyadh's financial district; satellites show thick "
            "smoke, and tankers hit mines in the Strait of Hormuz.")
    yy = y + 280
    for line in wrap(d, deck, SANS(19), w - 36):
        d.text((x + 18, yy), line, font=SANS(19), fill=(52, 50, 46))
        yy += 23


def pictogram(d, kind, x, y, s):
    """Small flat pictogram, one per story card (s = box size)."""
    if kind == "chart":  # war toll: rising bars
        base = y + s - 14
        for i, bh in enumerate((26, 44, 62, 86)):
            bx = x + 8 + i * 26
            d.rectangle([bx, base - bh, bx + 18, base], fill=RUST)
        d.line([x + 4, base, x + s - 4, base], fill=INK, width=3)
    elif kind == "building":  # Gaza: block under a strike flash
        d.rectangle([x + 18, y + 34, x + s - 18, y + s - 8], fill=(70, 68, 64))
        for wy in (y + 46, y + 66, y + 86):
            d.rectangle([x + 26, wy, x + s - 26, wy + 8], fill=(214, 204, 182))
        d.polygon([(x + s / 2, y + 2), (x + s / 2 - 12, y + 30),
                   (x + s / 2 + 12, y + 30)], fill=GOLD)
    elif kind == "ship":  # tariffs: container ship
        d.rectangle([x + 6, y + s - 34, x + s - 6, y + s - 12], fill=NAVY)
        for i, col in enumerate(((178, 58, 32), (201, 148, 42), (16, 34, 64))):
            d.rectangle([x + 16 + i * 26, y + s - 62, x + 36 + i * 26, y + s - 36],
                        fill=col)
        d.rectangle([x + s - 30, y + s - 76, x + s - 16, y + s - 62], fill=INK)
    elif kind == "shop":  # Colombia: supermarket front
        d.rectangle([x + 8, y + 30, x + s - 8, y + s - 10], fill=(96, 120, 88))
        d.rectangle([x + 8, y + 30, x + s - 8, y + 44], fill=NAVY)
        d.rectangle([x + 20, y + 56, x + s - 20, y + s - 10], fill=(214, 204, 182))
        d.line([x + s / 2, y + 56, x + s / 2, y + s - 10], fill=INK, width=3)
    elif kind == "rocket":  # space: rocket over a crescent
        d.polygon([(x + s / 2, y + 6), (x + s / 2 - 12, y + 44),
                   (x + s / 2 + 12, y + 44)], fill=RUST)
        d.rectangle([x + s / 2 - 12, y + 44, x + s / 2 + 12, y + s - 30],
                    fill=(220, 220, 214))
        d.polygon([(x + s / 2 - 12, y + s - 30), (x + s / 2 - 22, y + s - 14),
                   (x + s / 2 - 12, y + s - 18)], fill=GOLD)
        d.polygon([(x + s / 2 + 12, y + s - 30), (x + s / 2 + 22, y + s - 14),
                   (x + s / 2 + 12, y + s - 18)], fill=GOLD)
        d.ellipse([x + 6, y + s - 22, x + 26, y + s - 2], fill=GOLD)
    elif kind == "rock":  # asteroid: cratered rock
        d.ellipse([x + 10, y + 14, x + s - 10, y + s - 10], fill=(120, 108, 96))
        for cx, cy, r in [(x + 34, y + 40, 10), (x + 62, y + 62, 13),
                          (x + 44, y + 78, 8)]:
            d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(88, 78, 68))
        d.ellipse([x + s - 22, y + 8, x + s - 8, y + 22], fill=GOLD)


STORIES = [
    ("RUSSIA–UKRAINE", "chart",
     "490,334 Russian war dead",
     "Leaked official figures put Russia's toll in Ukraine near half a million, the BBC reports."),
    ("GAZA", "building",
     "Hamas security chief killed",
     "An Israeli strike kills Naeem Abu Nahel and his family in Gaza City; the ceasefire strains."),
    ("TRADE", "ship",
     "US unveils new tariffs",
     "Washington plans sweeping tariffs on 14 trading partners, including China and the EU."),
    ("COLOMBIA", "shop",
     "All hostages freed",
     "Forces storm a Cartagena supermarket after a 17-hour siege; one captor is killed."),
    ("SPACE", "rocket",
     "Pakistan's first astronaut",
     "Muhammad Zeeshan Ali will fly to China's Tiangong station aboard Shenzhou-24."),
    ("SCIENCE", "rock",
     "Asteroid close-ups",
     "First close images of the asteroid struck to test Earth's defences are revealed."),
]


def draw_grid(d):
    x0, y0 = 28, 522
    cw, ch, gap = 316, 196, 10
    for i, (kicker, kind, head, deck) in enumerate(STORIES):
        x = x0 + (i % 3) * (cw + gap)
        y = y0 + (i // 3) * (ch + gap)
        d.rectangle([x, y, x + cw, y + ch], fill=CARD, outline=INK, width=2)
        pictogram(d, kind, x + 12, y + 12, 96)
        d.text((x + 122, y + 14), kicker, font=SANS_B(17), fill=RUST)
        yy = y + 38
        for line in wrap(d, head, SERIF_B(24), cw - 134):
            d.text((x + 122, yy), line, font=SERIF_B(24), fill=INK)
            yy += 28
        yy = y + 122
        for line in wrap(d, deck, SANS(17), cw - 24):
            d.text((x + 12, yy), line, font=SANS(17), fill=(52, 50, 46))
            yy += 21


def draw_footer(d):
    y = 946
    d.rectangle([28, y, 996, y + 52], fill=NAVY)
    d.text((44, y + 6), "ALSO TODAY", font=SANS_B(19), fill=(214, 196, 150))
    items = ["Nepal 5.6 quake",
             "18 years since 26/11",
             "N. Korea expels Swiss diplomat",
             "US stocks slide on AI fears"]
    fnt = SANS(15)
    line = "  ·  ".join(items)
    while d.textlength(line, font=fnt) > 936 and len(items) > 1:
        items.pop()
        line = "  ·  ".join(items)
    d.text((44, y + 28), line, font=fnt, fill=(247, 243, 234))


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    draw_masthead(d)
    draw_lead(d)
    draw_grid(d)
    draw_footer(d)
    img.save("entry.png", optimize=True)


if __name__ == "__main__":
    main()

