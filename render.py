#!/usr/bin/env python3
"""Render the news-image-20261204 route-A broadsheet (1024x1024 PNG).

Front-page broadsheet: masthead, NFP hero banner, 6 hand-drawn illustrated
panels, THE DAY IN NUMBERS strip, 8 medium cards, numbered world map,
DATE CHECK box, UTC timeline, ticker, footer. All facts from stories.py.
"""
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

sys.path.insert(0, str(Path(__file__).resolve().parent))
from stories import MAP_PINS, NUMBERS, REGIONS, STORIES, TIMELINE, TOTAL_STORIES

W, H = 1024, 1024
PAPER = (247, 242, 231)
INK = (18, 18, 18)
RED = (178, 34, 34)
NAVY = (16, 32, 64)
GOLD = (201, 162, 39)
TEAL = (14, 110, 110)
GREY = (90, 90, 90)
LIGHT_LINE = (200, 192, 175)

F_SERIF = "/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf"
F_SERIF_R = "/usr/share/fonts/truetype/liberation/LiberationSerif-Regular.ttf"
F_SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
F_SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap; returns list of lines that fit max_w."""
    lines, cur = [], ""
    for word in text.split():
        trial = f"{cur} {word}".strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def draw_text_block(draw, x, y, text, fnt, max_w, fill=INK, leading=None):
    """Draw wrapped text; returns y after the last line."""
    lh = leading or int(fnt.size * 1.28)
    for line in wrap(draw, text, fnt, max_w):
        draw.text((x, y), line, font=fnt, fill=fill)
        y += lh
    return y


def label_chip(draw, x, y, label):
    """Small source-label chip; returns width used."""
    colors = {"OFFICIAL": (0, 110, 60), "REPORTED": (120, 80, 0),
              "CLAIM": (178, 34, 34), "PENDING": (90, 90, 90),
              "DATE CHECK": (178, 34, 34)}
    bg = colors.get(label, (90, 90, 90))
    fnt = font(F_SANS_B, 9)
    tw = int(draw.textlength(label, font=fnt)) + 10
    draw.rounded_rectangle([x, y, x + tw, y + 14], radius=3, fill=bg)
    draw.text((x + 5, y + 2), label, font=fnt, fill=(255, 255, 255))
    return tw

# ---------------------------------------------------------------- scenes
def scene_btc(draw, x, y, w, h):
    draw.rectangle([x, y, x + w, y + h], fill=(30, 30, 44))
    # big coin, left
    cx, cy, r = x + 58, y + 40, 30
    draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(247, 147, 26))
    draw.text((cx - 13, cy - 19), "B", font=font(F_SANS_B, 36), fill=(255, 255, 255))
    # steep red down-arrow across the top
    pts = [(x + 108, y + 12), (x + 158, y + 30), (x + 205, y + 24),
           (x + 255, y + 42), (x + 312, y + 48)]
    draw.line(pts, fill=(220, 60, 60), width=5)
    draw.polygon([(x + 300, y + 36), (x + 322, y + 44), (x + 304, y + 58)],
                 fill=(220, 60, 60))
    # big price + move, bottom row
    draw.text((x + 100, y + 52), "$50,001", font=font(F_SANS_B, 20),
              fill=(255, 255, 255))
    draw.text((x + 222, y + 55), "-4.7%", font=font(F_SANS_B, 15),
              fill=(255, 120, 120))


def scene_strike(draw, x, y, w, h):
    draw.rectangle([x, y, x + w, y + h], fill=(44, 34, 30))
    # bigger factory silhouette
    draw.rectangle([x + 10, y + 34, x + 140, y + h], fill=(20, 20, 20))
    draw.rectangle([x + 150, y + 18, x + 170, y + h], fill=(20, 20, 20))
    draw.rectangle([x + 180, y + 26, x + 198, y + h], fill=(20, 20, 20))
    for i in range(3):
        draw.rectangle([x + 24 + i * 36, y + h - 24, x + 46 + i * 36, y + h - 8],
                       fill=(255, 200, 80))
    # bigger explosion burst
    cx, cy = x + w - 68, y + 32
    for r, col in ((40, (255, 140, 0)), (28, (255, 200, 0)), (15, (255, 240, 150))):
        pts = []
        for i in range(12):
            ang = i * 3.14159 / 6
            rr = r if i % 2 == 0 else r * 0.55
            pts.append((cx + rr * __import__("math").cos(ang),
                        cy + rr * __import__("math").sin(ang)))
        draw.polygon(pts, fill=col)
    draw.text((x + 12, y + 6), "OVERNIGHT", font=font(F_SANS_B, 15), fill=(255, 200, 120))


def scene_letter(draw, x, y, w, h):
    draw.rectangle([x, y, x + w, y + h], fill=(28, 52, 84))
    # bigger capitol dome
    draw.rectangle([x + 10, y + 50, x + 132, y + h - 10], fill=(220, 220, 220))
    draw.pieslice([x + 28, y + 20, x + 114, y + h - 6], 180, 360, fill=(220, 220, 220))
    draw.rectangle([x + 66, y + 10, x + 74, y + 22], fill=(220, 220, 220))
    draw.rectangle([x + 24, y + 56, x + 118, y + h - 16], fill=(180, 180, 180))
    # bigger letter paper
    draw.rectangle([x + 152, y + 8, x + w - 14, y + h - 8], fill=(255, 255, 255))
    for i in range(4):
        yy = y + 20 + i * 10
        draw.line([x + 164, yy, x + w - 26, yy], fill=(120, 120, 120), width=2)
    draw.text((x + 164, y + h - 26), "7 STEPS", font=font(F_SANS_B, 15), fill=RED)


def scene_chip(draw, x, y, w, h):
    draw.rectangle([x, y, x + w, y + h], fill=(18, 40, 30))
    cx, cy = x + 72, y + h // 2
    draw.rounded_rectangle([cx - 40, cy - 30, cx + 40, cy + 30], radius=6,
                           fill=(10, 60, 44), outline=(120, 200, 170), width=2)
    for i in range(4):
        xx = cx - 26 + i * 17
        draw.line([xx, cy - 40, xx, cy - 30], fill=(120, 200, 170), width=3)
        draw.line([xx, cy + 30, xx, cy + 40], fill=(120, 200, 170), width=3)
    draw.text((cx - 15, cy - 15), "AI", font=font(F_SANS_B, 26), fill=(255, 255, 255))
    pts = [(x + 140, y + 14), (x + 180, y + 28), (x + 220, y + 24),
           (x + 260, y + 48), (x + w - 16, y + h - 12)]
    draw.line(pts, fill=(255, 120, 120), width=4)
    draw.text((x + 140, y + h - 26), "$50B FLAT", font=font(F_SANS_B, 16),
              fill=(255, 200, 120))


def scene_market(draw, x, y, w, h):
    draw.rectangle([x, y, x + w, y + h], fill=(64, 16, 16))
    # taller falling candlesticks
    bars = [(0.08, 0.30), (0.20, 0.42), (0.32, 0.52), (0.44, 0.60),
            (0.56, 0.68), (0.68, 0.76), (0.80, 0.84)]
    for fx, fh in bars:
        bx = x + int(fx * w)
        top = y + int((1 - fh) * h * 0.55) + 22
        draw.rectangle([bx, top, bx + 22, y + h - 8], fill=(220, 60, 60))
        draw.line([bx + 11, top - 7, bx + 11, y + h - 3], fill=(255, 150, 150), width=2)
    draw.text((x + 10, y + 5), "KOSPI -5.2%", font=font(F_SANS_B, 18), fill=(255, 255, 255))
    draw.text((x + w - 72, y + 8), "MORNING", font=font(F_SANS_B, 11),
              fill=(255, 200, 120))


def scene_sarov(draw, x, y, w, h):
    draw.rectangle([x, y, x + w, y + h], fill=(52, 52, 58))
    # bigger building + windows
    draw.rectangle([x + 14, y + 32, x + 170, y + h], fill=(24, 24, 28))
    for r in range(2):
        for c in range(4):
            draw.rectangle([x + 28 + c * 36, y + h - 34 + r * 16,
                            x + 50 + c * 36, y + h - 22 + r * 16],
                           fill=(255, 220, 100))
    for i, (sx, sy, sr) in enumerate(((200, 20, 13), (222, 12, 17), (246, 22, 12))):
        draw.ellipse([x + sx - sr, y + sy - sr, x + sx + sr, y + sy + sr],
                     fill=(150, 150, 150))
    # bigger warning triangle
    cx, cy = x + w - 48, y + h - 32
    draw.polygon([(cx, cy - 28), (cx - 28, cy + 18), (cx + 28, cy + 18)],
                 fill=(255, 200, 0), outline=(0, 0, 0))
    draw.text((cx - 4, cy - 13), "!", font=font(F_SANS_B, 22), fill=(0, 0, 0))
    draw.text((x + 14, y + 6), "SAROV", font=font(F_SANS_B, 16), fill=(255, 255, 255))


SCENES = {"btc": scene_btc, "strike": scene_strike, "letter": scene_letter,
          "chip": scene_chip, "market": scene_market, "sarov": scene_sarov}

# ---------------------------------------------------------------- layout
def draw_masthead(draw):
    draw.rectangle([0, 0, W, 80], fill=PAPER)
    draw.text((14, 2), "THE WORLD TODAY  •  ONE DAY, ONE PAGE",
              font=font(F_SANS_B, 12), fill=RED)
    draw.text((14, 16), "FRIDAY 4 DECEMBER 2026", font=font(F_SERIF, 48), fill=INK)
    right = f"{TOTAL_STORIES} STORIES  •  {len(REGIONS)} REGIONS  •  ALL FROM TODAY"
    tw = draw.textlength(right, font=font(F_SANS_B, 12))
    draw.text((W - 14 - tw, 6), right, font=font(F_SANS_B, 12), fill=GREY)
    draw.rectangle([0, 78, W, 80], fill=RED)


def draw_hero(draw):
    hero = next(s for s in STORIES if s["slot"] == "hero")
    draw.rectangle([14, 84, W - 14, 156], fill=NAVY)
    draw.rectangle([14, 84, W - 14, 88], fill=GOLD)
    # Line 1: outcome-first headline, 30pt bold — no "~", no small print.
    draw.text((26, 90), hero["headline"], font=font(F_SANS_B, 30), fill=(255, 255, 255))
    # Line 2: the print's date/time + key figures + market reaction, 16pt bold.
    draw.text((26, 128), hero["subline"], font=font(F_SANS_B, 16), fill=(255, 220, 120))
    label_chip(draw, W - 118, 98, hero["label"])
    # Pictorial cue: big red down-arrow at the right of the figures line
    # (subline measured 904px, ends x=930; arrow x 940-990 is clear).
    draw.polygon([(955, 124), (975, 124), (975, 136), (990, 136),
                  (965, 152), (940, 136), (955, 136)], fill=(220, 60, 60))


def draw_panels(draw):
    panels = [s for s in STORIES if s["slot"] == "panel"]
    x0, y0, pw, ph, gap = 14, 160, 326, 156, 8
    for i, st in enumerate(panels):
        x = x0 + (i % 3) * (pw + gap)
        y = y0 + (i // 3) * (ph + gap)
        draw.rectangle([x, y, x + pw, y + ph], fill=(255, 255, 255),
                       outline=LIGHT_LINE, width=1)
        SCENES[st["scene"]](draw, x + 1, y + 1, pw - 2, 76)
        draw.text((x + 8, y + 82), f"{st['panel']}. {st['headline']}",
                  font=font(F_SANS_B, 13), fill=INK)
        lines = wrap(draw, st["body"], font(F_SANS, 11), pw - 16)[:3]
        yy = y + 100
        for line in lines:
            draw.text((x + 8, yy), line, font=font(F_SANS, 11), fill=INK)
            yy += 13
        label_chip(draw, x + 8, y + ph - 16, st["label"])
        draw.text((x + 70, y + ph - 15), st["source"], font=font(F_SANS, 9), fill=GREY)


def draw_numbers(draw):
    draw.rectangle([14, 484, W - 14, 544], fill=(24, 24, 24))
    draw.text((24, 490), "THE DAY IN NUMBERS", font=font(F_SANS_B, 13), fill=GOLD)
    tw = 164
    for i, num in enumerate(NUMBERS):
        x = 14 + i * tw + 8
        big_f = font(F_SANS_B, 24) if len(num["big"]) <= 6 else font(F_SANS_B, 18)
        draw.text((x, 506), num["big"], font=big_f, fill=(255, 255, 255))
        draw.text((x, 532), num["small"], font=font(F_SANS, 10), fill=(200, 200, 200))
        if i:
            draw.line([14 + i * tw, 490, 14 + i * tw, 542], fill=(70, 70, 70), width=1)


CARD_ICONS = {8: "jobs", 9: "retail", 10: "factory", 11: "flag-se",
              12: "globe", 13: "shield", 14: "chip", 15: "chart"}


def card_icon(draw, ix, iy, kind):
    """Small flat pictogram (28x28) in a card's top-right corner."""
    if kind == "jobs":  # rising bars
        for j, bh in enumerate((10, 16, 22)):
            draw.rectangle([ix + 2 + j * 9, iy + 26 - bh, ix + 8 + j * 9, iy + 26],
                           fill=TEAL)
    elif kind == "retail":  # shopping bag
        draw.rectangle([ix + 5, iy + 10, ix + 23, iy + 26], outline=NAVY, width=2)
        draw.arc([ix + 9, iy + 2, ix + 19, iy + 14], 180, 360, fill=NAVY, width=2)
    elif kind == "factory":
        draw.rectangle([ix + 2, iy + 13, ix + 18, iy + 26], fill=(40, 40, 40))
        draw.rectangle([ix + 20, iy + 6, ix + 25, iy + 26], fill=(40, 40, 40))
        draw.rectangle([ix + 6, iy + 18, ix + 10, iy + 22], fill=(255, 220, 100))
    elif kind == "flag-se":  # Sweden: blue field, yellow cross
        draw.rectangle([ix + 2, iy + 6, ix + 26, iy + 22], fill=(0, 90, 160))
        draw.rectangle([ix + 11, iy + 6, ix + 15, iy + 22], fill=(255, 210, 0))
        draw.rectangle([ix + 2, iy + 12, ix + 26, iy + 16], fill=(255, 210, 0))
    elif kind == "globe":
        draw.ellipse([ix + 2, iy + 2, ix + 26, iy + 26], outline=NAVY, width=2)
        draw.line([ix + 2, iy + 14, ix + 26, iy + 14], fill=NAVY, width=2)
        draw.arc([ix + 8, iy + 2, ix + 20, iy + 26], 90, 270, fill=NAVY, width=2)
        draw.arc([ix + 8, iy + 2, ix + 20, iy + 26], 270, 90, fill=NAVY, width=2)
    elif kind == "shield":
        draw.polygon([(ix + 14, iy + 2), (ix + 25, iy + 7), (ix + 25, iy + 16),
                      (ix + 14, iy + 26), (ix + 3, iy + 16), (ix + 3, iy + 7)],
                     fill=NAVY)
        draw.line([ix + 8, iy + 14, ix + 12, iy + 19, ix + 20, iy + 9],
                  fill=(255, 255, 255), width=2)
    elif kind == "chip":
        draw.rectangle([ix + 6, iy + 7, ix + 22, iy + 21], outline=(10, 60, 44), width=2)
        for j in range(3):
            xx = ix + 9 + j * 6
            draw.line([xx, iy + 2, xx, iy + 7], fill=(10, 60, 44), width=2)
            draw.line([xx, iy + 21, xx, iy + 26], fill=(10, 60, 44), width=2)
        draw.rectangle([ix + 11, iy + 12, ix + 17, iy + 16], fill=(10, 60, 44))
    elif kind == "chart":  # candlesticks
        for j, (top, bot, col) in enumerate(
                ((6, 16, (220, 60, 60)), (12, 22, (220, 60, 60)), (16, 26, (0, 140, 60)))):
            bx = ix + 3 + j * 9
            draw.rectangle([bx, iy + top, bx + 6, iy + bot], fill=col)
            draw.line([bx + 3, iy + top - 3, bx + 3, iy + bot + 2], fill=col, width=1)


