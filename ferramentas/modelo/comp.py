import json, subprocess, sys, re, math
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

D = '/tmp/mvc/ed/'
OUT = sys.argv[1] if len(sys.argv) > 1 else D + 'work/final.mp4'
ONLY = [float(x) for x in sys.argv[2].split(',')] if len(sys.argv) > 2 else None  # tempos p/ preview

W, H, FPS = 1080, 1920, 30
PH = 766  # altura do painel superior
INTER = '/usr/share/fonts/opentype/inter/Inter-%s.otf'
SERIF = '/usr/share/fonts/truetype/liberation/LiberationSerif-Regular.ttf'
def F(w, s): return ImageFont.truetype(INTER % w, s)

GOLD = (236, 180, 49); RED = (225, 74, 47); WHITE = (242, 242, 242); GREY = (130, 136, 142)
BG = (15, 19, 23); CARD = (22, 26, 31)

# ---------------- dados ----------------
E = json.load(open(D + 'work/edl.json'))
words = json.load(open(D + 'work/words_base.json'))
FIX = {'empresarem': 'empresário', 'futuramento': 'faturamento'}
for w in words:
    t = re.sub(r'[^\wÀ-ÿ%]', '', w['w'].lower())
    w['t'] = FIX.get(t, t)
DUR = 50.6
cuts = [s['t'] for s in E['edl']] + [DUR]

# ---------------- linha do tempo ----------------
# (inicio, fim, modo, conteudo)
TL = [
    (0.00, 3.50, 'split', 'A1'),
    (3.50, 7.90, 'full', ('não é falta de ', 'faturamento', '')),
    (7.90, 11.95, 'full', ('uma situação muito ', 'comum', '')),
    (11.95, 16.30, 'split', 'B'),
    (16.30, 24.28, 'split', 'C'),
    (24.28, 28.30, 'full', ('vender mais é a ', 'solução', '?')),
    (28.30, 33.52, 'split', 'A2'),
    (33.52, 37.18, 'full', ('antes de buscar ', 'novos créditos', '')),
    (37.18, 44.26, 'split', 'Dd'),
    (44.26, DUR + 1, 'full', ('avalie sua ', 'situação bancária', '')),
]
def seg_at(t):
    for s in TL:
        if s[0] <= t < s[1]: return s
    return TL[-1]

# ---------------- utilidades ----------------
def ease(x):
    x = max(0.0, min(1.0, x)); return 1 - (1 - x) ** 3
def appear(t, t0, d=0.28): return ease((t - t0) / d)

def rr(size, radius, fill=None, outline=None, width=0, ss=3):
    w, h = size
    im = Image.new('RGBA', (w * ss, h * ss), (0, 0, 0, 0))
    dr = ImageDraw.Draw(im)
    dr.rounded_rectangle([0, 0, w * ss - 1, h * ss - 1], radius * ss, fill=fill, outline=outline, width=width * ss)
    return im.resize((w, h), Image.LANCZOS)

def text_img(parts, font, shadow=None):
    """parts = [(texto, cor)] numa linha"""
    dummy = ImageDraw.Draw(Image.new('RGBA', (1, 1)))
    widths = [dummy.textlength(p, font=font) for p, _ in parts]
    asc, desc = font.getmetrics()
    tw = int(sum(widths)) + 4; th = asc + desc + 4
    pad = 30 if shadow else 0
    im = Image.new('RGBA', (tw + 2 * pad, th + 2 * pad), (0, 0, 0, 0))
    if shadow:
        sh = Image.new('RGBA', im.size, (0, 0, 0, 0)); ds = ImageDraw.Draw(sh); x = pad
        for (p, _), wd in zip(parts, widths):
            ds.text((x, pad + shadow[1]), p, font=font, fill=(0, 0, 0, shadow[0])); x += wd
        sh = sh.filter(ImageFilter.GaussianBlur(shadow[2]))
        im = Image.alpha_composite(im, sh)
    dr = ImageDraw.Draw(im); x = pad
    for (p, c), wd in zip(parts, widths):
        dr.text((x, pad), p, font=font, fill=c); x += wd
    return im

