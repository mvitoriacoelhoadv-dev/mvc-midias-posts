"""Formatos novos (10/12): carrossel branco, foto+frase, vídeo foto em movimento, vídeo checklist, vídeo tipografia.
Uso via import; ver funções."""
import sys, os, subprocess, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gen import *
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageOps
S_=os.path.dirname(os.path.abspath(__file__))+'/'
def pop(w,s): return ImageFont.truetype(S_+f'fonts/Poppins-{w}.ttf',s)
INK=(17,17,17); GR=(85,85,85)
def wrapd(d,t,f,mw):
    out=[];cur=''
    for w in t.split():
        c=(cur+' '+w).strip()
        if d.textlength(c,font=f)<=mw: cur=c
        else: out.append(cur);cur=w
    out.append(cur);return out
def rodape(im,handle,n=None,tot=None):
    d=ImageDraw.Draw(im); X=92
    av=Image.open(S_+'avatar_mc.png').resize((78,78),Image.LANCZOS); im.paste(av,(X,1196),av)
    d.text((X+98,1235),handle,font=pop('SemiBold',30),fill=GR,anchor='lm')
    if n: d.text((1080-X,1235),f'{n}/{tot}',font=pop('SemiBold',30),fill=GR,anchor='rm')
# ---------- carrossel branco ----------
def carrossel(slides,out,handles=(('mv','@mvitoriacoelho.adv'),('mvc','@mvc.advocaciabancaria'))):
    """slides: lista de (titulo, corpo|None). 1º = capa (só título grande), último pode ser fechamento."""
    for suf,h in handles:
        for i,(tit,corpo) in enumerate(slides):
            im=Image.new('RGB',(1080,1350),'white'); d=ImageDraw.Draw(im); X=92
            if corpo is None:
                for s in range(118,60,-4):
                    F=pop('Bold',s); L=wrapd(d,tit,F,1080-2*X); lh=int(s*1.13)
                    if len(L)*lh<=760: break
                y=150+(820-len(L)*lh)//2
                for l in L: d.text((X,y),l,font=F,fill=INK); y+=lh
                if i==0: d.text((X,1080),'arraste para o lado  >>',font=pop('SemiBold',34),fill=GOLD_D)
            else:
                d.text((X,170),f'{i:02d}',font=pop('Bold',90),fill=GOLD_D)
                F=pop('Bold',80); y=330
                for l in wrapd(d,tit,F,1080-2*X): d.text((X,y),l,font=F,fill=INK); y+=92
                y+=50; F2=pop('Medium' if os.path.exists(S_+'fonts/Poppins-Medium.ttf') else 'SemiBold',50)
                for l in wrapd(d,corpo,F2,1080-2*X): d.text((X,y),l,font=F2,fill=(60,60,60)); y+=70
            rodape(im,h,i+1,len(slides)); im.save(f'{out}_{suf}_{i+1}.jpg',quality=92)
# ---------- foto + frase (estático) ----------
def foto_frase(foto,frase,virada,out,crop_y=0.3):
    src=ImageOps.exif_transpose(Image.open(foto)).convert('RGB')
    for suf,h in (('mv','@mvitoriacoelho.adv'),('mvc','@mvc.advocaciabancaria')):
        im=Image.new('RGB',(1080,1350),'white'); d=ImageDraw.Draw(im); X=92
        ph=ImageOps.fit(src,(896,620),centering=(0.5,crop_y)); im.paste(ph,(X,110))
        y=780
        for s in range(64,40,-2):
            F=pop('Bold',s); L1=wrapd(d,frase,F,896); L2=wrapd(d,virada,F,896); lh=int(s*1.15)
            if (len(L1)+len(L2))*lh+20<=380: break
        for l in L1: d.text((X,y),l,font=F,fill=INK); y+=lh
        y+=20
        for l in L2: d.text((X,y),l,font=F,fill=GOLD_D); y+=lh
        rodape(im,h); im.save(f'{out}_{suf}.jpg',quality=92)
# ---------- vídeos ----------
def _ff(args): subprocess.run(['ffmpeg','-v','error','-y']+args,check=True)
def _mux(frames_pattern,trilha,dur,out,fps=30):
    _ff(['-framerate',str(fps),'-i',frames_pattern,'-i',trilha,'-filter_complex',
         f'[1:a]atrim=0:{dur},afade=t=in:d=0.6,afade=t=out:st={dur-1.5}:d=1.5,loudnorm=I=-16:TP=-1.5[a]',
         '-map','0:v','-map','[a]','-t',str(dur),'-c:v','libx264','-crf','20','-preset','medium','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-movflags','+faststart',out])
