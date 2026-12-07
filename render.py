"""Render the 20261207 'World in One Day' front page (v2, photo edition).

Layout: navy masthead, date + kicker, UTC timeline with a photo thumb,
numbers band, 11 photo cards, world map panel, ALSO briefs, date-check
footer. Card photos are cropped from two generated 3x2 press-photo
sheets in assets/. Output: entry.png, exactly 1024x1024.
"""
import json
import os

from PIL import Image, ImageDraw, ImageFont, ImageOps

HERE = os.path.dirname(os.path.abspath(__file__))
W = 1024
NAVY = (13, 27, 48)
NAVY2 = (20, 40, 68)
RED = (196, 30, 45)
PAPER = (250, 249, 246)
INK = (22, 24, 28)
GREY = (96, 102, 112)
LIGHT = (232, 234, 238)
GOLD = (232, 178, 60)

FB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FR = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
FS = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def fit(draw, text, path, size, max_w, min_size=9):
    """Shrink font until text fits max_w; return (font, text)."""
    s = size
    while s > min_size:
        f = font(path, s)
        if draw.textlength(text, font=f) <= max_w:
            return f, text
        s -= 1
    f = font(path, min_size)
    while text and draw.textlength(text + "…", font=f) > max_w:
        text = text[:-1]
    return f, text + ("…" if text else text)


def wrap(draw, text, path, size, max_w, max_lines):
    words = text.split()
    lines, cur = [], ""
    f = font(path, size)
    for w_ in words:
        t = (cur + " " + w_).strip()
        if draw.textlength(t, font=f) <= max_w:
            cur = t
        else:
            lines.append(cur)
            cur = w_
            if len(lines) == max_lines:
                break
    if cur and len(lines) < max_lines:
        lines.append(cur)
    return lines


SHEETS = {}


def cell_image(sheet, row, col, size, centering=(0.5, 0.5)):
    """Crop one panel of a 3x2 sheet and fit it to size (w, h)."""
    if sheet not in SHEETS:
        name = [f for f in os.listdir(os.path.join(HERE, "assets"))
                if f"sheet-{sheet.lower()}" in f and f.endswith(".webp")][0]
        SHEETS[sheet] = Image.open(os.path.join(HERE, "assets", name)).convert("RGB")
    img = SHEETS[sheet]
    cw, ch = img.width // 3, img.height // 2
    box = (col * cw + 10, row * ch + 10, (col + 1) * cw - 10, (row + 1) * ch - 10)
    return ImageOps.fit(img.crop(box), size, centering=centering)


LAND = [
    "                                                                ",
    "        ▄▄▄                                                       ",
    "     ▄██████▄        ▄▄      ▄███████▄▄      ▄▄                   ",
    "    ██████████     ▄████▄  ██████████████  ▄████                  ",
    "     ▀██████▀     ████████ ████████████████ ██████                ",
    "      ▀███▀        ▀████▀   ▀████████████▀  ▀████▀   ▄▄           ",
    "     ▄███▄            ▄▄      ▀██████▀        ▀▀   ▄████▄         ",
    "    ███████          ████▄      █████              ████████       ",
    "    ████████         ██████     █████               ▀████▀        ",
    "     ██████           ████     ██████                             ",
    "      ████            ▄███    ████████                            ",
    "      ▀██▀           █████   █████████          ▄                 ",
    "                      ███    ██████████        ██                 ",
    "                      ▀█▀     ▀███████▀       ████                ",
    "                                            ██████               ",
    "                                             ▀██▀                 ",
    "                                                                ",
    "                                                                ",
]

PINS = {1: (0.585, 0.34), 2: (0.612, 0.44), 3: (0.540, 0.30), 4: (0.520, 0.40),
        5: (0.470, 0.55), 6: (0.800, 0.38), 7: (0.120, 0.32), 8: (0.175, 0.44),
        9: (0.435, 0.50), 10: (0.865, 0.74), 11: (0.655, 0.35)}


def draw_map(draw, img, x0, y0, w, h):
    draw.rectangle([x0, y0, x0 + w, y0 + h], fill=NAVY2)
    draw.text((x0 + 8, y0 + 5), "WHERE IT HAPPENED", font=font(FB, 11), fill=(255, 255, 255))
    rows = len(LAND)
    cols = max(len(r) for r in LAND)
    gx, gy = x0 + 8, y0 + 24
    gw, gh = w - 16, h - 30
    sx, sy = gw / cols, gh / rows
    for ri, line in enumerate(LAND):
        for ci, ch_ in enumerate(line):
            if ch_ in "█▄▀":
                cx, cy = gx + ci * sx, gy + ri * sy
                draw.ellipse([cx, cy, cx + 2.4, cy + 2.4], fill=(140, 165, 195))
    for n, (fx, fy) in PINS.items():
        cx, cy = gx + fx * gw, gy + fy * gh
        r = 7
        draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=RED, outline=(255, 255, 255), width=1)
        t = str(n)
        f = font(FB, 8 if n < 10 else 7)
        tw = draw.textlength(t, font=f)
        draw.text((cx - tw / 2, cy - 4.5), t, font=f, fill=(255, 255, 255))