def paste(base, im, cx, cy, alpha=1.0, dy=0, anchor='c'):
    if alpha <= 0.001: return
    if alpha < 1:
        a = np.array(im); a[..., 3] = (a[..., 3] * alpha).astype(np.uint8); im = Image.fromarray(a)
    x = int(cx - im.width / 2) if anchor == 'c' else int(cx)
    y = int(cy - im.height / 2 + dy)
    base.alpha_composite(im, (x, y)) if 0 <= x and 0 <= y and x + im.width <= base.width and y + im.height <= base.height \
        else base.paste(im, (x, y), im)

def icon(kind, d=50):
    ss = 4; im = Image.new('RGBA', (d * ss, d * ss), (0, 0, 0, 0)); dr = ImageDraw.Draw(im)
    if kind == 'check':
        dr.ellipse([0, 0, d * ss - 1, d * ss - 1], fill=GOLD)
        dr.line([(d * ss * .27, d * ss * .52), (d * ss * .44, d * ss * .68), (d * ss * .74, d * ss * .35)], fill=(20, 20, 20), width=int(d * ss * .11), joint='curve')
    elif kind == 'x':
        dr.ellipse([0, 0, d * ss - 1, d * ss - 1], fill=(70, 74, 80))
        m = d * ss * .32
        dr.line([(m, m), (d * ss - m, d * ss - m)], fill=(200, 200, 200), width=int(d * ss * .1))
        dr.line([(d * ss - m, m), (m, d * ss - m)], fill=(200, 200, 200), width=int(d * ss * .1))
    elif kind == 'alert':
        dr.ellipse([0, 0, d * ss - 1, d * ss - 1], fill=RED)
        dr.rounded_rectangle([d * ss * .44, d * ss * .2, d * ss * .56, d * ss * .6], d * ss * .06, fill=WHITE)
        dr.ellipse([d * ss * .43, d * ss * .68, d * ss * .57, d * ss * .82], fill=WHITE)
    return im.resize((d, d), Image.LANCZOS)

# ---------------- fundo do painel ----------------
yy, xx = np.mgrid[0:PH, 0:W]
r = np.sqrt(((xx - 540) / 620.0) ** 2 + ((yy - 40) / 420.0) ** 2)
g = np.clip(1 - r, 0, 1) ** 1.6
bg = np.zeros((PH, W, 3)); base_c = np.array(BG, float); glow = np.array((42, 36, 22), float)
bg = base_c * (1 - g[..., None]) + glow * g[..., None]
PANEL_BG = Image.fromarray(bg.astype(np.uint8)).convert('RGBA')

fT = F('Bold', 48); fRow = F('SemiBold', 44); fRowR = F('SemiBold', 38); fChip = F('Bold', 40)
fBar = F('Bold', 40); fBig = F('ExtraBold', 76); fSmall = F('Medium', 34)

def title(parts):
    return text_img(parts, fT)

def row_card(left, right, color, ic, w=900, h=118):
    border = (*color, 210) if color != GREY else (90, 96, 102, 255)
    fill = (40, 18, 16, 255) if color == RED else (*CARD, 255)
    im = rr((w, h), 22, fill=fill, outline=border, width=3)
    dr = ImageDraw.Draw(im)
    lc = WHITE if color != GREY else (150, 155, 160)
    asc, desc = fRow.getmetrics()
    dr.text((40, h / 2 - (asc + desc) / 2 + 2), left, font=fRow, fill=lc)
    rx = w - 40 - 50
    if right:
        tw = dr.textlength(right, font=fRowR); a2, d2 = fRowR.getmetrics()
        dr.text((rx - 20 - tw, h / 2 - (a2 + d2) / 2 + 2), right, font=fRowR, fill=color if color != GREY else (150, 155, 160))
    im.alpha_composite(icon(ic), (int(rx), int(h / 2 - 25)))
    if color == GREY:  # risco sobre o texto
        tw = dr.textlength(left, font=fRow)
        dr.line([(36, h / 2 + 2), (44 + tw, h / 2 + 2)], fill=(170, 170, 170), width=4)
    return im

