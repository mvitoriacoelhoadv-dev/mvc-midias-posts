"""Gera uma estática de impacto: python3 post_estatica.py SAIDA.jpg "ROTULO" "AFIRMAÇÃO" "VIRADA" "APOIO" """
import sys
sys.path.insert(0, '/home/user/mvc-midias-posts/ferramentas/modelos_post')
from gen import *

def estatica_txt(rotulo, afirm, virada, apoio):
    W, H = 1080, 1350; im = dark_bg(W, H); d = ImageDraw.Draw(im)
    spaced(d, (0, 120), rotulo, mont('SemiBold', 24), GOLD, 8, anchor_center=W / 2)
    d.line([(W / 2 - 40, 170), (W / 2 + 40, 170)], fill=GOLD_D, width=2)
    f1 = play('Bold', 84); l1 = wrap(afirm, f1, 880)
    f2 = play('SemiBold Italic', 72, it=True); l2 = wrap(virada, f2, 900)
    f3 = mont('Medium', 32); l3 = wrap(apoio, f3, 760)
    total = len(l1) * 100 + 30 + len(l2) * 88 + 90 + len(l3) * 46
    y = max(260, (H - total) // 2 - 40)
    y = draw_lines(im, l1, f1, 0, y, WHITE, 100, align='c', W=W)
    y = draw_lines(im, l2, f2, 0, y + 30, None, 88, gold=True, align='c', W=W)
    d.line([(W / 2 - 60, y + 50), (W / 2 + 60, y + 50)], fill=GOLD_D, width=2)
    draw_lines(im, l3, f3, 0, y + 90, MUTED, 46, align='c', W=W)
    L = logo(300, GOLD); im.alpha_composite(L, ((W - L.width) // 2, H - L.height - 70))
    return im.convert('RGB')

if __name__ == '__main__':
    out, rot, a, v, ap = sys.argv[1:6]
    estatica_txt(rot, a, v, ap).save(out, quality=92, optimize=True)
    print('ok', out)
