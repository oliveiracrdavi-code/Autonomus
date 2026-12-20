# ÓRBITA · Auditoria pesada (gate obrigatório antes de mostrar qualquer quadro ou vídeo ao dono).
#
# Três modos:
#   envelope   mede os quadros-chave das referências SÓ MOTION (V03, V04, V09, V10, V11) e grava o "envelope" de design
#              (faixas p5–p95 de cada métrica). Rode de novo quando entrar referência nova.
#   video      mede um vídeo nosso quadro a quadro, compara com o envelope, aplica as regras duras e gera:
#              auditoria.json, auditoria.md (laudo + checklist dedo a dedo), folha-lado-a-lado.jpg, linha-do-tempo.jpg
#   recriacao  compara uma recriação com o original quadro a quadro (método do kit do dono: PSNR, SSIM, pior célula,
#              ΔE, F1 de bordas, nitidez, erro temporal). Só para engenharia reversa; nunca usar pixels do original.
#
# uso (da raiz do repositório; só numpy + Pillow + ffmpeg):
#   python3 -I motion/ferramentas/auditoria/auditar.py envelope
#   python3 -I motion/ferramentas/auditoria/auditar.py video ARQ.mp4 --saida PASTA
#   python3 -I motion/ferramentas/auditoria/auditar.py recriacao ORIGINAL.mp4 RECRIACAO.mp4 --saida PASTA
import argparse, glob, json, math, os, subprocess, sys
import numpy as np
from PIL import Image, ImageDraw

AQUI = os.path.dirname(os.path.abspath(__file__))
MOTION = os.path.abspath(os.path.join(AQUI, '..', '..'))
REFS_PADRAO = ['V03', 'V04', 'V09', 'V10', 'V11']
MW = 270                                    # largura de medição (métricas são frações: independem da resolução)
METRICAS = ['luz', 'contraste', 'detalhe', 'bordas', 'ocupacao', 'vinheta', 'cor_viva', 'fundo_plano', 'nitidez']

# ── métricas de um quadro ────────────────────────────────────────────────────────────────────────────────────────
def _box(a, r):
    """média móvel (2r+1)² por soma acumulada (bordas replicadas)."""
    p = np.pad(a, r, mode='edge'); c = p.cumsum(0).cumsum(1); c = np.pad(c, ((1, 0), (1, 0)))
    k = 2 * r + 1
    return (c[k:, k:] - c[:-k, k:] - c[k:, :-k] + c[:-k, :-k]) / (k * k)

