"""Assemble Paige's reels: slow-mo shots (Love in Motion renderer) + brand captions + end card.

python reel.py <name|all>
Outputs to ../out/reels/<name>.mp4 (with any real voice) and <name>_silent.mp4 (add a trending sound in Instagram).
"""
import os, subprocess, sys, shutil
sys.path.insert(0, "C:/Dev/love-in-motion-website/.claude/skills/wedding-reels/scripts")
import build_reel as br
import brand as b

ROOT = os.path.abspath("..")
OUT = os.path.join(ROOT, "out", "reels")
os.makedirs(OUT, exist_ok=True)
R = lambda c: "raw/" + c + ".mov"
C = {k: R(v) for k, v in dict(
    ritual="2fe5612698db4afeb7807a3b8f6482ea", laugh="be92396d2340460ba8fd4bde6a5e8977",
    studio="b805e81fdb644a0d9830573aadbc9b6a", hi="bf329df6e34148bab0ffb3edb15538f0",
    work="copy_24E4668D-925E-4835-B10E-92E628FC977B", cradle="copy_FF04EEFE-D2CC-4536-B140-C893147B9CF0",
    derma="f3a5675d03454aff8e28b6767cf7bc6e", jelly="f884f750a85843a99b9e4d580e46084a",
    towel="5d4bc41d3b3c401eaa6b01f32e10b2b2", flow="4d7a0e3d6f174fd4b88251625a4257d2").items()}


def run(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode:
        raise SystemExit(" ".join(cmd) + "\n" + r.stderr[-1500:])


def still(img, seg, out, push=0.04):
    n = int(seg * 30)
    run(["ffmpeg", "-v", "error", "-y", "-loop", "1", "-i", img, "-vf",
         f"scale=2160:3840,zoompan=z='1+{push}*on/{n}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=1:s=1080x1920:fps=30,"
         f"trim=end_frame={n},format=yuv420p", "-c:v", "libx264", "-crf", "14", "-preset", "fast", out])
    return out


def fps(src):
    r = subprocess.check_output(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries",
                                 "stream=r_frame_rate", "-of", "csv=p=0", os.path.join(ROOT, src)]).decode().strip()
    a, b_ = r.split("/")
    return float(a) / float(b_)


def fast_shot(i, s, d, tmp):
    """60 fps source at half speed: every real frame shown at 30 fps (no interpolation needed)."""
    seg = s.get("seg", 2.4)
    out = os.path.join(tmp, f"shot_{i:02d}.mp4")
    n = int(round(seg * 30))
    push = d["push"]
    z = f"1+{push}*on/{n}" if i % 2 == 0 else f"1+{push}*(1-on/{n})"
    vf = (f"scale=1080:1920:force_original_aspect_ratio=increase:flags=lanczos,crop=1080:1920,"
          f"setpts=2*PTS,fps=30,{br.GRADES[d['grade']]},trim=duration={seg},setpts=PTS-STARTPTS,"
          f"scale=2160:3840:flags=bicubic,zoompan=z='{z}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=1:s=1080x1920:fps=30")
    run(["ffmpeg", "-v", "error", "-y", "-ss", f"{s['in']:.3f}", "-t", f"{seg / 2 + 0.2:.3f}", "-i",
         os.path.join(ROOT, s["src"]), "-an", "-vf", vf, "-c:v", "libx264", "-crf", "14", "-preset", "fast",
         "-pix_fmt", "yuv420p", out])
    return out


