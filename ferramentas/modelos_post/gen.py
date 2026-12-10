import sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

S = '/home/user/mvc-midias-posts/ferramentas/modelos_post/'
FD = S + 'fonts/'
OUT = S

# ---------------- paleta da marca ----------------
BG_TOP = (46, 22, 11); BG_BOT = (12, 8, 7)
GOLD_L = (240, 211, 154); GOLD_D = (176, 134, 80); GOLD = (217, 178, 122)
WINE = (142, 42, 34); CREAM = (247, 241, 232); BROWN = (74, 44, 24)
WHITE = (244, 239, 232); MUTED = (176, 160, 140)

def mont(w, s):
    f = ImageFont.truetype(FD + 'Montserrat.ttf', s); f.set_variation_by_name(w); return f
def play(w, s, it=False):
    f = ImageFont.truetype(FD + ('PlayfairItalic.ttf' if it else 'Playfair.ttf'), s); f.set_variation_by_name(w); return f

def dark_bg(w, h):
    yy, xx = np.mgrid[0:h, 0:w]
    t = (yy / h)[..., None]
    base = np.array(BG_TOP) * (1 - t) + np.array(BG_BOT) * t
    r = np.sqrt(((xx - w * .5) / (w * .7)) ** 2 + ((yy - h * .05) / (h * .45)) ** 2)
    g = (np.clip(1 - r, 0, 1) ** 2)[..., None]
    img = base * (1 - g * .5) + np.array((92, 56, 30)) * g * .5
    return Image.fromarray(img.clip(0, 255).astype(np.uint8)).convert('RGBA')

def gold_text(text, font, size_pad=6):
    d = ImageDraw.Draw(Image.new('L', (1, 1)))
    bb = d.textbbox((0, 0), text, font=font)
    w, h = bb[2] - bb[0] + size_pad * 2, bb[3] - bb[1] + size_pad * 2
    mask = Image.new('L', (w, h), 0); ImageDraw.Draw(mask).text((size_pad - bb[0], size_pad - bb[1]), text, font=font, fill=255)
    t = np.linspace(0, 1, h)[:, None, None]
    grad = np.array(GOLD_L) * (1 - t) + np.array(GOLD_D) * t
    grad = np.broadcast_to(grad, (h, w, 3)).astype(np.uint8)
    im = Image.fromarray(grad).convert('RGBA'); im.putalpha(mask); return im

def wrap(text, font, maxw):
    d = ImageDraw.Draw(Image.new('L', (1, 1))); words = text.split(); lines = []; cur = ''
    for w in words:
        t = (cur + ' ' + w).strip()
        if d.textlength(t, font=font) <= maxw: cur = t
        else: lines.append(cur); cur = w
    lines.append(cur); return lines

def draw_lines(img, lines, font, x, y, fill, lh, gold=False, align='l', W=None):
    d = ImageDraw.Draw(img)
    for l in lines:
        if gold:
            g = gold_text(l, font); xx = x if align == 'l' else (W - g.width) // 2
            img.alpha_composite(g, (int(xx), int(y)))
        else:
            xx = x if align == 'l' else (W - d.textlength(l, font=font)) / 2
            d.text((xx, y), l, font=font, fill=fill)
        y += lh
    return y

def spaced(d, xy, text, font, fill, sp=6, anchor_center=None):
    x, y = xy
    if anchor_center is not None:
        tw = sum(d.textlength(c, font=font) + sp for c in text) - sp; x = anchor_center - tw / 2
    for c in text:
        d.text((x, y), c, font=font, fill=fill); x += d.textlength(c, font=font) + sp

# logo: alfa a partir do logo claro
lg = Image.open(OUT + 'logo_light_crop.png').convert('RGB')
a = np.array(lg).astype(float); lum = a.mean(axis=2)
alpha = np.clip((250 - lum) * 2.2, 0, 255).astype(np.uint8)
def logo(width, color=None):
    rgb = np.array(lg) if color is None else np.broadcast_to(np.array(color, np.uint8), a.shape).copy()
    im = Image.fromarray(rgb.astype(np.uint8)).convert('RGBA'); im.putalpha(Image.fromarray(alpha))
    im = im.crop(im.getbbox()); h = int(im.height * width / im.width)
    return im.resize((width, h), Image.LANCZOS)