def metricas(rgb):
    """rgb: float32 HxWx3 em 0..1 (já na largura MW)."""
    R, G, B = rgb[..., 0], rgb[..., 1], rgb[..., 2]
    L = 0.2126 * R + 0.7152 * G + 0.0722 * B
    mx, mn = rgb.max(2), rgb.min(2)
    S = np.where(mx > 1e-4, (mx - mn) / np.maximum(mx, 1e-4), 0)
    h, w = L.shape
    lap = np.abs(4 * L[1:-1, 1:-1] - L[:-2, 1:-1] - L[2:, 1:-1] - L[1:-1, :-2] - L[1:-1, 2:])
    gx = L[:, 2:] - L[:, :-2]; gy = L[2:, :] - L[:-2, :]
    g = np.hypot(gx[1:-1, :], gy[:, 1:-1])
    # cor de fundo = moda das cores quantizadas; ocupação = pixels longe dela
    q = (rgb * 15).round().astype(np.int32); cod = q[..., 0] * 256 + q[..., 1] * 16 + q[..., 2]
    vals, cnt = np.unique(cod, return_counts=True); moda = vals[cnt.argmax()]
    mcor = np.array([moda // 256, (moda // 16) % 16, moda % 16]) / 15
    dist = np.abs(rgb - mcor).max(2)
    ocup = dist > 0.10
    # fundo chapado: fração no balde de luminância mais cheio (64 níveis): fundo liso = alto
    hist = np.bincount((L * 63).round().astype(np.int32).ravel(), minlength=64) / L.size
    cy0, cy1, cx0, cx1 = int(h * .3), int(h * .7), int(w * .3), int(w * .7)
    cs = max(2, int(min(h, w) * .1))
    cantos = np.concatenate([L[:cs, :cs].ravel(), L[:cs, -cs:].ravel(), L[-cs:, :cs].ravel(), L[-cs:, -cs:].ravel()])
    viva = (S > 0.45) & (mx > 0.35)
    # número de matizes vivos distintos (clusters de matiz com ≥ 0,4 % do quadro)
    Hh = np.zeros_like(L)
    d = np.maximum(mx - mn, 1e-6)
    Hh = np.where(mx == R, ((G - B) / d) % 6, np.where(mx == G, (B - R) / d + 2, (R - G) / d + 4)) * 60
    hb = np.bincount((Hh[viva] / 10).astype(np.int32) % 36, minlength=36) / L.size
    on = hb >= 0.001
    ncl = 0; i = 0
    if on.any():
        # gira até começar num bin vazio para não partir um cluster na volta 360→0
        z = int(np.argmin(on)); hb2 = np.roll(hb, -z); on2 = np.roll(on, -z)
        tot = 0
        for b in range(36):
            if on2[b]: tot += hb2[b]
            if (not on2[b] or b == 35) and tot > 0:
                if tot >= 0.004: ncl += 1
                tot = 0
    ys, xs = np.nonzero(ocup)
    return {
        'luz': float(L.mean() * 255), 'contraste': float(L.std() * 255),
        'detalhe': float(lap.mean() * 255), 'bordas': float((g > 0.08).mean()),
        'ocupacao': float(ocup.mean()), 'vinheta': float((L[cy0:cy1, cx0:cx1].mean() - cantos.mean()) * 255),
        'cor_viva': float(viva.mean()), 'cores_vivas_n': int(ncl), 'fundo_plano': float(hist.max()),
        'nitidez': float((lap * 255).var()), 'preto_puro': float((mx < 8 / 255).mean()),
        'massa_x': float(xs.mean() / w) if len(xs) else 0.5, 'massa_y': float(ys.mean() / h) if len(ys) else 0.5,
    }

def mundo_de(m):
    """claro = fundo claro (luz média > 140); escuro = resto (mundos tingidos, palco escuro)."""
    return 'claro' if m['luz'] > 140 else 'escuro'

def carregar_img(f):
    im = Image.open(f).convert('RGB'); k = MW / im.width
    return np.asarray(im.resize((MW, max(8, round(im.height * k))), Image.BILINEAR), dtype=np.float32) / 255

# ── vídeo: decodifica com ffmpeg direto na largura de medição ─────────────────────────────────────────────────────
def info_video(arq):
    r = subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-show_entries', 'stream=width,height,r_frame_rate,nb_frames',
                        '-of', 'json', arq], capture_output=True, text=True, check=True)
    s = json.loads(r.stdout)['streams'][0]; a, b = s['r_frame_rate'].split('/')
    return int(s['width']), int(s['height']), float(a) / float(b)

def quadros(arq, largura=MW):
    W, H, fps = info_video(arq); h = round(H * largura / W)
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-i', arq, '-vf', f'scale={largura}:{h}:flags=bilinear', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], stdout=subprocess.PIPE)
    n = largura * h * 3
    while True:
        b = p.stdout.read(n)
        if len(b) < n: break
        yield np.frombuffer(b, np.uint8).reshape(h, largura, 3).astype(np.float32) / 255
    p.wait()