def _txtlayer(lines_w,lines_g,y0):
    im=Image.new('RGBA',(1080,1920),(0,0,0,0)); f1=play('Bold',74); f2=play('SemiBold Italic',66,it=True); y=y0
    for l in lines_w: shadow_text(im,(0,y),l,f1,WHITE,center_w=1080); y+=92
    y+=14
    for l in lines_g:
        g=gold_text(l,f2); im.alpha_composite(g,((1080-g.width)//2,y)); y+=84
    return im
def foto_movimento(foto,cenas,trilha,out,dur_cena=4.0,crop_x=0.5):
    """Ken Burns lento na foto + cenas de texto (lista de (brancas,douradas)); última cena com logo."""
    import tempfile; tmp=tempfile.mkdtemp(dir='/tmp')
    src=ImageOps.exif_transpose(Image.open(foto)).convert('RGB')
    base=ImageOps.fit(src,(1300,2311),centering=(crop_x,0.35))
    g=np.zeros((1920,1080,4),np.uint8); g[...,:3]=(12,8,7); a=np.zeros(1920); a[650:1050]=np.linspace(0,225,400); a[1050:]=225; g[...,3]=a[:,None].astype(np.uint8)
    grad=Image.fromarray(g,'RGBA')
    layers=[_txtlayer(w,gd,1180) for w,gd in cenas]
    L=logo(300,GOLD); layers[-1].alpha_composite(L,((1080-L.width)//2,1920-L.height-130))
    fps=30; N=int(dur_cena*len(cenas)*fps)
    for k in range(N):
        t=k/(N-1); z=1+0.12*t; w=int(1080*z); h=int(1920*z)
        fr=base.resize((int(1300*w/1300*1.0),int(2311*w/1300)),Image.BILINEAR) if False else None
        cw,ch=int(1300/z),int(2311/z); x0=(1300-cw)//2; y0=int((2311-ch)*0.4)
        fr=base.crop((x0,y0,x0+cw,y0+ch)).resize((1080,1920),Image.BILINEAR).convert('RGBA')
        fr.alpha_composite(grad); ci=min(int(k/fps/dur_cena),len(cenas)-1)
        tl=layers[ci]; lt=(k/fps)-ci*dur_cena; al=min(1,lt/0.4)
        if al<1: tl=Image.blend(Image.new('RGBA',tl.size,(0,0,0,0)),tl,al)
        fr.alpha_composite(tl); fr.convert('RGB').save(f'{tmp}/f{k:05d}.jpg',quality=88)
    _mux(f'{tmp}/f%05d.jpg',trilha,dur_cena*len(cenas),out); subprocess.run(['rm','-rf',tmp])
def checklist(foto,titulo,itens,fecho,trilha,out,dt=2.2):
    """Foto desfocada escura + título + itens aparecendo um a um + fecho e logo."""
    import tempfile; tmp=tempfile.mkdtemp(dir='/tmp')
    src=ImageOps.exif_transpose(Image.open(foto)).convert('RGB')
    bg=ImageOps.fit(src,(1080,1920)).filter(ImageFilter.GaussianBlur(18))
    bg=Image.blend(bg,Image.new('RGB',bg.size,(12,8,7)),0.72).convert('RGBA')
    ft=play('Bold',84); fi=mont('SemiBold',62)
    def lay(n,fim=False):
        im=bg.copy(); y=420
        for l in wrap(titulo,ft,920): shadow_text(im,(0,y),l,ft,WHITE,center_w=1080); y+=104
        y+=60; d=ImageDraw.Draw(im)
        for i,it in enumerate(itens[:n]):
            d.ellipse((80,y+6,140,y+66),outline=GOLD,width=5); d.text((110,y+36),str(i+1),font=mont('Bold',36),fill=GOLD,anchor='mm')
            yy=y
            for l in wrap(it,fi,820): d.text((170,yy),l,font=fi,fill=WHITE); yy+=76
            y=yy+36
        if fim:
            y+=30
            for l in wrap(fecho,play('SemiBold Italic',60,it=True),920):
                g=gold_text(l,play('SemiBold Italic',60,it=True)); im.alpha_composite(g,((1080-g.width)//2,y)); y+=80
            L=logo(280,GOLD); im.alpha_composite(L,((1080-L.width)//2,1920-L.height-120))
        return im.convert('RGB')
    states=[lay(0)]+[lay(i+1) for i in range(len(itens))]+[lay(len(itens),True)]
    durs=[1.6]+[dt]*len(itens)+[4.0]; fps=30; k=0
    for st,dd in zip(states,durs):
        n=int(dd*fps)
        for j in range(n):
            if j==0: st.save(f'{tmp}/f{k:05d}.jpg',quality=90); base=k
            else: os.symlink(f'{tmp}/f{base:05d}.jpg',f'{tmp}/f{k:05d}.jpg')
            k+=1
    durs=[k/fps]
    _mux(f'{tmp}/f%05d.jpg',trilha,sum(durs),out); subprocess.run(['rm','-rf',tmp])
def tipografia(frases,trilha,out,dt=2.6):
    """Fundo creme, frases curtas uma a uma (palavra-chave dourada entre *asteriscos*), logo no fim."""
    import tempfile; tmp=tempfile.mkdtemp(dir='/tmp'); fps=30; k=0
    F=pop('Bold',96)
    def card(fr,fim=False):
        im=Image.new('RGB',(1080,1920),CREAM); d=ImageDraw.Draw(im)
        words=fr.split(); lines=[];cur=[]
        for w in words:
            c=' '.join(x.replace('*','') for x in cur+[w])
            if d.textlength(c,font=F)<=900: cur.append(w)
            else: lines.append(cur);cur=[w]
        lines.append(cur); lh=118; y=(1920-len(lines)*lh)//2-80; gold=False
        for ln in lines:
            x=90
            for w in ln:
                st=w.startswith('*'); en=w.rstrip('.,!?:;').endswith('*')
                if st: gold=True
                col=GOLD_D if gold else INK; t=w.replace('*','')+' '
                d.text((x,y),t,font=F,fill=col); x+=d.textlength(t,font=F)
                if en: gold=False
            y+=lh
        if fim:
            L=logo(300,GOLD_D).convert('RGBA'); im=im.convert('RGBA'); im.alpha_composite(L,((1080-L.width)//2,1920-L.height-170)); im=im.convert('RGB')
        return im
    for i,fr in enumerate(frases):
        st=card(fr,i==len(frases)-1); dd=dt+(1.5 if i==len(frases)-1 else 0); n=int(dd*fps)
        for j in range(n):
            if j<6: Image.blend(Image.new('RGB',st.size,CREAM),st,(j+1)/6).save(f'{tmp}/f{k:05d}.jpg',quality=90)
            elif j==6: st.save(f'{tmp}/f{k:05d}.jpg',quality=90); base=k
            else: os.symlink(f'{tmp}/f{base:05d}.jpg',f'{tmp}/f{k:05d}.jpg')
            k+=1
    _mux(f'{tmp}/f%05d.jpg',trilha,k/fps,out); subprocess.run(['rm','-rf',tmp])
def foto_cheia(foto,frase,virada,out,crop=(0.5,0.4)):
    """Estático 4:5 com foto inteira, gradiente escuro embaixo e frase (Playfair branco + dourado)."""
    src=ImageOps.exif_transpose(Image.open(foto)).convert('RGB')
    for suf,h in (('mv','@mvitoriacoelho.adv'),('mvc','@mvc.advocaciabancaria')):
        im=ImageOps.fit(src,(1080,1350),centering=crop).convert('RGBA')
        g=np.zeros((1350,1080,4),np.uint8); g[...,:3]=(12,8,7); a=np.zeros(1350); a[500:900]=np.linspace(0,235,400); a[900:]=235; g[...,3]=a[:,None].astype(np.uint8)
        im.alpha_composite(Image.fromarray(g,'RGBA'))
        f1=play('Bold',70); f2=play('SemiBold Italic',62,it=True); y=860
        for l in wrap(frase,f1,920): shadow_text(im,(0,y),l,f1,WHITE,center_w=1080); y+=86
        y+=14
        for l in wrap(virada,f2,920):
            gt=gold_text(l,f2); im.alpha_composite(gt,((1080-gt.width)//2,y)); y+=78
        d=ImageDraw.Draw(im); d.text((540,1290),h,font=pop('SemiBold',28),fill=(200,190,175),anchor='mm')
        im.convert('RGB').save(f'{out}_{suf}.jpg',quality=92)
