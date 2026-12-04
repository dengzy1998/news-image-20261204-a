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
    cx, cy, r = x + 52, y + h // 2, 26
    draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(247, 147, 26))
    draw.text((cx - 13, cy - 17), "B", font=font(F_SANS_B, 32), fill=(255, 255, 255))
    pts = [(x + 95, y + h - 18), (x + 140, y + 34), (x + 180, y + 26),
           (x + 225, y + 58), (x + 265, y + 44), (x + w - 12, y + h - 14)]
    draw.line(pts, fill=(220, 60, 60), width=4)
    draw.polygon([(x + w - 24, y + h - 26), (x + w - 8, y + h - 26),
                  (x + w - 16, y + h - 6)], fill=(220, 60, 60))
    draw.text((x + 100, y + 6), "-4.7%", font=font(F_SANS_B, 15), fill=(255, 120, 120))


def scene_strike(draw, x, y, w, h):
    draw.rectangle([x, y, x + w, y + h], fill=(44, 34, 30))
    # factory silhouette
    draw.rectangle([x + 12, y + h - 34, x + 120, y + h], fill=(20, 20, 20))
    draw.rectangle([x + 130, y + h - 52, x + 150, y + h], fill=(20, 20, 20))
    draw.rectangle([x + 160, y + h - 44, x + 178, y + h], fill=(20, 20, 20))
    # explosion burst
    cx, cy = x + w - 70, y + 34
    for r, col in ((34, (255, 140, 0)), (24, (255, 200, 0)), (13, (255, 240, 150))):
        pts = []
        for i in range(12):
            ang = i * 3.14159 / 6
            rr = r if i % 2 == 0 else r * 0.55
            pts.append((cx + rr * __import__("math").cos(ang),
                        cy + rr * __import__("math").sin(ang)))
        draw.polygon(pts, fill=col)
    draw.text((x + 12, y + 6), "OVERNIGHT", font=font(F_SANS_B, 13), fill=(255, 200, 120))


def scene_letter(draw, x, y, w, h):
    draw.rectangle([x, y, x + w, y + h], fill=(28, 52, 84))
    # capitol dome
    draw.rectangle([x + 14, y + h - 26, x + 90, y + h - 14], fill=(220, 220, 220))
    draw.pieslice([x + 30, y + h - 52, x + 74, y + h - 8], 180, 360, fill=(220, 220, 220))
    draw.rectangle([x + 50, y + h - 62, x + 54, y + h - 50], fill=(220, 220, 220))
    # letter paper
    draw.rectangle([x + 120, y + 8, x + w - 14, y + h - 8], fill=(255, 255, 255))
    for i in range(5):
        yy = y + 20 + i * 9
        draw.line([x + 130, yy, x + w - 24, yy], fill=(120, 120, 120), width=2)
    draw.text((x + 130, y + h - 22), "7 STEPS", font=font(F_SANS_B, 11), fill=RED)


def scene_chip(draw, x, y, w, h):
    draw.rectangle([x, y, x + w, y + h], fill=(18, 40, 30))
    cx, cy = x + 70, y + h // 2
    draw.rounded_rectangle([cx - 34, cy - 26, cx + 34, cy + 26], radius=6,
                           fill=(10, 60, 44), outline=(120, 200, 170), width=2)
    for i in range(4):
        xx = cx - 22 + i * 15
        draw.line([xx, cy - 34, xx, cy - 26], fill=(120, 200, 170), width=3)
        draw.line([xx, cy + 26, xx, cy + 34], fill=(120, 200, 170), width=3)
    draw.text((cx - 12, cy - 12), "AI", font=font(F_SANS_B, 20), fill=(255, 255, 255))
    pts = [(x + 130, y + 16), (x + 170, y + 30), (x + 210, y + 26),
           (x + 250, y + 52), (x + w - 16, y + h - 12)]
    draw.line(pts, fill=(255, 120, 120), width=4)
    draw.text((x + 130, y + h - 24), "$50B FLAT", font=font(F_SANS_B, 13),
              fill=(255, 200, 120))


def scene_market(draw, x, y, w, h):
    draw.rectangle([x, y, x + w, y + h], fill=(64, 16, 16))
    # falling candlesticks
    bars = [(0.10, 0.30), (0.22, 0.45), (0.34, 0.55), (0.46, 0.62),
            (0.58, 0.70), (0.70, 0.78), (0.82, 0.86)]
    for fx, fh in bars:
        bx = x + int(fx * w)
        top = y + int((1 - fh) * h * 0.6) + 8
        draw.rectangle([bx, top, bx + 18, y + h - 10], fill=(220, 60, 60))
        draw.line([bx + 9, top - 6, bx + 9, y + h - 4], fill=(255, 150, 150), width=2)
    draw.text((x + 10, y + 6), "KOSPI -5.2%", font=font(F_SANS_B, 15), fill=(255, 255, 255))


