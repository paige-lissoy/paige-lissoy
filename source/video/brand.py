"""Paige Lissoy brand helpers: colors, fonts, caption overlays and cards (PIL)."""
import os, random
from PIL import Image, ImageDraw, ImageFilter, ImageFont

W, H = 1080, 1920
COCOA = (43, 30, 27)
WINE = (110, 43, 51)
ROSE = (201, 161, 154)
BLUSH = (239, 220, 213)
CREAM = (247, 241, 236)
GOLD = (184, 145, 106)

F = "C:/Windows/Fonts/"
def serif(size): return ImageFont.truetype(F + "georgia.ttf", size)
def serif_i(size): return ImageFont.truetype(F + "georgiai.ttf", size)
def sans_l(size): return ImageFont.truetype(F + "segoeuil.ttf", size)


def tracked(draw, xy, text, font, fill, spacing=0.18, anchor="center"):
    """Letter-spaced text centered on xy."""
    s = font.size * spacing
    widths = [draw.textlength(c, font=font) for c in text]
    total = sum(widths) + s * (len(text) - 1)
    x = xy[0] - total / 2 if anchor == "center" else xy[0]
    for c, w in zip(text, widths):
        draw.text((x, xy[1]), c, font=font, fill=fill, anchor="lm")
        x += w + s


def caption(lines, out, y=880, size=58, italic=True, color=CREAM, w=W, h=H):
    """Transparent overlay: small lowercase serif lines with a soft shadow, Love in Motion style."""
    img = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    sh = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    font = serif_i(size) if italic else serif(size)
    d, ds = ImageDraw.Draw(img), ImageDraw.Draw(sh)
    lh = int(size * 1.35)
    for i, line in enumerate(lines):
        ds.text((w / 2, y + i * lh + 3), line, font=font, fill=(0, 0, 0, 150), anchor="mm")
        d.text((w / 2, y + i * lh), line, font=font, fill=color + (255,), anchor="mm")
    sh = sh.filter(ImageFilter.GaussianBlur(10))
    Image.alpha_composite(sh, img).save(out)
    return out


def grain(img, amount=6, seed=1):
    random.seed(seed)
    n = Image.effect_noise(img.size, 40).convert("L")
    n = n.point(lambda v: 128 + (v - 128) * amount // 40)
    return Image.blend(img.convert("RGB"), Image.merge("RGB", (n, n, n)), 0.04)


def stars(d, cx, cy, r, color, n=5, gap=2.9):
    import math
    for k in range(n):
        x = cx + (k - (n - 1) / 2) * r * gap
        pts = []
        for j in range(10):
            a = -math.pi / 2 + j * math.pi / 5
            rr = r if j % 2 == 0 else r * 0.42
            pts.append((x + rr * math.cos(a), cy + rr * math.sin(a)))
        d.polygon(pts, fill=color)


def monogram(d, cx, cy, r, color, width=2):
    d.ellipse((cx - r, cy - r, cx + r, cy + r), outline=color, width=width)
    d.text((cx, cy + 2), "PL", font=serif_i(int(r * 0.9)), fill=color, anchor="mm")


def end_card(out, line="book your facial  ·  link in bio", w=W, h=H):
    img = Image.new("RGB", (w, h), COCOA)
    # soft wine glow
    glow = Image.new("RGB", (w, h), WINE)
    mask = Image.new("L", (w, h), 0)
    ImageDraw.Draw(mask).ellipse((-w * .3, h * .15, w * 1.3, h * .85), fill=150)
    img = Image.composite(glow, img, mask.filter(ImageFilter.GaussianBlur(220)))
    d = ImageDraw.Draw(img)
    cy = h // 2
    monogram(d, w // 2, cy - 330, 70, GOLD)
    d.text((w / 2, cy - 120), "Paige Lissoy", font=serif(104), fill=CREAM, anchor="mm")
    tracked(d, (w / 2, cy), "HOLISTIC ESTHETICIAN", sans_l(34), ROSE, 0.32)
    d.line((w / 2 - 60, cy + 70, w / 2 + 60, cy + 70), fill=GOLD, width=2)
    d.text((w / 2, cy + 150), "more than skin.", font=serif_i(60), fill=BLUSH, anchor="mm")
    tracked(d, (w / 2, cy + 330), line.upper(), sans_l(28), CREAM, 0.22)
    grain(img).save(out, quality=95)
    return out


def title_card(lines, out, sub=None, w=W, h=H):
    img = Image.new("RGB", (w, h), COCOA)
    d = ImageDraw.Draw(img)
    y = h // 2 - (len(lines) - 1) * 50
    for i, l in enumerate(lines):
        d.text((w / 2, y + i * 100), l, font=serif_i(84), fill=CREAM, anchor="mm")
    if sub:
        tracked(d, (w / 2, y + len(lines) * 100 + 40), sub.upper(), sans_l(30), ROSE, 0.3)
    grain(img).save(out, quality=95)
    return out


def quote_card(text, out, who="client review", w=W, h=H):
    """Transparent overlay: blush card with a review quote."""
    import textwrap
    img = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    font = serif_i(56)
    lines = textwrap.wrap(text, 26)
    lh = 78
    ch = 260 + lh * len(lines)
    x0, y0 = 90, h // 2 - ch // 2
    shadow = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    ImageDraw.Draw(shadow).rounded_rectangle((x0 + 6, y0 + 14, w - x0 + 6, y0 + ch + 14), 36, fill=(0, 0, 0, 110))
    img = Image.alpha_composite(img, shadow.filter(ImageFilter.GaussianBlur(24)))
    d = ImageDraw.Draw(img)
    d.rounded_rectangle((x0, y0, w - x0, y0 + ch), 36, fill=CREAM + (244,))
    stars(d, w / 2, y0 + 70, 18, GOLD)
    for i, l in enumerate(lines):
        d.text((w / 2, y0 + 150 + i * lh), l, font=font, fill=COCOA, anchor="mm")
    tracked(d, (w / 2, y0 + ch - 70), who.upper(), sans_l(26), WINE, 0.3)
    img.save(out)
    return out