def main():
    data = json.load(open(os.path.join(HERE, "stories.json")))
    img = Image.new("RGB", (W, W), PAPER)
    d = ImageDraw.Draw(img)

    # masthead
    d.rectangle([0, 0, W, 56], fill=NAVY)
    d.text((18, 10), "THE WORLD IN ONE DAY", font=font(FS, 30), fill=(255, 255, 255))
    mr = data["masthead_right"]
    f = font(FB, 11)
    d.text((W - 18 - d.textlength(mr, font=f), 22), mr, font=f, fill=GOLD)

    # date + kicker
    d.text((18, 66), data["date_line"], font=font(FS, 37), fill=INK)
    kf = font(FB, 14)
    for i, line in enumerate(wrap(d, data["kicker"], FB, 14, W - 36, 2)):
        d.text((18, 112 + i * 18), line, font=kf, fill=RED)

    # timeline band with photo thumb on the right
    ty = 152
    d.rectangle([0, ty, W, ty + 46], fill=LIGHT)
    d.text((18, ty + 2), "THE DAY IN UTC", font=font(FB, 8), fill=NAVY)
    items = data["timeline"]
    colw = 218
    for i, (tm, ev) in enumerate(items):
        cx = 18 + (i % 3) * colw
        cy = ty + 15 + (i // 3) * 15
        d.text((cx, cy), tm, font=font(FB, 9), fill=RED)
        f2, ev2 = fit(d, ev, FR, 9, colw - 34, min_size=8)
        d.text((cx + 33, cy), ev2, font=f2, fill=INK)
    thumb = cell_image("B", 1, 2, (330, 46))
    img.paste(thumb, (W - 330, ty))

    # numbers band
    ny = 198
    d.rectangle([0, ny, W, ny + 58], fill=NAVY)
    d.text((18, ny + 4), "MONDAY IN NUMBERS", font=font(FB, 10), fill=GOLD)
    nw = (W - 36) // 6
    for i, (val, lab) in enumerate(data["numbers"]):
        cx = 18 + i * nw
        f3, v = fit(d, val, FS, 24, nw - 8)
        d.text((cx, ny + 16), v, font=f3, fill=(255, 255, 255))
        f4, lab2 = fit(d, lab, FR, 8, nw - 6, min_size=7)
        d.text((cx, ny + 45), lab2, font=f4, fill=(170, 185, 205))

    # cards
    cards = data["cards"]
    gx, gy = 14, 266
    cw, chh, gap = 330, 140, 8
    for idx, c in enumerate(cards):
        row, col = divmod(idx, 3)
        if idx >= 9:
            row, col = 3, idx - 9
        x0 = gx + col * (cw + gap)
        y0 = gy + row * (chh + gap)
        d.rectangle([x0, y0, x0 + cw, y0 + chh], fill=(255, 255, 255), outline=(205, 208, 214))
        cen = (0.5, 0.78) if c["n"] == 8 else (0.5, 0.5)
        strip = cell_image(c["sheet"], c["cell"][0], c["cell"][1], (cw - 2, 50), centering=cen)
        img.paste(strip, (x0 + 1, y0 + 1))
        d.rectangle([x0 + 1, y0 + 1, x0 + 28, y0 + 51], fill=NAVY)
        nt = str(c["n"])
        nf = font(FB, 14)
        d.text((x0 + 15 - d.textlength(nt, font=nf) / 2, y0 + 17), nt, font=nf, fill=(255, 255, 255))
        d.text((x0 + 8, y0 + 54), c["cat"], font=font(FB, 9), fill=RED)
        chip = c["status"]
        cf = font(FB, 8)
        chw = d.textlength(chip, font=cf) + 8
        d.rectangle([x0 + cw - chw - 6, y0 + 52, x0 + cw - 6, y0 + 65], fill=NAVY)
        d.text((x0 + cw - chw - 2, y0 + 54), chip, font=cf, fill=(255, 255, 255))
        hf, _ = fit(d, c["headline"], FB, 15, cw - 16)
        for j, line in enumerate(wrap(d, c["headline"], FB, 15, cw - 16, 2)):
            d.text((x0 + 8, y0 + 68 + j * 16), line, font=hf, fill=INK)
        sf, s = fit(d, c["summary"], FR, 10, cw - 16)
        d.text((x0 + 8, y0 + 103), s, font=sf, fill=(52, 56, 64))
        wf, wtxt = fit(d, "WHY: " + c["why"], FR, 9, cw - 16, min_size=8)
        d.text((x0 + 8, y0 + 117), wtxt, font=wf, fill=GREY)
        d.text((x0 + 8, y0 + 129), "— " + c["source"], font=font(FR, 8), fill=GREY)

    # map panel in row 4, third slot
    mx = gx + 2 * (cw + gap)
    my = gy + 3 * (chh + gap)
    draw_map(d, img, mx, my, cw, chh)

    # ALSO band: 3 columns so all 22 briefs fit at a readable size
    ay = gy + 4 * (chh + gap) + 6
    d.rectangle([0, ay, W, ay + 128], fill=(255, 255, 255), outline=(205, 208, 214))
    d.text((18, ay + 5), "ALSO ON MONDAY", font=font(FB, 12), fill=NAVY)
    briefs = data["also"]
    per = (len(briefs) + 2) // 3
    col_w = (W - 36) // 3
    for col_i in range(3):
        chunk = briefs[col_i * per:(col_i + 1) * per]
        cx = 18 + col_i * col_w
        for j, (txt, src) in enumerate(chunk):
            by = ay + 26 + j * 13
            line = "· " + txt
            f5, line2 = fit(d, line, FR, 10, col_w - 46)
            d.text((cx, by), line2, font=f5, fill=INK)
            sf2 = font(FB, 7)
            d.text((cx + d.textlength(line2, font=f5) + 4, by + 2), src, font=sf2, fill=RED)

    # footer
    fy = ay + 134
    d.rectangle([0, fy, W, W], fill=NAVY)
    for j, line in enumerate(wrap(d, data["date_check"], FR, 9, W - 36, 2)):
        d.text((18, fy + 5 + j * 12), line, font=font(FR, 9), fill=(200, 210, 225))

    img.save(os.path.join(HERE, "entry.png"))
    print("saved entry.png", img.size)


if __name__ == "__main__":
    main()