def scene_sarov(draw, x, y, w, h):
    draw.rectangle([x, y, x + w, y + h], fill=(52, 52, 58))
    # building + smoke
    draw.rectangle([x + 16, y + h - 40, x + 150, y + h], fill=(24, 24, 28))
    for i in range(3):
        draw.rectangle([x + 30 + i * 36, y + h - 30, x + 48 + i * 36, y + h - 12],
                       fill=(255, 220, 100))
    for i, (sx, sy, sr) in enumerate(((190, 22, 12), (210, 14, 16), (232, 24, 11))):
        draw.ellipse([x + sx - sr, y + sy - sr, x + sx + sr, y + sy + sr],
                     fill=(150, 150, 150))
    # warning triangle
    cx, cy = x + w - 44, y + h - 30
    draw.polygon([(cx, cy - 22), (cx - 22, cy + 14), (cx + 22, cy + 14)],
                 fill=(255, 200, 0), outline=(0, 0, 0))
    draw.text((cx - 3, cy - 10), "!", font=font(F_SANS_B, 18), fill=(0, 0, 0))
    draw.text((x + 16, y + 6), "SAROV", font=font(F_SANS_B, 14), fill=(255, 255, 255))


SCENES = {"btc": scene_btc, "strike": scene_strike, "letter": scene_letter,
          "chip": scene_chip, "market": scene_market, "sarov": scene_sarov}

# ---------------------------------------------------------------- layout
def draw_masthead(draw):
    draw.rectangle([0, 0, W, 78], fill=PAPER)
    draw.text((14, 4), "THE WORLD TODAY  •  ONE DAY, ONE PAGE",
              font=font(F_SANS_B, 12), fill=RED)
    draw.text((14, 20), "FRIDAY 4 DECEMBER 2026", font=font(F_SERIF, 40), fill=INK)
    right = f"{TOTAL_STORIES} STORIES  •  {len(REGIONS)} REGIONS  •  ALL FROM TODAY"
    tw = draw.textlength(right, font=font(F_SANS_B, 12))
    draw.text((W - 14 - tw, 8), right, font=font(F_SANS_B, 12), fill=GREY)
    draw.rectangle([0, 76, W, 78], fill=RED)


def draw_hero(draw):
    hero = next(s for s in STORIES if s["slot"] == "hero")
    draw.rectangle([14, 82, W - 14, 158], fill=NAVY)
    draw.rectangle([14, 82, W - 14, 86], fill=GOLD)
    draw.text((26, 92), hero["headline"], font=font(F_SANS_B, 34), fill=(255, 255, 255))
    draw.text((26, 130), "Nov jobs miss by ~96,000  •  Jobless 4.0%  •  Wages +0.2% to $38.10  •  "
              "Revisions -78K  •  Last report before the Dec 8-9 Fed meeting",
              font=font(F_SANS, 13), fill=(220, 225, 235))
    label_chip(draw, W - 118, 96, hero["label"])


