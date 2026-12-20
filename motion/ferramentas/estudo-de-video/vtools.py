#!/usr/bin/env python3
"""Kit de análise dos vídeos de referência (frames a cada 50 ms).

Uso (sempre com python3 -I; pasta-base = env ESTUDO_BASE, padrão motion/_entrada/_estudo):
  vtools.py frame  V07 12.35                 -> caminho do frame mais próximo de t
  vtools.py strip  V07 12.0 12.6 [--crop x0,y0,x1,y1] [--cols 12] [--w 160] [--step 1] OUT.jpg
                                              -> tira frame a frame (50 ms) entre t0 e t1; crop em % (0-100)
  vtools.py zoom   V07 12.35 x0,y0,x1,y1 OUT.jpg [--w 900]
                                              -> recorte ampliado de um frame (coordenadas em % 0-100)
  vtools.py color  V07 12.35 x,y [x,y ...]   -> hex médio (5x5 px) nos pontos (em % 0-100)
  vtools.py words  V07 [t0 t1]               -> palavras da transcrição com tempos (s)
  vtools.py speech V07                       -> estatísticas de fala (palavras, palavras/s, pausas)
  vtools.py energy V07 t0 t1                 -> energia de movimento (diff médio) a cada 50 ms no intervalo
  vtools.py info   V07                       -> métricas medidas (resumo do metricas.json)
"""
import sys, os, json, glob
from PIL import Image, ImageDraw, ImageFont

S = os.environ.get("ESTUDO_BASE", "motion/_entrada/_estudo")
STEP = 0.05
try:
    FONT = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 14)
except Exception:
    FONT = ImageFont.load_default()

def frames(v):
    return sorted(glob.glob(f"{S}/{v}/frames/f*.jpg"))

def idx(v, t):
    n = len(frames(v))
    return max(0, min(n - 1, int(round(float(t) / STEP))))

def opt(args, name, default, cast=str):
    if name in args:
        i = args.index(name); val = cast(args[i + 1]); del args[i:i + 2]; return val
    return default

def crop_pct(im, spec):
    if not spec: return im
    x0, y0, x1, y1 = [float(a) for a in spec.split(",")]
    W, H = im.size
    return im.crop((int(W * x0 / 100), int(H * y0 / 100), int(W * x1 / 100), int(H * y1 / 100)))

def main():
    a = sys.argv[1:]
    if not a: print(__doc__); return
    cmd, v = a[0], a[1]
    fr = frames(v)
    if cmd == "frame":
        print(fr[idx(v, a[2])])
    elif cmd == "strip":
        crop = opt(a, "--crop", None); cols = opt(a, "--cols", 12, int); w = opt(a, "--w", 160, int); st = opt(a, "--step", 1, int)
        t0, t1, out = float(a[2]), float(a[3]), a[4]
        ids = list(range(idx(v, t0), idx(v, t1) + 1, st))[:96]
        ims = []
        for i in ids:
            im = crop_pct(Image.open(fr[i]).convert("RGB"), crop)
            h = int(im.height * w / im.width); ims.append((im.resize((w, h), Image.LANCZOS), f"{i*STEP:.2f}s"))
        th = ims[0][0].height; rows = (len(ims) + cols - 1) // cols
        C = Image.new("RGB", (cols * (w + 3) + 3, rows * (th + 18) + 3), (15, 15, 18)); d = ImageDraw.Draw(C)
        for k, (im, lab) in enumerate(ims):
            r, c = divmod(k, cols); x = 3 + c * (w + 3); y = 3 + r * (th + 18)
            C.paste(im, (x, y)); d.text((x + 2, y + th + 1), lab, fill=(240, 240, 240), font=FONT)
        C.save(out, quality=88); print(out, C.size, f"{len(ims)} frames")
    elif cmd == "zoom":
        w = opt(a, "--w", 900, int)
        im = crop_pct(Image.open(fr[idx(v, a[2])]).convert("RGB"), a[3])
        h = int(im.height * w / im.width); im.resize((w, h), Image.LANCZOS).save(a[4], quality=90); print(a[4], (w, h))
    elif cmd == "color":
        im = Image.open(fr[idx(v, a[2])]).convert("RGB"); W, H = im.size
        for p in a[3:]:
            x, y = [float(q) for q in p.split(",")]
            cx, cy = int(W * x / 100), int(H * y / 100)
            box = im.crop((max(0, cx - 2), max(0, cy - 2), min(W, cx + 3), min(H, cy + 3)))
            import numpy as np
            r, g, b = [int(x) for x in np.asarray(box, dtype=np.float32).reshape(-1, 3).mean(0)]
            print(f"{p} -> #{r:02X}{g:02X}{b:02X}")
    elif cmd in ("words", "speech"):
        tj = json.load(open(f"{S}/{v}/transcript.json"))
        ws = [w for s in tj["segments"] for w in s.get("words", [])]
        if cmd == "words":
            t0 = float(a[2]) if len(a) > 2 else -1; t1 = float(a[3]) if len(a) > 3 else 1e9
            print(f"idioma={tj['language']} ({tj['language_probability']})")
            for s in tj["segments"]:
                print(f"[seg {s['start']:.2f}-{s['end']:.2f} no_speech={s['no_speech_prob']} logprob={s['avg_logprob']}]")
                print("   " + " ".join(f"{w['w'].strip()}@{w['s']:.2f}" for w in s.get('words', []) if t0 <= w['s'] <= t1))
        else:
            if not ws: print("sem palavras"); return
            dur = ws[-1]["e"] - ws[0]["s"]
            gaps = [(ws[i]["s"] - ws[i-1]["e"], ws[i-1]["e"]) for i in range(1, len(ws))]
            long_gaps = [(round(g, 2), round(t, 2)) for g, t in gaps if g > 0.35]
            print(f"palavras={len(ws)} fala de {ws[0]['s']:.2f}s a {ws[-1]['e']:.2f}s ({dur:.1f}s) -> {len(ws)/max(dur,0.1):.2f} palavras/s")
            print(f"1ª palavra em {ws[0]['s']:.2f}s · pausas >350 ms: {len(long_gaps)} {long_gaps[:20]}")
            low = [f"{w['w'].strip()}@{w['s']:.2f}(p={w['p']})" for w in ws if w['p'] < 0.5]
            print(f"palavras de baixa confiança: {low[:40]}")
    elif cmd == "energy":
        import numpy as np
        d = np.load(f"{S}/{v}/analise/diff.npy"); i0, i1 = idx(v, a[2]), idx(v, a[3])
        print(" ".join(f"{i*STEP:.2f}:{d[i]:.1f}" for i in range(i0, i1 + 1)))
    elif cmd == "info":
        m = json.load(open(f"{S}/{v}/analise/metricas.json"))
        for k, val in m.items():
            if k in ("energia_por_segundo", "shots"): val = str(val)[:400]
            print(f"{k}: {val}")
    else:
        print(__doc__)

if __name__ == "__main__":
    main()