# ── modo envelope ────────────────────────────────────────────────────────────────────────────────────────────────
def modo_envelope(a):
    refs = a.refs.split(',') if a.refs else REFS_PADRAO
    linhas = []
    for v in refs:
        for f in sorted(glob.glob(os.path.join(MOTION, 'assets', 'referencias-videos', v, f'{v}-kf-*.jpg'))):
            m = metricas(carregar_img(f)); m['arquivo'] = os.path.relpath(f, MOTION); m['ref'] = v; linhas.append(m)
    if not linhas: sys.exit('nenhum quadro-chave de referência encontrado')
    # o envelope é separado por MUNDO: as referências alternam mundo claro e escuro, e a mediana única não significa nada
    env = {'refs': refs, 'n_quadros': len(linhas), 'quadros': linhas, 'faixas': {}}
    for mundo in ['claro', 'escuro']:
        sel = [l for l in linhas if mundo_de(l) == mundo]
        env['faixas'][mundo] = {'n': len(sel)}
        for k in METRICAS + ['cores_vivas_n', 'preto_puro']:
            v = np.array([l[k] for l in sel])
            env['faixas'][mundo][k] = {p: float(np.percentile(v, q)) for p, q in [('p5', 5), ('p10', 10), ('p50', 50), ('p90', 90), ('p95', 95)]}
    out = a.saida or os.path.join(AQUI, 'envelope.json')
    with open(out, 'w') as fh: json.dump(env, fh, ensure_ascii=False, indent=1)
    print(f'envelope: {len(linhas)} quadros de {refs} → {os.path.relpath(out)}')
    for mundo in ['claro', 'escuro']:
        print(f' mundo {mundo} ({env["faixas"][mundo]["n"]} quadros)')
        for k in METRICAS: f = env['faixas'][mundo][k]; print(f'  {k:14s} p10 {f["p10"]:9.4f}  p50 {f["p50"]:9.4f}  p90 {f["p90"]:9.4f}')