def draw_panels(draw):
    panels = [s for s in STORIES if s["slot"] == "panel"]
    x0, y0, pw, ph, gap = 14, 162, 326, 142, 8
    for i, st in enumerate(panels):
        x = x0 + (i % 3) * (pw + gap)
        y = y0 + (i // 3) * (ph + gap)
        draw.rectangle([x, y, x + pw, y + ph], fill=(255, 255, 255),
                       outline=LIGHT_LINE, width=1)
        SCENES[st["scene"]](draw, x + 1, y + 1, pw - 2, 56)
        draw.text((x + 8, y + 62), f"{st['panel']}. {st['headline']}",
                  font=font(F_SANS_B, 13), fill=INK)
        lines = wrap(draw, st["body"], font(F_SANS, 11), pw - 16)[:3]
        yy = y + 81
        for line in lines:
            draw.text((x + 8, yy), line, font=font(F_SANS, 11), fill=INK)
            yy += 13
        label_chip(draw, x + 8, y + ph - 18, st["label"])
        draw.text((x + 70, y + ph - 17), st["source"], font=font(F_SANS, 9), fill=GREY)


def draw_numbers(draw):
    draw.rectangle([14, 452, W - 14, 516], fill=(24, 24, 24))
    draw.text((24, 458), "THE DAY IN NUMBERS", font=font(F_SANS_B, 13), fill=GOLD)
    tw = 164
    for i, num in enumerate(NUMBERS):
        x = 14 + i * tw + 8
        big_f = font(F_SANS_B, 24) if len(num["big"]) <= 6 else font(F_SANS_B, 18)
        draw.text((x, 478), num["big"], font=big_f, fill=(255, 255, 255))
        draw.text((x, 504), num["small"], font=font(F_SANS, 10), fill=(200, 200, 200))
        if i:
            draw.line([14 + i * tw, 458, 14 + i * tw, 512], fill=(70, 70, 70), width=1)


def draw_cards(draw):
    cards = [s for s in STORIES if s["slot"] == "card"]
    x0, y0, cw, ch, gap = 14, 522, 244, 76, 8
    for i, st in enumerate(cards):
        x = x0 + (i % 4) * (cw + gap)
        y = y0 + (i // 4) * (ch + 4)
        draw.rectangle([x, y, x + cw, y + ch], fill=(255, 255, 255),
                       outline=LIGHT_LINE, width=1)
        draw.rectangle([x, y, x + 4, y + ch], fill=TEAL)
        draw.text((x + 10, y + 4), st["headline"], font=font(F_SANS_B, 12), fill=INK)
        lines = wrap(draw, st["body"], font(F_SANS, 10), cw - 20)[:3]
        yy = y + 21
        for line in lines:
            draw.text((x + 10, yy), line, font=font(F_SANS, 10), fill=INK)
            yy += 12
        label_chip(draw, x + 10, y + ch - 17, st["label"])

def draw_map(draw):
    x0, y0, mw, mh = 14, 684, 620, 180
    draw.rectangle([x0, y0, x0 + mw, y0 + mh], fill=(214, 230, 240),
                   outline=LIGHT_LINE, width=1)
    draw.text((x0 + 8, y0 + 4), "WHERE IT HAPPENED — WORLD MAP",
              font=font(F_SANS_B, 12), fill=INK)
    # rough continents (flat shapes, schematic)
    land = (176, 196, 168)
    # North America
    draw.polygon([(x0 + 30, y0 + 60), (x0 + 150, y0 + 44), (x0 + 170, y0 + 70),
                  (x0 + 120, y0 + 96), (x0 + 60, y0 + 100), (x0 + 28, y0 + 82)], fill=land)
    # South America
    draw.polygon([(x0 + 130, y0 + 118), (x0 + 185, y0 + 112), (x0 + 190, y0 + 150),
                  (x0 + 160, y0 + 176), (x0 + 138, y0 + 150)], fill=land)
    # Europe
    draw.polygon([(x0 + 285, y0 + 52), (x0 + 330, y0 + 44), (x0 + 345, y0 + 66),
                  (x0 + 320, y0 + 82), (x0 + 290, y0 + 74)], fill=land)
    # Africa
    draw.polygon([(x0 + 290, y0 + 92), (x0 + 350, y0 + 88), (x0 + 360, y0 + 130),
                  (x0 + 330, y0 + 158), (x0 + 300, y0 + 132)], fill=land)
    # Asia
    draw.polygon([(x0 + 360, y0 + 44), (x0 + 480, y0 + 38), (x0 + 540, y0 + 60),
                  (x0 + 520, y0 + 96), (x0 + 440, y0 + 104), (x0 + 380, y0 + 90),
                  (x0 + 355, y0 + 66)], fill=land)
    # Australia
    draw.polygon([(x0 + 500, y0 + 140), (x0 + 560, y0 + 136), (x0 + 570, y0 + 156),
                  (x0 + 520, y0 + 162)], fill=land)
    for pin in MAP_PINS:
        px = x0 + int(pin["x"] * mw)
        py = y0 + int(pin["y"] * mh)
        draw.ellipse([px - 11, py - 11, px + 11, py + 11], fill=RED,
                     outline=(255, 255, 255), width=2)
        draw.text((px - 3, py - 8), str(pin["pin"]), font=font(F_SANS_B, 12),
                  fill=(255, 255, 255))
    # legend: pin number -> place
    lx, ly = x0 + 8, y0 + mh - 46
    draw.rectangle([lx - 4, ly - 4, x0 + mw - 8, y0 + mh - 4], fill=(255, 255, 255))
    leg = "  •  ".join(f"{p['pin']} {p['place']}" for p in MAP_PINS)
    for j, line in enumerate(wrap(draw, leg, font(F_SANS, 10), mw - 16)):
        draw.text((lx, ly + j * 13), line, font=font(F_SANS, 10), fill=INK)


def draw_right_column(draw):
    x0, y0, rw = 642, 684, 368
    # DATE CHECK box
    draw.rectangle([x0, y0, x0 + rw, y0 + 82], fill=(255, 244, 230),
                   outline=RED, width=2)
    draw.text((x0 + 10, y0 + 6), "DATE CHECK — NOT TODAY", font=font(F_SANS_B, 13),
              fill=RED)
    dc = [s for s in STORIES if s["slot"] == "datecheck"]
    yy = y0 + 26
    for st in dc:
        draw.text((x0 + 10, yy), "✕  " + st["headline"], font=font(F_SANS_B, 11),
                  fill=INK)
        yy += 15
        draw.text((x0 + 10, yy), "    " + st["source"] + " — deliberately excluded.",
                  font=font(F_SANS, 9), fill=GREY)
        yy += 15
    # MORE TODAY list
    my = y0 + 88
    draw.text((x0 + 2, my), "MORE TODAY", font=font(F_SANS_B, 12), fill=INK)
    my += 16
    for st in [s for s in STORIES if s["slot"] == "more"]:
        draw.text((x0 + 2, my), "• " + st["headline"], font=font(F_SANS, 11), fill=INK)
        my += 13


def draw_timeline(draw):
    y0 = 870
    draw.rectangle([14, y0, W - 14, y0 + 50], fill=(255, 255, 255),
                   outline=LIGHT_LINE, width=1)
    title = "THE DAY IN UTC"
    draw.text((24, y0 + 4), title, font=font(F_SANS_B, 12), fill=INK)
    draw.line([24, y0 + 34, W - 24, y0 + 34], fill=NAVY, width=2)
    span = W - 48
    for idx, ev in enumerate(TIMELINE):
        if ev["time"] == "day":
            fx = 0.93
        else:
            hh, mm = ev["time"].split(":")
            fx = (int(hh) + int(mm) / 60) / 24
        px = 24 + int(fx * span)
        draw.ellipse([px - 5, y0 + 29, px + 5, y0 + 39], fill=RED)
        draw.text((px - 14, y0 + 40), ev["time"], font=font(F_SANS_B, 9), fill=INK)
        # event label above the line; alternate two heights to avoid collisions
        ly = y0 + 6 if idx % 2 == 0 else y0 + 18
        if ev["time"] == "day":
            tw2 = draw.textlength(ev["text"], font=font(F_SANS, 9))
            draw.text((W - 24 - tw2, ly), ev["text"], font=font(F_SANS, 9), fill=INK)
        else:
            draw.text((px + 8, ly), ev["text"], font=font(F_SANS, 9), fill=INK)


def draw_ticker(draw):
    y0 = 926
    draw.rectangle([14, y0, W - 14, y0 + 52], fill=(24, 24, 24))
    draw.text((24, y0 + 4), "THE WIRE", font=font(F_SANS_B, 12), fill=GOLD)
    tickers = [s for s in STORIES if s["slot"] == "ticker"]
    half = len(tickers) // 2
    for row, group in enumerate((tickers[:half], tickers[half:])):
        line = " • ".join(s["headline"] for s in group)
        fnt = font(F_SANS, 9)
        while draw.textlength(line, font=fnt) > W - 48 and "•" in line:
            line = line.rsplit(" • ", 1)[0] + "  …"
        draw.text((24, y0 + 20 + row * 15), line, font=fnt, fill=(230, 230, 230))


def draw_footer(draw):
    y0 = 982
    draw.rectangle([0, y0, W, H], fill=PAPER)
    draw.text((14, y0 + 2),
              "CLAIM = a report we could not verify from a second source; shown as a claim, never as fact. "
              "OFFICIAL = government / central-bank release. REPORTED = named news agency.",
              font=font(F_SANS, 10), fill=GREY)
    draw.text((14, y0 + 16),
              "Sources: BLS, Statistics Canada, Eurostat, INSEE, RBI, UoM, Reuters, WSJ, ADP, S&P Global. "
              "All events 4 Dec 2026. UoM sentiment 55.7 (15:00 UTC); US moves mid-session, not the close.",
              font=font(F_SANS, 10), fill=GREY)
    draw.text((14, y0 + 30), "THE WORLD TODAY — 4 DECEMBER 2026",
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