def build(name, shots, captions=(), voice=None, end=True, end_line=None, grade="warm"):
    """shots: list of dict(src|img, in, seg, slow). captions: list of (start, end, lines, y)."""
    tmp = os.path.join(ROOT, "work", "tmp", name)
    reuse = os.environ.get("REUSE") == "1"
    if not reuse:
        shutil.rmtree(tmp, ignore_errors=True)
    os.makedirs(tmp, exist_ok=True)
    d = {"grade": grade, "push": 0.05, "seg": 2.4, "slow": 2.0}
    files = []
    for i, s in enumerate(shots):
        done = os.path.join(tmp, f"shot_{i:02d}.mp4")
        if reuse and os.path.exists(done) and os.path.getsize(done) > 1000:
            files.append(done)
        elif "img" in s:
            files.append(still(s["img"], s["seg"], os.path.join(tmp, f"shot_{i:02d}.mp4")))
        elif fps(s["src"]) >= 50 and s.get("slow", 2.0) == 2.0:
            files.append(fast_shot(i, s, d, tmp))
        else:
            files.append(br.render_shot(ROOT, i, s, d, tmp))
        print(f"  {name}: shot {i + 1}/{len(shots)}", flush=True)
    if end:
        card = b.end_card(os.path.join(tmp, "end.jpg"), *( [end_line] if end_line else []))
        files.append(still(card, 3.4, os.path.join(tmp, "shot_end.mp4"), push=0.03))
    with open(os.path.join(tmp, "list.txt"), "w") as f:
        f.writelines(f"file '{p.replace(os.sep, '/')}'\n" for p in files)
    base = os.path.join(tmp, "base.mp4")
    run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", os.path.join(tmp, "list.txt"), "-c", "copy", base])
    total = br.probe_duration(base)
    vf = []
    for k, (t0, t1, lines, y) in enumerate(captions):
        lh = 78
        for j, line in enumerate(lines):
            tf = os.path.join(tmp, f"cap{k}_{j}.txt")
            with open(tf, "w", encoding="utf-8") as fh:
                fh.write(line)
            a = (f"if(lt(t,{t0 + 0.5}),(t-{t0})/0.5,if(gt(t,{t1 - 0.5}),({t1}-t)/0.5,1))")
            vf.append(f"drawtext=fontfile='C\\:/Windows/Fonts/georgiai.ttf':textfile='{tf.replace(os.sep, '/').replace(':', chr(92) + ':')}'"
                      f":fontsize=60:fontcolor=0xF7F1EC:shadowcolor=black@0.55:shadowx=0:shadowy=3"
                      f":x=(w-text_w)/2:y={y + j * lh}-text_h/2:alpha='{a}':enable='between(t,{t0},{t1})'")
    vf.append(f"noise=alls=3:allf=t,fade=t=in:d=0.5,fade=t=out:st={total - 0.6:.2f}:d=0.6,format=yuv420p")
    silent = os.path.join(OUT, f"{name}_silent.mp4")
    run(["ffmpeg", "-v", "error", "-y", "-i", base, "-f", "lavfi", "-t", f"{total:.3f}", "-i", "anullsrc=r=48000:cl=stereo",
         "-vf", ",".join(vf), "-map", "0:v", "-map", "1:a", "-shortest",
         "-c:v", "libx264", "-crf", "18", "-preset", "medium", "-profile:v", "high", "-c:a", "aac",
         "-movflags", "+faststart", silent])
    if voice:  # real voice from the source, placed at 'at' seconds
        ms = int(voice["at"] * 1000)
        run(["ffmpeg", "-v", "error", "-y", "-i", silent, "-ss", str(voice["in"]), "-t", str(voice["dur"]),
             "-i", os.path.join(ROOT, voice["src"]), "-filter_complex",
             f"[1:a]afade=t=out:st={voice['dur'] - 0.4}:d=0.4,adelay={ms}|{ms},apad,atrim=duration={total:.3f},"
             f"loudnorm=I=-16:TP=-1.5[a]", "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k",
             "-movflags", "+faststart", os.path.join(OUT, f"{name}.mp4")])
    # review sheet: middle frame of every shot
    t, frames = 0, []
    for p in files:
        dd = br.probe_duration(p); frames.append(t + dd / 2); t += dd
    sel = "+".join(f"eq(n\\,{int(x * 30)})" for x in frames)
    run(["ffmpeg", "-v", "error", "-y", "-i", silent, "-vf", f"select='{sel}',scale=270:480,tile={len(frames)}x1",
         "-frames:v", "1", "-fps_mode", "vfr", os.path.join(ROOT, "work", "review", f"{name}.jpg")])
    print(f"done {name}: {total:.1f}s", flush=True)


S = lambda k, i, seg=2.4, slow=2.0: {"src": C[k], "in": i, "seg": seg, "slow": slow}
REELS = {
    # 1. signature reel: the ritual, slow and intimate, ends on the client's laugh
    "01_more_than_skin": dict(shots=[
        S("studio", 3.2), S("ritual", 0.3), S("ritual", 8.6), S("cradle", 14.0), S("ritual", 22.6),
        S("cradle", 2.0), S("jelly", 0.5), S("derma", 2.3), S("ritual", 30.0), S("work", 6.0),
        S("ritual", 34.0, 2.4), S("laugh", 9.2, 3.2)],
        captions=[(0.5, 7.4, ["it's more than skin."], 900), (7.6, 14.6, ["it's energy."], 900),
                  (14.8, 21.8, ["it's release."], 900), (22.0, 29.6, ["mind, body, soul."], 900)]),
    # 2. meet Paige: her own intro (real voice) then what she does
    "02_meet_paige": dict(shots=[
        S("hi", 0.0, 5.0, 1.0), S("ritual", 0.3), S("derma", 2.3), S("jelly", 0.5), S("cradle", 8.0), S("laugh", 9.2, 3.0)],
        captions=[(5.2, 7.3, ["holistic facials", "& buccal massage"], 880), (7.5, 12.1, ["dermaplaning, peels", "& glow treatments"], 880),
                  (12.3, 18.6, ["tempe, arizona"], 900)],
        voice={"src": C["hi"], "in": 0.0, "dur": 5.0, "at": 0.0}),
    # 3. glass skin short
    "03_glass_skin": dict(shots=[
        S("derma", 0.1, 2.2), S("derma", 2.3, 2.2), S("derma", 3.7, 2.2), S("jelly", 0.4, 2.4), S("jelly", 1.7, 2.2), S("laugh", 9.2, 2.8)],
        captions=[(0.4, 6.4, ["glass skin,"], 900), (6.6, 13.6, ["the holistic way."], 900)]),
}

if __name__ == "__main__":
    os.makedirs(os.path.join(ROOT, "work", "review"), exist_ok=True)
    want = sys.argv[1:] or ["all"]
    for n, spec in REELS.items():
        if "all" in want or n in want:
            build(n, **spec)
