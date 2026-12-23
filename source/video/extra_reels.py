"""Results (before/after wipes) and Kind Words (review cards over slow-mo footage) reels, frame by frame."""
import os, subprocess, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageOps
import brand as b

ROOT = os.path.abspath("..")
OUT = os.path.join(ROOT, "out", "reels")
W, H, FPS = 1080, 1920, 30


def writer(path):
    return subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
                             "-r", str(FPS), "-i", "-", "-f", "lavfi", "-i", "anullsrc=r=48000:cl=stereo",
                             "-vf", "noise=alls=3:allf=t,format=yuv420p", "-shortest", "-c:v", "libx264", "-crf", "18",
                             "-preset", "medium", "-c:a", "aac", "-movflags", "+faststart", path], stdin=subprocess.PIPE)


def ease(x):
    x = min(max(x, 0), 1)
    return x * x * (3 - 2 * x)


def fade(img, a):
    return Image.blend(Image.new("RGB", img.size, b.COCOA), img, a) if a < 1 else img


def results():
    pairs = [("ba6", "jet plasma", "fine lines"), ("ba7", "jet plasma", "texture & tone"),
             ("ba2", "customized facial", "glow & hydration"), ("ba5", "customized facial", "redness & tone")]
    p = writer(os.path.join(OUT, "04_real_results_silent.mp4"))
    title = Image.open(b.title_card(["real skin.", "real results."], os.path.join(ROOT, "work", "cards", "t_results.jpg"), "by paige lissoy")).convert("RGB")
    for f in range(int(2.2 * FPS)):
        p.stdin.write(np.asarray(fade(title, ease(f / 15) * ease((2.2 * FPS - f) / 10))).tobytes())
    for n, treat, what in pairs:
        bef = Image.open(os.path.join(ROOT, "site", "img", "results", f"{n}-before.jpg")).convert("RGB")
        aft = Image.open(os.path.join(ROOT, "site", "img", "results", f"{n}-after.jpg")).convert("RGB")
        box = (960, 1240)
        bef, aft = ImageOps.fit(bef, box), ImageOps.fit(aft, box)
        mask = Image.new("L", box, 0)
        ImageDraw.Draw(mask).rounded_rectangle((0, 0, *box), 36, fill=255)
        base = Image.new("RGB", (W, H), b.COCOA)
        d = ImageDraw.Draw(base)
        b.tracked(d, (W / 2, 205), treat.upper(), b.sans_l(34), b.ROSE, 0.32)
        d.text((W / 2, 1730), what, font=b.serif_i(64), fill=b.CREAM, anchor="mm")
        x0, y0 = (W - box[0]) // 2, 300
        total = int(3.8 * FPS)
        for f in range(total):
            t = f / FPS
            k = ease((t - 1.1) / 1.1)  # wipe from 1.1s to 2.2s
            frame = base.copy()
            cut = int(box[0] * k)
            comp = bef.copy()
            if cut:
                comp.paste(aft.crop((0, 0, cut, box[1])), (0, 0))
            frame.paste(comp, (x0, y0), mask)
            dd = ImageDraw.Draw(frame)
            if 0 < cut < box[0]:
                dd.line((x0 + cut, y0, x0 + cut, y0 + box[1]), fill=b.GOLD, width=4)
            lab = "after" if k > 0.5 else "before"
            dd.text((W / 2, y0 + box[1] + 62), lab, font=b.serif_i(52), fill=b.GOLD, anchor="mm")
            a = ease(f / 8) * ease((total - f) / 8)
            p.stdin.write(np.asarray(fade(frame, a)).tobytes())
    end = Image.open(b.end_card(os.path.join(ROOT, "work", "cards", "end.jpg"))).convert("RGB")
    for f in range(int(3.2 * FPS)):
        p.stdin.write(np.asarray(fade(end, ease(f / 12) * ease((3.2 * FPS - f) / 15))).tobytes())
    p.stdin.close(); p.wait()
    print("done results")


def kind_words():
    quotes = ["Paige has the heart and hands of a goddess.",
              "An out of body experience. I left feeling completely rejuvenated.",
              "Every step felt intentional and elevated. Nothing has ever compared to this.",
              "She genuinely cared about my relaxation, not just my skin.",
              "My face looks and feels like silk."]
    per = 4.0
    dur = per * len(quotes) + 1.0
    src = os.path.join(ROOT, "raw", "2fe5612698db4afeb7807a3b8f6482ea.mov")
    # background: the massage, half speed, warm, softly blurred and darkened
    bg = subprocess.Popen(["ffmpeg", "-v", "error", "-ss", "19", "-t", f"{dur / 2 + 0.3}", "-i", src, "-an", "-vf",
                           f"setpts=2*PTS,fps=30,scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},"
                           "colortemperature=temperature=6000:mix=0.6,gblur=sigma=14,eq=brightness=-0.12:saturation=0.9",
                           "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
    cards = [Image.open(b.quote_card(q, os.path.join(ROOT, "work", "cards", f"q{i}.png"))) for i, q in enumerate(quotes)]
    head = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    hd = ImageDraw.Draw(head)
    hd.text((W / 2, 330), "kind words", font=b.serif_i(92), fill=b.CREAM + (255,), anchor="mm")
    b.tracked(hd, (W / 2, 430), "FROM REAL CLIENTS", b.sans_l(30), b.BLUSH + (255,), 0.32)
    p = writer(os.path.join(OUT, "05_kind_words_silent.mp4"))
    n = int(dur * FPS)
    for f in range(n):
        raw = bg.stdout.read(W * H * 3)
        if len(raw) < W * H * 3:
            break
        fr = Image.frombuffer("RGB", (W, H), raw).convert("RGBA")
        fr = Image.alpha_composite(fr, head)
        t = f / FPS - 0.5
        i = int(t // per)
        if 0 <= i < len(cards):
            lt = t - i * per
            a = ease(lt / 0.5) * ease((per - lt) / 0.5)
            c = cards[i].copy()
            c.putalpha(c.getchannel("A").point(lambda v: int(v * a)))
            off = int((1 - ease(lt / 0.6)) * 40)
            layer = Image.new("RGBA", (W, H), (0, 0, 0, 0)); layer.paste(c, (0, off), c)
            fr = Image.alpha_composite(fr, layer)
        g = ease(f / 12) * ease((n - f) / 12)
        p.stdin.write(np.asarray(fade(fr.convert("RGB"), g)).tobytes())
    bg.stdout.close(); bg.wait()
    # end card
    end = Image.open(os.path.join(ROOT, "work", "cards", "end.jpg")).convert("RGB")
    for f in range(int(3.2 * FPS)):
        p.stdin.write(np.asarray(fade(end, ease(f / 12) * ease((3.2 * FPS - f) / 15))).tobytes())
    p.stdin.close(); p.wait()
    print("done kind words")


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    which = sys.argv[1:] or ["results", "kind"]
    if "results" in which: results()
    if "kind" in which: kind_words()