def rr(img, box, r, fill=None, outline=None, width=1):
    ss = 3; x0, y0, x1, y1 = box; w, h = int(x1 - x0), int(y1 - y0)
    m = Image.new('RGBA', (w * ss, h * ss), (0, 0, 0, 0))
    ImageDraw.Draw(m).rounded_rectangle([0, 0, w * ss - 1, h * ss - 1], r * ss, fill=fill, outline=outline, width=width * ss)
    img.alpha_composite(m.resize((w, h), Image.LANCZOS), (int(x0), int(y0)))

def shadow_text(img, xy, text, font, fill, center_w=None, blur=8, op=210):
    d = ImageDraw.Draw(img); x, y = xy
    if center_w: x = (center_w - d.textlength(text, font=font)) / 2
    sh = Image.new('RGBA', img.size, (0, 0, 0, 0)); ImageDraw.Draw(sh).text((x, y + 4), text, font=font, fill=(0, 0, 0, op))
    img.alpha_composite(sh.filter(ImageFilter.GaussianBlur(blur))); d.text((x, y), text, font=font, fill=fill)

def rich_line(img, y, parts, font, W, shadow=True):
    d = ImageDraw.Draw(img); tw = sum(d.textlength(p, font=font) for p, _ in parts); x = (W - tw) / 2
    for p, c in parts:
        if shadow: shadow_text(img, (x, y), p, font, c)
        else: d.text((x, y), p, font=font, fill=c)
        x += d.textlength(p, font=font)