def chip(txt, color=GOLD, ic=None, w=440, h=100):
    im = rr((w, h), 20, fill=(*CARD, 255), outline=(*color, 230), width=3)
    dr = ImageDraw.Draw(im); tw = dr.textlength(txt, font=fChip); a, d = fChip.getmetrics()
    off = 30 if ic else 0
    dr.text(((w - tw) / 2 - off, h / 2 - (a + d) / 2 + 2), txt, font=fChip, fill=color)
    if ic:
        im.alpha_composite(icon(ic, 42), (int((w + tw) / 2 - off + 18), int(h / 2 - 21)))
    return im

# sprites prontos
S = {}
S['tA'] = title([('onde está o ', WHITE), ('problema', GOLD), ('?', WHITE)])
S['rowVenda'] = row_card('venda', 'não está aqui', GREY, 'x')
S['rowEstr'] = row_card('estrutura do endividamento', '', RED, 'alert')
S['tB'] = title([('a empresa ', WHITE), ('funciona', GOLD)])
S['chipsB'] = [chip(t, GOLD, 'check') for t in ('vende', 'faturamento', 'clientes', 'funcionários')]
S['tC'] = title([('o ', WHITE), ('caixa', GOLD), (' no final do mês', WHITE)])
S['chipsC'] = [chip(t, RED) for t in ('empréstimos', 'financiamentos', 'capital de giro', 'renegociações')]
S['tD'] = title([('antes de tudo, ', WHITE), ('avaliar', GOLD)])
S['rowsD'] = [row_card(t, '', GOLD, 'check') for t in ('1   contratos bancários', '2   comprometimento do caixa', '3   reorganizar as dívidas')]
S['noteA'] = text_img([('não é falta de venda', (150, 150, 150))], fSmall)

def wt(word, after=0.0, nth=1):
    """tempo de inicio da n-ésima ocorrência de uma palavra após 'after'"""
    c = 0
    for w in words:
        if w['s'] >= after and w['t'] == word:
            c += 1
            if c == nth: return w['s']
    raise KeyError(word)

T = {}
T['A1'] = dict(t0=0.0, venda=wt('venda', 0), estr=wt('estrutura', 0))
T['A2'] = dict(t0=28.30, venda=wt('venda', 29), estr=wt('estrutura', 29))
T['B'] = [wt('vende', 11), wt('faturamento', 12), wt('clientes', 12), wt('funcionários', 12)]
T['C'] = dict(cx=wt('caixa', 16), fill0=wt('completamente', 16), fill1=wt('com', 19.5),
              chips=[wt('empréstimos', 16), wt('financiamentos', 16), wt('capitais', 16), wt('renegociações', 16)])
T['D'] = [wt('contratos', 37), wt('comprometimento', 37), wt('reorganizar', 37)]

