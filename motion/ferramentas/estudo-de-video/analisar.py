# Analisa os frames (1 a cada 50 ms) de cada vídeo:
#  - energia de movimento, cortes/transições, ritmo (ASL), tempo parado
#  - paleta dominante + acento
#  - contact sheets: visão geral (1 frame/s), gancho (0–3 s a cada 100 ms),
#    storyboard (1º frame de cada shot) e transições (50 ms a 50 ms)
import json, os, sys, glob, colorsys
import numpy as np
from PIL import Image, ImageDraw, ImageFont

S = os.environ.get("ESTUDO_BASE", "motion/_entrada/_estudo")
STEP = 0.05
FONT = None
for p in ["/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
          "/usr/share/fonts/opentype/inter/Inter-Bold.otf"]:
    if os.path.exists(p):
        FONT = ImageFont.truetype(p, 15); break
if FONT is None:
    FONT = ImageFont.load_default()

def load_small(path, w=72):
    im = Image.open(path).convert("RGB")
    h = int(im.height * w / im.width)
    return im.resize((w, h), Image.BILINEAR)

def sheet(paths_labels, cols, tw, out, title=None):
    if not paths_labels: return None
    ims = []
    for p, lab in paths_labels:
        im = Image.open(p).convert("RGB")
        th = int(im.height * tw / im.width)
        ims.append((im.resize((tw, th), Image.LANCZOS), lab))
    th = ims[0][0].height
    lab_h = 20
    top = 28 if title else 0
    rows = (len(ims) + cols - 1) // cols
    W = cols * tw + (cols + 1) * 4
    H = top + rows * (th + lab_h + 4) + 4
    canvas = Image.new("RGB", (W, H), (18, 18, 22))
    d = ImageDraw.Draw(canvas)
    if title:
        d.text((8, 5), title, fill=(255, 220, 90), font=FONT)
    for k, (im, lab) in enumerate(ims):
        r, c = divmod(k, cols)
        x = 4 + c * (tw + 4); y = top + 4 + r * (th + lab_h + 4)
        canvas.paste(im, (x, y))
        d.text((x + 3, y + th + 2), lab, fill=(235, 235, 235), font=FONT)
    canvas.save(out, quality=86)
    return out

def palette(frames_rgb, n=6):
    arr = np.concatenate([np.asarray(f).reshape(-1, 3) for f in frames_rgb])
    im = Image.fromarray(arr.reshape(1, -1, 3).astype(np.uint8))
    q = im.quantize(colors=n, method=Image.Quantize.MEDIANCUT)
    pal = q.getpalette()[:n * 3]
    cnt = sorted(q.getcolors(), reverse=True)
    tot = sum(c for c, _ in cnt)
    dom = [("#%02X%02X%02X" % tuple(pal[i*3:i*3+3]), round(100 * c / tot, 1)) for c, i in cnt]
    # acento: pixels saturados e claros
    f = arr.astype(np.float32) / 255
    mx = f.max(1); mn = f.min(1)
    sat = np.where(mx > 0, (mx - mn) / np.maximum(mx, 1e-6), 0)
    m = (sat > 0.45) & (mx > 0.45)
    acc = []
    if m.sum() > 200:
        sub = arr[m]
        im2 = Image.fromarray(sub.reshape(1, -1, 3).astype(np.uint8))
        q2 = im2.quantize(colors=3, method=Image.Quantize.MEDIANCUT)
        p2 = q2.getpalette()[:9]; c2 = sorted(q2.getcolors(), reverse=True)
        acc = ["#%02X%02X%02X" % tuple(p2[i*3:i*3+3]) for c, i in c2]
    return dom, acc, round(100 * float(m.mean()), 2)