# ── modo vídeo (o gate) ──────────────────────────────────────────────────────────────────────────────────────────
def modo_video(a):
    env = json.load(open(a.envelope or os.path.join(AQUI, 'envelope.json')))
    W, H, fps = info_video(a.arquivo)
    os.makedirs(a.saida, exist_ok=True)
    M, dif, miniaturas, ant = [], [], [], None
    for i, fr in enumerate(quadros(a.arquivo)):
        m = metricas(fr); M.append(m)
        dif.append(0.0 if ant is None else float(np.abs(fr - ant).mean() * 255)); ant = fr
        if i % max(1, round(fps / 2)) == 0: miniaturas.append((i, (fr * 255).astype(np.uint8)))
    n = len(M); dur = n / fps; dif = np.array(dif)
    # parado: maior sequência de quadros praticamente idênticos
    par, run = 0, 0
    for d in dif[1:]:
        run = run + 1 if d < 0.35 else 0; par = max(par, run)
    # cortes: picos de diferença bem acima da vizinhança
    med = np.array([np.median(dif[max(1, i - 15):i + 16]) for i in range(n)])
    cortes = [i for i in range(1, n) if dif[i] > max(14.0, 4 * med[i])]
    # eventos visuais: máximos locais de movimento acima de um piso (troca de palavra, objeto entrando, soco…)
    ev = [i for i in range(2, n - 2) if dif[i] > 2.0 and dif[i] >= dif[i - 2:i + 3].max()]
    FX = env['faixas']
    res = {'arquivo': a.arquivo, 'resolucao': [W, H], 'fps': fps, 'quadros': n, 'duracao_s': round(dur, 2),
           'parado_max_s': round(par / fps, 3), 'cortes': len(cortes), 'eventos_por_s': round(len(ev) / dur, 2),
           'tela_clara_frac': round(float(np.mean([m['luz'] > 150 for m in M])), 3),
           'primeiro_quadro_ocupacao': round(M[0]['ocupacao'], 4),
           'metricas_mediana': {}, 'fora_do_envelope': {}}
    for mundo in ['claro', 'escuro']:
        sel = [m for m in M if mundo_de(m) == mundo]
        res['metricas_mediana'][mundo] = {'n': len(sel)}; res['fora_do_envelope'][mundo] = {}
        if not sel: continue
        for k in METRICAS:
            v = np.array([m[k] for m in sel]); f = FX[mundo][k]
            res['metricas_mediana'][mundo][k] = float(np.median(v))
            res['fora_do_envelope'][mundo][k] = {'mediana_fora_p10_p90': bool(not (f['p10'] <= np.median(v) <= f['p90'])),
                                                 'frac_quadros_fora_p5_p95': round(float(((v < f['p5']) | (v > f['p95'])).mean()), 3)}
    # regras duras (REPROVA) e de envelope
    R = []
    def regra(id_, ok, txt, valor): R.append({'id': id_, 'ok': bool(ok), 'regra': txt, 'valor': valor})
    regra('G1', (W, H) == (1080, 1920) and abs(fps - 30) < 0.01, 'entrega 1080×1920 a 30 fps', f'{W}×{H} @ {fps:.2f}')
    regra('G2', max(m['preto_puro'] for m in M) <= 0.005, 'nunca preto absoluto (≤ 0,5 % do quadro com RGB < 8)', f'pior quadro {max(m["preto_puro"] for m in M):.4f}')
    regra('G3', par / fps <= 0.25, 'nada parado: nenhum trecho estático > 0,25 s (medido no V06: 0,25 s)', f'{par / fps:.2f} s')
    regra('G4', M[0]['ocupacao'] >= 0.02, 'o quadro 1 já tem conteúdo (palavra ou objeto)', f'ocupação {M[0]["ocupacao"]:.3f}')
    viv = float(np.mean([m['cores_vivas_n'] <= 2 for m in M]))
    regra('G5', viv >= 0.95, 'no máximo 2 cores vivas por quadro (em ≥ 95 % dos quadros)', f'{viv:.1%} dos quadros')
    regra('G6', res['tela_clara_frac'] >= 0.40, 'tela clara em ≥ 40 % do tempo (mundo claro é a casa)', f'{res["tela_clara_frac"]:.0%}')
    regra('G7', res['eventos_por_s'] >= 1.5, 'ritmo: ≥ 1,5 evento visual/s (showcases medidos: 3,2–4,1)', f'{res["eventos_por_s"]}/s')
    fora = [f'{mu}:{k}' for mu, d in res['fora_do_envelope'].items() for k, v in d.items() if v['mediana_fora_p10_p90']]
    regra('G8', len(fora) <= 2, 'envelope de design por mundo: no máx. 2 métricas com mediana fora de p10–p90 das referências', ', '.join(fora) or 'nenhuma')
    fp = res['metricas_mediana']['claro'].get('fundo_plano')
    regra('G9', fp is None or fp <= FX['claro']['fundo_plano']['p90'] * 1.05, 'mundo claro não chapado (grade/vinheta/luz como nas referências)', 'sem mundo claro' if fp is None else f'{fp:.3f} (ref p90 {FX["claro"]["fundo_plano"]["p90"]:.3f})')
    res['regras'] = R; res['aprovado_automatico'] = all(r['ok'] for r in R)
    json.dump(res | {'por_quadro': M, 'diferenca': dif.round(3).tolist()}, open(os.path.join(a.saida, 'auditoria.json'), 'w'), ensure_ascii=False)
    folhas(a, env, M, miniaturas, fps)
    laudo(a, res, env)
    print(json.dumps({k: res[k] for k in ['resolucao', 'fps', 'duracao_s', 'parado_max_s', 'cortes', 'eventos_por_s', 'tela_clara_frac', 'aprovado_automatico']}, ensure_ascii=False))
    for r in R: print(('  OK   ' if r['ok'] else '  FALHA') + f" {r['id']} {r['regra']}: {r['valor']}")