def bar(width_frac_red, label_red):
    w, h = 880, 92; ss = 2
    im = Image.new('RGBA', (w * ss, h * ss), (0, 0, 0, 0)); dr = ImageDraw.Draw(im)
    dr.rounded_rectangle([0, 0, w * ss - 1, h * ss - 1], h * ss // 2, fill=GOLD)
    if width_frac_red > 0.001:
        rw = max(h * ss, int(w * ss * width_frac_red))
        dr.rounded_rectangle([0, 0, rw - 1, h * ss - 1], h * ss // 2, fill=RED)
    im = im.resize((w, h), Image.LANCZOS); dr = ImageDraw.Draw(im)
    a, d = fBar.getmetrics()
    dr.text((34, h / 2 - (a + d) / 2 + 2), 'caixa' if width_frac_red < 0.25 else 'comprometido', font=fBar,
            fill=(25, 22, 18) if width_frac_red < 0.25 else WHITE)
    if label_red:
        tw = dr.textlength(label_red, font=fBar)
        dr.text((w - 34 - tw, h / 2 - (a + d) / 2 + 2), label_red, font=fBar, fill=(25, 22, 18) if width_frac_red < 0.9 else WHITE)
    return im

def panel(t, key):
    P = PANEL_BG.copy()
    TY = 105
    if key in ('A1', 'A2'):
        k = T[key]
        paste(P, S['tA'], 540, TY, appear(t, k['t0'] + 0.05))
        paste(P, S['rowVenda'], 540, 300, appear(t, k['venda'] - 0.1), dy=24 * (1 - appear(t, k['venda'] - 0.1)))
        paste(P, S['rowEstr'], 540, 450, appear(t, k['estr'] - 0.05), dy=24 * (1 - appear(t, k['estr'] - 0.05)))
    elif key == 'B':
        paste(P, S['tB'], 540, TY, appear(t, 11.95))
        pos = [(300, 320), (780, 320), (300, 460), (780, 460)]
        for im, (x, y), t0 in zip(S['chipsB'], pos, T['B']):
            a = appear(t, t0 - 0.08); paste(P, im, x, y, a, dy=20 * (1 - a))
    elif key == 'C':
        k = T['C']
        paste(P, S['tC'], 540, TY, appear(t, 16.30))
        ab = appear(t, k['cx'] - 0.1)
        f = ease((t - k['fill0']) / max(0.4, k['fill1'] - k['fill0']))
        pct = int(round(100 * f))
        paste(P, bar(f, f'{pct}%' if f > 0 else ''), 540, 255, ab, dy=20 * (1 - ab))
        pos = [(300, 425), (780, 425), (300, 560), (780, 560)]
        for im, (x, y), t0 in zip(S['chipsC'], pos, k['chips']):
            a = appear(t, t0 - 0.08); paste(P, im, x, y, a, dy=20 * (1 - a))
    elif key == 'Dd':
        paste(P, S['tD'], 540, TY, appear(t, 37.18))
        for im, y, t0 in zip(S['rowsD'], (280, 430, 580), T['D']):
            a = appear(t, t0 - 0.1); paste(P, im, 540, y, a, dy=24 * (1 - a))
    return P

# ---------------- headline / legendas / capítulos ----------------
def headline():
    f = ImageFont.truetype(SERIF, 44)
    lines = ['Vende bem, mas o caixa nunca fecha', '(o problema está nas dívidas com o banco)']
    dr = ImageDraw.Draw(Image.new('RGB', (1, 1)))
    tw = max(dr.textlength(l, font=f) for l in lines)
    bw, bh = int(tw + 34), 128
    im = Image.new('RGBA', (bw, bh), (255, 255, 255, 255)); d = ImageDraw.Draw(im)
    for i, l in enumerate(lines):
        lw = d.textlength(l, font=f); d.text(((bw - lw) / 2, 10 + i * 54), l, font=f, fill=(0, 0, 0))
    return im
HEAD = headline()

fCap = F('Bold', 54)
def chunks():
    out = []; cur = []
    for i, w in enumerate(words):
        cur.append(w)
        txt = ' '.join(x['t'] for x in cur)
        end_punct = re.search(r'[.,?!]$', w['w'])
        nxt = words[i + 1] if i + 1 < len(words) else None
        long_next = nxt and len(txt + ' ' + nxt['t']) > 20
        if len(cur) >= 3 or end_punct or long_next or not nxt:
            out.append([cur[0]['s'], cur[-1]['e'], txt]); cur = []
    for i in range(len(out) - 1):
        out[i][1] = out[i + 1][0] if out[i + 1][0] - out[i][1] < 0.6 else out[i][1] + 0.15
    out[-1][1] = DUR
    return out
CAPS = chunks()
CAP_IMG = {}
def cap_img(txt):
    if txt not in CAP_IMG:
        CAP_IMG[txt] = text_img([(txt, (255, 255, 255))], fCap, shadow=(200, 3, 7))
    return CAP_IMG[txt]

fCh = F('Bold', 50)
CH_IMG = {}
def chapter_img(p):
    if p not in CH_IMG:
        CH_IMG[p] = text_img([(p[0], (255, 255, 255)), (p[1], GOLD), (p[2], (255, 255, 255))], fCh, shadow=(235, 3, 9))
    return CH_IMG[p]

grad = np.zeros((560, W, 4), np.uint8); grad[..., 3] = (np.linspace(150, 0, 560) ** 1.0).astype(np.uint8)[:, None]
TOPGRAD = Image.fromarray(grad, 'RGBA')

# ---------------- câmera (punch-in alternado nos cortes) ----------------
def seg_index(t):
    for i in range(len(cuts) - 1):
        if cuts[i] <= t < cuts[i + 1]: return i
    return len(cuts) - 2
FACE = (540, 760)
def cam(frame, z, out_h=H, y_top=0):
    """recorte com zoom z centrado no rosto; devolve imagem W x out_h"""
    cw, ch = W / z, out_h / z
    cy0 = FACE[1] - (FACE[1] - y_top) / z  # mantém o rosto na mesma posição relativa
    x0 = FACE[0] - cw / 2
    box = (x0, cy0, x0 + cw, cy0 + ch)
    return frame.resize((W, out_h), Image.BILINEAR, box=box)

# ---------------- render ----------------
def render(t, frame):
    s = seg_at(t); mode, key = s[2], s[3]
    si = seg_index(t); z = 1.0 if si % 2 == 0 else 1.09
    canvas = Image.new('RGBA', (W, H), (0, 0, 0, 255))
    if mode == 'full':
        canvas.paste(cam(frame, z).convert('RGBA'), (0, 0))
        canvas.alpha_composite(TOPGRAD, (0, 0))
        a = appear(t, s[0], 0.22)
        paste(canvas, chapter_img(key), 540, 215, a, dy=10 * (1 - a))
        cap_y, head_y = 1318, 1440
    else:
        y_top = 330
        canvas.paste(cam(frame, z, out_h=H - PH, y_top=y_top).convert('RGBA'), (0, PH))
        canvas.paste(panel(t, key), (0, 0))
        cap_y, head_y = 1790, 766
    for c in CAPS:
        if c[0] <= t < c[1]:
            paste(canvas, cap_img(c[2]), 540, cap_y); break
    paste(canvas, HEAD, 540, head_y)
    return canvas.convert('RGB')

if ONLY:
    for t in ONLY:
        fr = subprocess.run(['ffmpeg', '-v', 'error', '-ss', str(t), '-i', D + 'work/base.mp4', '-frames:v', '1', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], capture_output=True).stdout
        img = Image.frombytes('RGB', (W, H), fr)
        render(t, img).save(D + f'work/prev_{t:05.2f}.jpg', quality=88)
    sys.exit()

dec = subprocess.Popen(['ffmpeg', '-v', 'error', '-i', D + 'work/base.mp4', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], stdout=subprocess.PIPE)
enc = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                        '-i', D + 'work/base.mp4', '-map', '0:v', '-map', '1:a', '-c:v', 'libx264', '-preset', 'slow', '-crf', '17',
                        '-pix_fmt', 'yuv420p', '-profile:v', 'high', '-c:a', 'aac', '-b:a', '192k', '-ar', '48000', '-ac', '2',
                        '-movflags', '+faststart', '-shortest', OUT], stdin=subprocess.PIPE)
n = 0; sz = W * H * 3
while True:
    buf = dec.stdout.read(sz)
    if len(buf) < sz: break
    t = n / FPS
    enc.stdin.write(render(t, Image.frombytes('RGB', (W, H), buf)).tobytes())
    n += 1
    if n % 150 == 0: print('quadro', n, flush=True)
enc.stdin.close(); enc.wait(); print('ok', n)