def wrap_first_narrow(draw, text, fnt, w_first, w_rest):
    """Wrap with a narrower first line (room for the corner icon)."""
    lines, cur = [], ""
    first = True
    for word in text.split():
        trial = f"{cur} {word}".strip()
        limit = w_first if first else w_rest
        if draw.textlength(trial, font=fnt) <= limit:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
            first = False
    if cur:
        lines.append(cur)
    return lines


def draw_cards(draw):
    cards = [s for s in STORIES if s["slot"] == "card"]
    x0, y0, cw, ch, gap = 14, 548, 244, 78, 8
    for i, st in enumerate(cards):
        x = x0 + (i % 4) * (cw + gap)
        y = y0 + (i // 4) * (ch + 4)
        draw.rectangle([x, y, x + cw, y + ch], fill=(255, 255, 255),
                       outline=LIGHT_LINE, width=1)
        draw.rectangle([x, y, x + 4, y + ch], fill=TEAL)
        card_icon(draw, x + cw - 34, y + 4, CARD_ICONS.get(st["id"], "chart"))
        hf = font(F_SANS_B, 12)
        for size in (11, 10):
            if draw.textlength(st["headline"], font=hf) > cw - 48:
                hf = font(F_SANS_B, size)
        draw.text((x + 10, y + 4), st["headline"], font=hf, fill=INK)
        lines = wrap_first_narrow(draw, st["body"], font(F_SANS, 10), cw - 46, cw - 20)[:3]
        yy = y + 22
        for line in lines:
            draw.text((x + 10, yy), line, font=font(F_SANS, 10), fill=INK)
            yy += 12
        label_chip(draw, x + 10, y + ch - 17, st["label"])

def draw_map(draw):
    x0, y0, mw, mh = 14, 712, 620, 164
    draw.rectangle([x0, y0, x0 + mw, y0 + mh], fill=(214, 230, 240),
                   outline=LIGHT_LINE, width=1)
    draw.text((x0 + 8, y0 + 4), "WHERE IT HAPPENED — WORLD MAP",
              font=font(F_SANS_B, 12), fill=INK)
    # rough continents (flat shapes, schematic)
    land = (176, 196, 168)
    # North America
    draw.polygon([(x0 + 30, y0 + 55), (x0 + 150, y0 + 40), (x0 + 170, y0 + 64),
                  (x0 + 120, y0 + 88), (x0 + 60, y0 + 91), (x0 + 28, y0 + 75)], fill=land)
    # South America
    draw.polygon([(x0 + 130, y0 + 108), (x0 + 185, y0 + 102), (x0 + 190, y0 + 137),
                  (x0 + 160, y0 + 160), (x0 + 138, y0 + 137)], fill=land)
    # Europe
    draw.polygon([(x0 + 285, y0 + 47), (x0 + 330, y0 + 40), (x0 + 345, y0 + 60),
                  (x0 + 320, y0 + 75), (x0 + 290, y0 + 67)], fill=land)
    # Africa
    draw.polygon([(x0 + 290, y0 + 84), (x0 + 350, y0 + 80), (x0 + 360, y0 + 118),
                  (x0 + 330, y0 + 144), (x0 + 300, y0 + 120)], fill=land)
    # Asia
    draw.polygon([(x0 + 360, y0 + 40), (x0 + 480, y0 + 35), (x0 + 540, y0 + 55),
                  (x0 + 520, y0 + 88), (x0 + 440, y0 + 95), (x0 + 380, y0 + 82),
                  (x0 + 355, y0 + 60)], fill=land)
    # Australia
    draw.polygon([(x0 + 500, y0 + 128), (x0 + 560, y0 + 124), (x0 + 570, y0 + 142),
                  (x0 + 520, y0 + 148)], fill=land)
    for pin in MAP_PINS:
        px = x0 + int(pin["x"] * mw)
        py = y0 + int(pin["y"] * mh)
        draw.ellipse([px - 11, py - 11, px + 11, py + 11], fill=RED,
                     outline=(255, 255, 255), width=2)
        draw.text((px - 3, py - 8), str(pin["pin"]), font=font(F_SANS_B, 12),
                  fill=(255, 255, 255))
    # legend: pin number -> place
    lx, ly = x0 + 8, y0 + mh - 38
    draw.rectangle([lx - 4, ly - 4, x0 + mw - 8, y0 + mh - 4], fill=(255, 255, 255))
    leg = "  •  ".join(f"{p['pin']} {p['place']}" for p in MAP_PINS)
    for j, line in enumerate(wrap(draw, leg, font(F_SANS, 10), mw - 16)):
        draw.text((lx, ly + j * 13), line, font=font(F_SANS, 10), fill=INK)


def draw_right_column(draw):
    x0, y0, rw = 642, 712, 368
    # DATE CHECK box
    draw.rectangle([x0, y0, x0 + rw, y0 + 74], fill=(255, 244, 230),
                   outline=RED, width=2)
    draw.text((x0 + 10, y0 + 5), "DATE CHECK — NOT TODAY", font=font(F_SANS_B, 13),
              fill=RED)
    dc = [s for s in STORIES if s["slot"] == "datecheck"]
    yy = y0 + 21
    for st in dc:
        draw.text((x0 + 10, yy), "✕  " + st["headline"], font=font(F_SANS_B, 11),
                  fill=INK)
        yy += 13
        draw.text((x0 + 10, yy), "    " + st["source"] + " — deliberately excluded.",
                  font=font(F_SANS, 9), fill=GREY)
        yy += 13
    # MORE TODAY list
    my = y0 + 80
    draw.text((x0 + 2, my), "MORE TODAY", font=font(F_SANS_B, 12), fill=INK)
    my += 14
    for st in [s for s in STORIES if s["slot"] == "more"]:
        draw.text((x0 + 2, my), "• " + st["headline"], font=font(F_SANS, 11), fill=INK)
        my += 12


def draw_timeline(draw):
    y0 = 880
    draw.rectangle([14, y0, W - 14, y0 + 62], fill=(255, 255, 255),
                   outline=LIGHT_LINE, width=1)
    title = "THE DAY IN UTC"
    draw.text((24, y0 + 4), title, font=font(F_SANS_B, 12), fill=INK)
    draw.line([24, y0 + 30, W - 24, y0 + 30], fill=NAVY, width=2)
    span = W - 48
    for idx, ev in enumerate(TIMELINE):
        if ev["time"] == "day":
            fx = 0.93
        else:
            hh, mm = ev["time"].split(":")
            fx = (int(hh) + int(mm) / 60) / 24
        px = 24 + int(fx * span)
        draw.ellipse([px - 5, y0 + 25, px + 5, y0 + 35], fill=RED)
        draw.text((px - 14, y0 + 36), ev["time"], font=font(F_SANS_B, 9), fill=INK)
        # event label above the line; alternate two heights to avoid collisions
        ly = y0 + 4 if idx % 2 == 0 else y0 + 16
        if ev["time"] == "day":
            tw2 = draw.textlength(ev["text"], font=font(F_SANS, 9))
            draw.text((W - 24 - tw2, ly), ev["text"], font=font(F_SANS, 9), fill=INK)
        else:
            draw.text((px + 8, ly), ev["text"], font=font(F_SANS, 9), fill=INK)
    # time-of-day bands along the axis (00-06 DAWN, 06-12 MORNING,
    # 12-18 AFTERNOON, 18-24 TONIGHT), centred on each band
    band_f = font(F_SANS_B, 8)
    for band, fxc in (("DAWN", 0.125), ("MORNING", 0.375),
                      ("AFTERNOON", 0.625), ("TONIGHT", 0.875)):
        bx = 24 + int(fxc * span)
        bw = draw.textlength(band, font=band_f)
        draw.text((bx - bw / 2, y0 + 50), band, font=band_f, fill=GREY)


def draw_ticker(draw):
    y0 = 946
    draw.rectangle([14, y0, W - 14, y0 + 36], fill=(24, 24, 24))
    draw.text((24, y0 + 2), "THE WIRE", font=font(F_SANS_B, 12), fill=GOLD)
    tickers = [s for s in STORIES if s["slot"] == "ticker"]
    half = len(tickers) // 2
    for row, group in enumerate((tickers[:half], tickers[half:])):
        line = " • ".join(s["headline"] for s in group)
        fnt = font(F_SANS, 9)
        while draw.textlength(line, font=fnt) > W - 48 and "•" in line:
            line = line.rsplit(" • ", 1)[0] + "  …"
        draw.text((24, y0 + 15 + row * 12), line, font=fnt, fill=(230, 230, 230))


def draw_footer(draw):
    y0 = 984
    draw.rectangle([0, y0, W, H], fill=PAPER)
    draw.text((14, y0 + 2),
              "CLAIM = a report we could not verify from a second source; shown as a claim, never as fact. "
              "OFFICIAL = government / central-bank release. REPORTED = named news agency.",
              font=font(F_SANS, 10), fill=GREY)
    draw.text((14, y0 + 15),
              "Sources: BLS, Statistics Canada, Eurostat, INSEE, RBI, UoM, Reuters, WSJ, ADP, S&P Global. "
              "All events 4 Dec 2026. US close: S&P +0.06%, Nasdaq +0.34%, Dow -0.20%.",
              font=font(F_SANS, 10), fill=GREY)
    draw.text((14, y0 + 28), "THE WORLD TODAY — 4 DECEMBER 2026  •  LAST JOBS REPORT BEFORE THE DEC 8-9 FED MEETING",
              font=font(F_SANS_B, 10), fill=INK)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    draw = ImageDraw.Draw(img)
    draw_masthead(draw)
    draw_hero(draw)
    draw_panels(draw)
    draw_numbers(draw)
    draw_cards(draw)
    draw_map(draw)
    draw_right_column(draw)
    draw_timeline(draw)
    draw_ticker(draw)
    draw_footer(draw)
    out = Path(__file__).resolve().parent / "entry.png"
    img.save(out, "PNG", optimize=True)
    print(f"wrote {out} {out.stat().st_size} bytes")


if __name__ == "__main__":
    main()