def analyze(vid):
    d = f"{S}/{vid}"
    frames = sorted(glob.glob(f"{d}/frames/f*.jpg"))
    if not frames:
        print(vid, "sem frames"); return
    out = f"{d}/analise"; os.makedirs(out, exist_ok=True)
    n = len(frames)
    small = [load_small(p) for p in frames]
    g = np.stack([np.asarray(s.convert("L"), dtype=np.float32) for s in small])
    rgb = [np.asarray(s, dtype=np.float32) for s in small]
    diff = np.zeros(n)
    hdiff = np.zeros(n)
    for i in range(1, n):
        diff[i] = np.abs(g[i] - g[i-1]).mean()
        h1 = np.histogram(g[i], 32, (0, 255))[0]; h0 = np.histogram(g[i-1], 32, (0, 255))[0]
        hdiff[i] = 0.5 * np.abs(h1 / h1.sum() - h0 / h0.sum()).sum()
    luma = g.mean((1, 2))
    satv = []
    for f in rgb:
        mx = f.max(2); mn = f.min(2)
        satv.append(float(np.where(mx > 0, (mx - mn) / np.maximum(mx, 1e-6), 0).mean()))
    med = float(np.median(diff[1:])) if n > 1 else 0
    mad = float(np.median(np.abs(diff[1:] - med))) if n > 1 else 0
    thr = max(18.0, med + 8 * mad)
    ev = [i for i in range(1, n) if diff[i] > thr or (hdiff[i] > 0.35 and diff[i] > 10)]
    # agrupa eventos consecutivos (transições de vários frames)
    groups = []
    for i in ev:
        if groups and i - groups[-1][-1] <= 3: groups[-1].append(i)
        else: groups.append([i])
    cuts = [grp[int(np.argmax([diff[j] for j in grp]))] for grp in groups]
    bounds = [0] + cuts + [n]
    shots = [(bounds[k] * STEP, bounds[k+1] * STEP) for k in range(len(bounds) - 1) if bounds[k+1] > bounds[k]]
    lens = [b - a for a, b in shots]
    dur = n * STEP
    # energia por segundo e trechos parados
    per_s = [round(float(diff[int(s/STEP):int((s+1)/STEP)].mean()), 2) for s in range(int(np.ceil(dur)))]
    still = diff < 1.2
    longest, cur, start_best, cur_start = 0, 0, 0, 0
    for i in range(n):
        if still[i]:
            if cur == 0: cur_start = i
            cur += 1
            if cur > longest: longest, start_best = cur, cur_start
        else: cur = 0
    dom, acc, accpct = palette([small[i] for i in range(0, n, max(1, n // 60))])
    metrics = {
        "id": vid, "frames_50ms": n, "duracao_s": round(dur, 2),
        "limiar_corte": round(thr, 2), "mediana_diff": round(med, 2),
        "n_cortes_ou_transicoes": len(cuts),
        "cortes_por_minuto": round(len(cuts) / dur * 60, 1) if dur else 0,
        "shot_medio_s": round(float(np.mean(lens)), 2) if lens else None,
        "shot_mediano_s": round(float(np.median(lens)), 2) if lens else None,
        "shot_mais_longo_s": round(float(max(lens)), 2) if lens else None,
        "eventos_t": [round(c * STEP, 2) for c in cuts],
        "eventos_frames_multiplos": [[round(j*STEP, 2) for j in grp] for grp in groups if len(grp) > 1],
        "energia_media": round(float(diff[1:].mean()), 2),
        "pct_tempo_em_movimento": round(100 * float((diff[1:] > 2.5).mean()), 1),
        "maior_trecho_parado_s": round(longest * STEP, 2), "maior_trecho_parado_inicio_s": round(start_best * STEP, 2),
        "energia_por_segundo": per_s,
        "luma_media": round(float(luma.mean()), 1), "luma_min": round(float(luma.min()), 1), "luma_max": round(float(luma.max()), 1),
        "saturacao_media": round(float(np.mean(satv)), 3),
        "paleta_dominante": dom, "acento": acc, "pct_pixels_acento": accpct,
        "shots": [[round(a, 2), round(b, 2)] for a, b in shots],
    }
    json.dump(metrics, open(f"{out}/metricas.json", "w"), ensure_ascii=False, indent=1)
    np.save(f"{out}/diff.npy", diff)
    # gráfico de energia
    W, H = 1400, 220
    im = Image.new("RGB", (W, H), (16, 16, 20)); dr = ImageDraw.Draw(im)
    mxd = max(float(diff.max()), 1)
    for i in range(1, n):
        x = int(i / n * (W - 20)) + 10
        y = int(H - 25 - diff[i] / mxd * (H - 50))
        dr.line([(x, H - 25), (x, y)], fill=(90, 160, 255) if i not in cuts else (255, 90, 90))
    for s in range(0, int(dur) + 1, max(1, int(dur // 20))):
        x = int(s / dur * (W - 20)) + 10
        dr.text((x, H - 20), f"{s}s", fill=(200, 200, 200), font=FONT)
    dr.text((10, 5), f"{vid} · energia de movimento (50 ms) · vermelho = corte/transição · thr={thr:.1f}", fill=(255, 220, 90), font=FONT)
    im.save(f"{out}/energia.png")
    # 1) visão geral: 1 frame por segundo (0,5 s se < 15 s), páginas de 40
    stepf = 10 if dur < 15 else 20
    idx = list(range(0, n, stepf))
    for pg in range(0, len(idx), 40):
        chunk = idx[pg:pg + 40]
        sheet([(frames[i], f"{i*STEP:.2f}s") for i in chunk], 8, 175,
              f"{out}/visao-geral-p{pg//40+1}.jpg", f"{vid} · visão geral · {chunk[0]*STEP:.1f}–{chunk[-1]*STEP:.1f}s")
    # 2) gancho: 0–3 s a cada 100 ms
    hk = [i for i in range(0, min(n, 61), 2)]
    sheet([(frames[i], f"{i*STEP:.2f}s") for i in hk], 8, 175, f"{out}/gancho-0-3s.jpg", f"{vid} · gancho 0–3 s (100 ms)")
    # 3) storyboard: 1º frame de cada shot (+ meio se shot > 2 s)
    sb = []
    for a, b in shots:
        ia = min(int(a / STEP) + 1, n - 1); sb.append((frames[ia], f"{a:.2f}s"))
        if b - a > 2.0:
            im_ = min(int((a + b) / 2 / STEP), n - 1); sb.append((frames[im_], f"{(a+b)/2:.2f}s·meio"))
    for pg in range(0, len(sb), 40):
        sheet(sb[pg:pg+40], 8, 175, f"{out}/storyboard-p{pg//40+1}.jpg", f"{vid} · storyboard (início de cada shot)")
    # 4) transições: os 12 maiores eventos, 50 ms a 50 ms (−200 ms a +350 ms)
    top = sorted(cuts, key=lambda c: -diff[c])[:12]
    top = sorted(top)
    tr = []
    for c in top:
        for j in range(c - 4, c + 8):
            if 0 <= j < n: tr.append((frames[j], f"{j*STEP:.2f}s" + ("◆" if j == c else "")))
    for pg in range(0, len(tr), 48):
        sheet(tr[pg:pg+48], 12, 120, f"{out}/transicoes-p{pg//48+1}.jpg", f"{vid} · transições frame a frame (50 ms) · ◆ = pico")
    print(vid, f"frames={n} dur={dur:.1f}s cortes={len(cuts)} ({metrics['cortes_por_minuto']}/min) shot_med={metrics['shot_medio_s']}s mov={metrics['pct_tempo_em_movimento']}% parado_max={metrics['maior_trecho_parado_s']}s", flush=True)

if __name__ == "__main__":
    ids = sys.argv[1:] or [v["id"] for v in json.load(open(f"{S}/manifest.json"))]  # base: env ESTUDO_BASE
    for vid in ids:
        analyze(vid)
    print("ANALYZE_DONE")