def folhas(a, env, M, mins, fps):
    # 1) lado a lado: cada quadro nosso (a cada 1 s) ao lado do quadro de referência mais parecido no espaço das métricas
    refs = env['quadros']; ks = ['luz', 'contraste', 'detalhe', 'ocupacao', 'vinheta', 'cor_viva', 'bordas']
    mu = {k: np.mean([r[k] for r in refs]) for k in ks}; sd = {k: np.std([r[k] for r in refs]) + 1e-6 for k in ks}
    vec = lambda m: np.array([(m[k] - mu[k]) / sd[k] for k in ks])
    RV = np.array([vec(r) for r in refs])
    pares = [(i, im) for i, im in mins if i % max(1, round(fps)) == 0]
    cw, ch = 220, 391
    S = Image.new('RGB', (len(pares) * (2 * cw + 18) + 10, ch + 70), (22, 22, 24)); d = ImageDraw.Draw(S)
    for j, (i, im) in enumerate(pares):
        x = 10 + j * (2 * cw + 18)
        S.paste(Image.fromarray(im).resize((cw, ch)), (x, 34))
        k = int(np.argmin(((RV - vec(M[i])) ** 2).sum(1))); r = refs[k]
        ri = Image.open(os.path.join(MOTION, r['arquivo'])).convert('RGB'); ri.thumbnail((cw, ch))
        S.paste(ri, (x + cw + 4, 34))
        d.text((x, 6), f'nosso {i / fps:.1f}s', fill=(240, 240, 240)); d.text((x + cw + 4, 6), f'ref {os.path.basename(r["arquivo"])[:-4]}', fill=(160, 200, 255))
        d.text((x, ch + 40), f'luz {M[i]["luz"]:.0f} cont {M[i]["contraste"]:.0f} ocup {M[i]["ocupacao"]:.2f} viva {M[i]["cor_viva"]:.3f}', fill=(200, 200, 200))
    S.save(os.path.join(a.saida, 'folha-lado-a-lado.jpg'), quality=86)
    # 2) linha do tempo: miniaturas a cada 0,5 s
    cw2 = 150; ch2 = round(cw2 * mins[0][1].shape[0] / mins[0][1].shape[1]); cols = 13
    rows = (len(mins) + cols - 1) // cols
    T = Image.new('RGB', (cols * (cw2 + 4) + 4, rows * (ch2 + 18) + 4), (22, 22, 24)); d = ImageDraw.Draw(T)
    for j, (i, im) in enumerate(mins):
        x, y = 4 + (j % cols) * (cw2 + 4), 4 + (j // cols) * (ch2 + 18)
        T.paste(Image.fromarray(im).resize((cw2, ch2)), (x, y + 14)); d.text((x + 2, y + 1), f'{i / fps:.1f}s', fill=(220, 220, 220))
    T.save(os.path.join(a.saida, 'linha-do-tempo.jpg'), quality=84)

CHECKLIST = [
    ('Tipografia', 'Palavra-sentido 2,5–4× maior que o contexto; no máx. 3 papéis tipográficos; peso faz a hierarquia (Regular/Medium × ExtraBold).'),
    ('Tipografia', 'Uma palavra colorida por frase, no máximo; o resto em tinta (navy) ou branco.'),
    ('Tipografia', 'Texto com volume de After Effects (bisel sutil, sombra de contato + sombra longa suave), nunca chapado.'),
    ('Objeto', 'Objeto-herói 3D FÍSICO (render com luz, reflexo e sombra), grande, assimétrico, pode vazar da borda. Nada de ícone chapado.'),
    ('Objeto', 'Logo SÓ do arquivo oficial (assets/marca/logos/*.png com alfa). Nunca redesenhar a Orbe.'),
    ('Luz e fundo', 'Mundo claro com grade de pontos + vinheta + ponto de luz; mundo escuro tingido (nunca preto) com luzes gaussianas.'),
    ('Movimento', 'Toda transição rápida tem motion blur de verdade (sem cópias em degrau); 100–450 ms por transição.'),
    ('Movimento', 'Câmera viva: empurrão lento + socos nas batidas; nada parado > 0,25 s.'),
    ('Movimento', 'Easing de mola/expo (nunca linear em entrada de texto); letra a letra ~2 letras/quadro onde houver.'),
    ('Ritmo', 'Uma ideia por quadro; 1 frase = 1 cena de 1,5–3 s; gancho no 1º segundo; resultado/virada antes da explicação.'),
    ('Cor', 'Cor com significado (vermelho = dor/perda, azul = produto/IA, verde = venda). Tela clara ≥ 50 % do tempo.'),
    ('Segurança', 'Nada essencial nas zonas da interface do Instagram (topo ~220 px, base ~380 px, coluna direita ~130 px).'),
    ('Verdade', 'Nenhum número, cliente, prova ou promessa sem dado real ([PREENCHER] até ter). Copy de teste marcada como ilustrativa.'),
    ('Anti-IA', 'Nada de: gradiente roxo genérico, brilho em tudo, texto centralizado em todo quadro, ícones flat de banco de imagem, easing linear, transição de "slide" de PowerPoint.'),
    ('Referência', 'Folha lado a lado conferida: cada quadro nosso aguenta ficar ao lado do quadro de referência mais parecido.'),
]

def laudo(a, res, env):
    FX = env['faixas']
    L = ['# 🔬 Laudo da auditoria pesada', '',
         f'> Arquivo: `{os.path.relpath(a.arquivo)}` · {res["resolucao"][0]}×{res["resolucao"][1]} @ {res["fps"]:.0f} fps · {res["duracao_s"]} s · {res["quadros"]} quadros',
         f'> Envelope: {env["n_quadros"]} quadros-chave de {", ".join(env["refs"])} (só referências de motion puro)', '',
         f'**Resultado automático: {"✅ APROVADO" if res["aprovado_automatico"] else "❌ REPROVADO"}** · o gate só abre com o automático aprovado E o checklist dedo a dedo 100 % marcado.', '',
         '## 1. Regras duras e de envelope', '', '| ID | Regra | Valor | Status |', '|---|---|---|---|']
    L += [f'| {r["id"]} | {r["regra"]} | {r["valor"]} | {"✅" if r["ok"] else "❌"} |' for r in res['regras']]
    L += ['', '## 2. Métricas × envelope das referências (por mundo)', '']
    for mundo in ['claro', 'escuro']:
        nm = res['metricas_mediana'][mundo]['n']
        L += [f'### Mundo {mundo}: {nm} quadros nossos × {FX[mundo]["n"]} quadros de referência', '']
        if not nm: L += ['(sem quadros neste mundo)', '']; continue
        L += ['| Métrica | Nossa mediana | Ref p10 | Ref p50 | Ref p90 | Quadros fora de p5–p95 |', '|---|---|---|---|---|---|']
        for k in METRICAS:
            f = FX[mundo][k]; fo = res['fora_do_envelope'][mundo][k]
            L.append(f'| {k} | {res["metricas_mediana"][mundo][k]:.4g}{" ⚠️" if fo["mediana_fora_p10_p90"] else ""} | {f["p10"]:.4g} | {f["p50"]:.4g} | {f["p90"]:.4g} | {fo["frac_quadros_fora_p5_p95"]:.0%} |')
        L.append('')
    L += ['', f'Ritmo: {res["eventos_por_s"]} eventos/s · {res["cortes"]} cortes secos · maior trecho parado {res["parado_max_s"]} s · tela clara {res["tela_clara_frac"]:.0%} do tempo.', '',
          '## 3. Folhas para olhar (obrigatório)', '', '- `folha-lado-a-lado.jpg`: cada segundo nosso ao lado do quadro de referência mais parecido.', '- `linha-do-tempo.jpg`: o vídeo a cada 0,5 s.', '',
          '## 4. Checklist dedo a dedo (marque olhando as folhas e o vídeo em tamanho real)', '']
    L += [f'- [ ] **{g}:** {t}' for g, t in CHECKLIST]
    L += ['', '### ✅ Critério de pronto', 'Automático aprovado + 15/15 itens marcados + parecer escrito abaixo de quem auditou (o que foi corrigido e por quê).', '', '## 5. Parecer', '', '[PREENCHER: quem auditou, data, o que foi corrigido]', '']
    open(os.path.join(a.saida, 'auditoria.md'), 'w').write('\n'.join(L))

# ── modo recriação (método do kit do dono) ───────────────────────────────────────────────────────────────────────
def ssim_canal(x, y, r=3):
    C1, C2 = (0.01) ** 2, (0.03) ** 2
    mx, my = _box(x, r), _box(y, r)
    sxx = _box(x * x, r) - mx * mx; syy = _box(y * y, r) - my * my; sxy = _box(x * y, r) - mx * my
    return ((2 * mx * my + C1) * (2 * sxy + C2)) / ((mx * mx + my * my + C1) * (sxx + syy + C2))

def lab(rgb):
    c = np.where(rgb <= 0.04045, rgb / 12.92, ((rgb + 0.055) / 1.055) ** 2.4)
    X = c @ np.array([0.4124, 0.3576, 0.1805]); Y = c @ np.array([0.2126, 0.7152, 0.0722]); Z = c @ np.array([0.0193, 0.1192, 0.9505])
    f = lambda t: np.where(t > 0.008856, np.cbrt(t), 7.787 * t + 16 / 116)
    fx, fy, fz = f(X / 0.95047), f(Y), f(Z / 1.08883)
    return np.stack([116 * fy - 16, 500 * (fx - fy), 200 * (fy - fz)], -1)

def modo_recriacao(a):
    os.makedirs(a.saida, exist_ok=True)
    larg = 360; linhas = []; ant_o = ant_r = None
    for i, (o, r) in enumerate(zip(quadros(a.original, larg), quadros(a.recriacao, larg))):
        if o.shape != r.shape: sys.exit('resoluções/proporções diferentes')
        mse = float(((o - r) ** 2).mean()); psnr = 99.0 if mse < 1e-10 else 10 * math.log10(1 / mse)
        ss = np.mean([ssim_canal(o[..., c], r[..., c]) for c in range(3)], 0)
        h, w = ss.shape; cel = [ss[y * h // 6:(y + 1) * h // 6, x * w // 4:(x + 1) * w // 4].mean() for y in range(6) for x in range(4)]
        de = float(np.sqrt(((lab(o) - lab(r)) ** 2).sum(-1)).mean())          # ΔE76 médio (aprox. do ΔE2000 do kit)
        Lo, Lr = o.mean(2), r.mean(2)
        eo = np.hypot(*np.gradient(Lo)) > 0.06; er = np.hypot(*np.gradient(Lr)) > 0.06
        tp = (eo & er).sum(); f1 = float(2 * tp / max(1, eo.sum() + er.sum()))
        nit = float(np.var(np.gradient(Lr)[0]) / max(1e-9, np.var(np.gradient(Lo)[0])))
        temp = 0.0 if ant_o is None else float(np.abs((r - ant_r) - (o - ant_o)).mean() * 255)
        ant_o, ant_r = o, r
        linhas.append({'q': i, 'psnr': round(psnr, 2), 'ssim': round(float(ss.mean()), 4), 'pior_celula': round(float(min(cel)), 4), 'dE': round(de, 2), 'f1_bordas': round(f1, 3), 'nitidez': round(nit, 3), 'temporal': round(temp, 2)})
    agg = {k: round(float(np.mean([l[k] for l in linhas])), 4) for k in linhas[0] if k != 'q'}
    lim = {'psnr': ('≥', 30), 'ssim': ('≥', 0.95), 'pior_celula': ('≥', 0.85), 'dE': ('≤', 3), 'f1_bordas': ('≥', 0.8), 'temporal': ('≤', 4)}
    ok = {k: (agg[k] >= v if s == '≥' else agg[k] <= v) for k, (s, v) in lim.items()}
    ok['nitidez'] = 0.75 <= agg['nitidez'] <= 1.33
    json.dump({'media': agg, 'aprovado': ok, 'por_quadro': linhas}, open(os.path.join(a.saida, 'recriacao.json'), 'w'), ensure_ascii=False, indent=1)
    print(json.dumps({'media': agg, 'aprovado': ok}, ensure_ascii=False))

if __name__ == '__main__':
    ap = argparse.ArgumentParser(); sp = ap.add_subparsers(dest='modo', required=True)
    e = sp.add_parser('envelope'); e.add_argument('--refs'); e.add_argument('--saida')
    v = sp.add_parser('video'); v.add_argument('arquivo'); v.add_argument('--saida', required=True); v.add_argument('--envelope')
    r = sp.add_parser('recriacao'); r.add_argument('original'); r.add_argument('recriacao'); r.add_argument('--saida', required=True)
    a = ap.parse_args()
    {'envelope': modo_envelope, 'video': modo_video, 'recriacao': modo_recriacao}[a.modo](a)
