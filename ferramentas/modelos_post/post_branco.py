"""Estático FUNDO BRANCO (modelo do Drive: "Pedir orientação... É gestão.").
Uso: python3 post_branco.py SAIDA_SEM_EXT "FRASE PRINCIPAL" "VIRADA"
Gera SAIDA_mv.jpg (@mvitoriacoelho.adv) e SAIDA_mvc.jpg (@mvc.advocaciabancaria)."""
import sys
from PIL import Image, ImageDraw, ImageFont
S='/home/user/mvc-midias-posts/ferramentas/modelos_post/'
W,H,X=1080,1350,92
def f(w,s): return ImageFont.truetype(S+f'fonts/Poppins-{w}.ttf',s)
def wrap(d,t,font,maxw):
    out=[];cur=''
    for w in t.split():
        c=(cur+' '+w).strip()
        if d.textlength(c,font=font)<=maxw: cur=c
        else: out.append(cur);cur=w
    out.append(cur);return out
def render(frase,virada,handle):
    im=Image.new('RGB',(W,H),'white');d=ImageDraw.Draw(im)
    for s in range(124,60,-4):
        F=f('Bold',s);l1=wrap(d,frase,F,W-2*X);l2=wrap(d,virada,F,W-2*X);lh=int(s*1.13)
        tot=(len(l1)+len(l2))*lh+int(s*1.1)
        if tot<=880: break
    y=150+(880-tot)//2
    for l in l1: d.text((X,y),l,font=F,fill=(17,17,17));y+=lh
    y+=int(s*1.1)
    for l in l2: d.text((X,y),l,font=F,fill=(17,17,17));y+=lh
    av=Image.open(S+'avatar_mc.png').resize((78,78),Image.LANCZOS)
    im.paste(av,(X,1196),av)
    d.text((X+98,1235),handle,font=f('SemiBold',30),fill=(85,85,85),anchor='lm')
    return im
if __name__=='__main__':
    out,fr,vi=sys.argv[1:4]
    render(fr,vi,'@mvitoriacoelho.adv').save(out+'_mv.jpg',quality=93)
    render(fr,vi,'@mvc.advocaciabancaria').save(out+'_mvc.jpg',quality=93)
    print('ok',out)