# =============== 1. ESTÁTICA DE IMPACTO (1080x1350) ===============
def estatica():
    W, H = 1080, 1350; im = dark_bg(W, H); d = ImageDraw.Draw(im)
    spaced(d, (0, 120), 'PARA O EMPRESÁRIO', mont('SemiBold', 24), GOLD, 8, anchor_center=W / 2)
    d.line([(W / 2 - 40, 170), (W / 2 + 40, 170)], fill=GOLD_D, width=2)
    f1 = play('Bold', 84); y = 300
    y = draw_lines(im, wrap('O empresário não tem medo de trabalhar.', f1, 880), f1, 0, y, WHITE, 100, align='c', W=W)
    f2 = play('SemiBold Italic', 72, it=True); y += 30
    y = draw_lines(im, wrap('Tem medo de trabalhar tanto e ainda não conseguir pagar as contas.', f2, 900), f2, 0, y, None, 88, gold=True, align='c', W=W)
    d.line([(W / 2 - 60, y + 50), (W / 2 + 60, y + 50)], fill=GOLD_D, width=2)
    f3 = mont('Medium', 32)
    draw_lines(im, wrap('Se você se reconhece nessa frase, você não está sozinho.', f3, 760), f3, 0, y + 90, MUTED, 46, align='c', W=W)
    L = logo(300, GOLD); im.alpha_composite(L, ((W - L.width) // 2, H - L.height - 70))
    return im.convert('RGB')

# =============== 2. CARROSSEL TÉCNICO (3 de 7 slides) ===============
def car_capa():
    W, H = 1080, 1350; im = dark_bg(W, H); d = ImageDraw.Draw(im)
    spaced(d, (90, 110), 'GUIA PARA O EMPRESÁRIO', mont('SemiBold', 24), GOLD, 8)
    f = play('Bold', 104); y = 300
    y = draw_lines(im, ['Capital de giro:'], f, 90, y, WHITE, 165)
    y = draw_lines(im, ['5 perguntas'], play('Black', 128), 90, y, None, 150, gold=True)
    y = draw_lines(im, ['antes de assinar'], f, 90, y, WHITE, 130)
    draw_lines(im, wrap('Faça todas antes de contratar crédito para a sua empresa.', mont('Medium', 34), 820), mont('Medium', 34), 90, y + 50, MUTED, 48)
    L = logo(250, GOLD); im.alpha_composite(L, (90, H - L.height - 80))
    d.text((W - 260, H - 125), 'arraste  →', font=mont('SemiBold', 30), fill=GOLD)
    d.text((W - 150, 110), '1/7', font=mont('SemiBold', 26), fill=MUTED)
    return im.convert('RGB')

def car_interno():
    W, H = 1080, 1350; im = dark_bg(W, H); d = ImageDraw.Draw(im)
    spaced(d, (90, 110), 'PERGUNTA 2', mont('SemiBold', 24), GOLD, 8); d.text((W - 150, 110), '3/7', font=mont('SemiBold', 26), fill=MUTED)
    g = gold_text('02', play('Black', 200)); im.alpha_composite(g, (80, 190))
    f = mont('Bold', 58); y = draw_lines(im, wrap('Qual é o custo efetivo total (CET)?', f, 880), f, 90, 470, WHITE, 72)
    fb = mont('Regular', 36)
    y = draw_lines(im, wrap('A taxa de juros sozinha não conta a história toda. O CET soma juros, tarifas, seguros e IOF. É ele que mostra quanto o crédito custa de verdade.', fb, 880), fb, 90, y + 40, (220, 210, 198), 52)
    # caixa de destaque
    by = y + 50; rr(im, (90, by, 990, by + 200), 22, fill=(36, 20, 13, 255), outline=GOLD_D + (255,), width=3)
    d = ImageDraw.Draw(im)
    d.ellipse([125, by + 60, 205, by + 140], fill=GOLD); d.text((152, by + 66), '!', font=mont('Black', 56), fill=BROWN)
    draw_lines(im, wrap('Peça o CET por escrito antes de assinar. Compare pelo CET, não pela parcela.', mont('SemiBold', 34), 720), mont('SemiBold', 34), 235, by + 48, WHITE, 48)
    L = logo(180, GOLD); im.alpha_composite(L, (90, H - L.height - 70))
    return im.convert('RGB')

def car_final():
    W, H = 1080, 1350; im = Image.new('RGBA', (W, H), CREAM + (255,)); d = ImageDraw.Draw(im)
    L = logo(420); im.alpha_composite(L, ((W - L.width) // 2, 130))
    f = play('Bold', 86)
    y = draw_lines(im, ['Dívida bem entendida'], f, 0, 520, BROWN, 100, align='c', W=W)
    y = draw_lines(im, ['pesa menos.'], play('Bold Italic', 86, it=True), 0, y, (160, 112, 60), 100, align='c', W=W)
    d.line([(W / 2 - 60, y + 40), (W / 2 + 60, y + 40)], fill=GOLD_D, width=3)
    items = [('Salve', 'para consultar antes de pedir crédito'), ('Compartilhe', 'com um empresário que precisa ver'), ('Fale com a nossa equipe', 'para entender o seu contrato')]
    y += 100
    for a_, b_ in items:
        d.ellipse([170, y + 14, 186, y + 30], fill=GOLD_D)
        d.text((210, y), a_, font=mont('Bold', 36), fill=BROWN); y += 48
        d.text((210, y), b_, font=mont('Regular', 32), fill=(110, 86, 66)); y += 70
    d.text((W - 150, 110), '7/7', font=mont('SemiBold', 26), fill=(150, 130, 110))
    return im.convert('RGB')

# =============== 3. REACT (1080x1920) ===============
def headline_box(l1, l2, w=980):
    f = play('SemiBold', 44); fi = play('Italic', 40, it=True)
    box = Image.new('RGBA', (w, 150), (0, 0, 0, 0)); rr(box, (0, 0, w, 150), 16, fill=CREAM + (255,), outline=GOLD_D + (255,), width=3)
    d = ImageDraw.Draw(box)
    d.text(((w - d.textlength(l1, font=f)) / 2, 22), l1, font=f, fill=BROWN)
    d.text(((w - d.textlength(l2, font=fi)) / 2, 80), l2, font=fi, fill=(140, 96, 52))
    return box

def react():
    W, H = 1080, 1920; im = Image.new('RGBA', (W, H), BG_BOT + (255,))
    ref = Image.open(OUT + 'react_ref.png').convert('RGB')
    news = ref.crop((140, 140, 1030, 765)).resize((1080, 760), Image.LANCZOS)
    top = Image.new('RGB', (W, 960), (0, 0, 0)); top.paste(news, (0, 190))
    im.paste(top, (0, 0))
    # topo: palavra-gancho
    d = ImageDraw.Draw(im)
    rr(im, (0, 0, W, 190), 0, fill=WINE + (255,))
    fh = mont('Black', 110); d = ImageDraw.Draw(im)
    d.text(((W - d.textlength('DESABOU!', font=fh)) / 2, 28), 'DESABOU!', font=fh, fill=WHITE)
    d.text((W - 360, 205), 'fonte: Jovem Pan News', font=mont('Medium', 26), fill=(200, 200, 200))
    # metade de baixo: Dra.
    dra = Image.open(OUT + 'dra_c.png').convert('RGB')
    dra = dra.crop((0, 380, 1080, 380 + 960)); im.paste(dra, (0, 960))
    # selo REACT + headline na divisão
    hb = headline_box('Banco do Brasil perdeu 65% do lucro', '(imagina o que isso faz com a sua empresa)')
    im.alpha_composite(hb, ((W - hb.width) // 2, 960 - 75))
    rr(im, (60, 960 - 120, 250, 960 - 72), 24, fill=GOLD + (255,))
    d = ImageDraw.Draw(im); spaced(d, (88, 960 - 113), 'REACT', mont('ExtraBold', 26), BROWN, 6)
    rich_line(im, 1720, [('se até o ', WHITE), ('banco', GOLD), (' sente', WHITE)], mont('ExtraBold', 54), W)
    L = logo(150, GOLD); im.alpha_composite(L, (W - L.width - 40, H - L.height - 40))
    return im.convert('RGB')

# =============== 4. VÍDEO DIRETO DE OPINIÃO (1080x1920) ===============
def direto_split():
    W, H = 1080, 1920; im = Image.new('RGBA', (W, H), BG_BOT + (255,)); PH = 766
    im.alpha_composite(dark_bg(W, PH), (0, 0)); d = ImageDraw.Draw(im)
    rich_line(im, 80, [('a proposta do ', WHITE), ('gerente', GOLD)], mont('Bold', 48), W, shadow=False)
    for i, (lab, frac, col, tag) in enumerate([('parcela', .45, GOLD, '↓ menor'), ('prazo', 1.0, (196, 72, 52), '↑ maior')]):
        y = 220 + i * 140; rr(im, (90, y, 990, y + 115), 22, fill=(30, 17, 11, 255), outline=(90, 60, 40, 255), width=2)
        d = ImageDraw.Draw(im); d.text((125, y + 33), lab, font=mont('SemiBold', 40), fill=WHITE)
        rr(im, (320, y + 40, 720, y + 75), 17, fill=(60, 40, 28, 255)); rr(im, (320, y + 40, 320 + int(400 * frac), y + 75), 17, fill=col + (255,))
        d = ImageDraw.Draw(im); d.text((790, y + 36), tag, font=mont('Bold', 36), fill=col)
    rich_line(im, 530, [('dívida maior ', (196, 72, 52)), ('≠', WHITE), (' dívida melhor', GOLD)], mont('ExtraBold', 52), W, shadow=False)
    dra = Image.open(OUT + 'dra_a.png').convert('RGB').crop((0, 330, 1080, 330 + H - PH)); im.paste(dra, (0, PH))
    hb = headline_box('A parcela diminuiu, mas a dívida aumentou', '(o risco de renegociar só com o gerente)')
    im.alpha_composite(hb, ((W - hb.width) // 2, PH - 75))
    rich_line(im, 1760, [('maior não ', WHITE), ('significa', GOLD)], mont('ExtraBold', 56), W)
    return im.convert('RGB')

def direto_full():
    W, H = 1080, 1920; im = Image.open(OUT + 'dra_b.png').convert('RGBA')
    g = np.zeros((600, W, 4), np.uint8); g[..., :3] = BG_BOT; g[..., 3] = np.linspace(190, 0, 600).astype(np.uint8)[:, None]
    im.alpha_composite(Image.fromarray(g, 'RGBA'), (0, 0))
    rich_line(im, 180, [('não adianta só a ', WHITE), ('parcela', GOLD)], mont('Bold', 54), W)
    rich_line(im, 1280, [('a ', WHITE), ('realidade', GOLD), (' financeira', WHITE)], mont('ExtraBold', 56), W)
    hb = headline_box('A parcela diminuiu, mas a dívida aumentou', '(o risco de renegociar só com o gerente)')
    im.alpha_composite(hb, ((W - hb.width) // 2, 1380))
    return im.convert('RGB')

if __name__ == '__main__':
    estatica().save(OUT + '1_estatica.jpg', quality=92)
    c = [car_capa(), car_interno(), car_final()]
    for i, x in enumerate(c): x.save(OUT + f'2_carrossel_{i+1}.jpg', quality=92)
    react().save(OUT + '3_react.jpg', quality=92)
    direto_split().save(OUT + '4_direto_dividida.jpg', quality=92)
    direto_full().save(OUT + '4_direto_cheia.jpg', quality=92)
    print('ok')
