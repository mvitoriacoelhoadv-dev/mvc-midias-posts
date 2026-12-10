"""React com comentários em texto (sem gravação da Dra.). Uso: python3 react_texto.py"""
import sys, subprocess, numpy as np
sys.path.insert(0, '/home/user/mvc-midias-posts/ferramentas/modelos_post')
from gen import *
SP='/tmp/mvc/'
CFG={}
if len(sys.argv)>1: exec(open(sys.argv[1]).read(),CFG)
SRC=CFG.get('SRC',SP+'1yd_T1k6amREkpvND4ig6xMY88codO_q2.mp4'); OUTV=CFG.get('OUTV',SP+'react_cnh.mp4')
W,H,FPS=1080,1920,30; TOPH=770
# (tipo, a, b) para trecho de notícia; ('c', dur, linhas) para comentário
PLAN0=[('n',0.0,14.82),('c',4.5,[[('calma. ',WHITE),('não é',WHITE)],[('automático.',GOLD)]]),
      ('n',59.98,63.78),('n',74.88,88.82),
      ('c',5.0,[[('só acontece com ',WHITE)],[('processo judicial',GOLD)],[('e decisão do juiz,',WHITE)],[('caso a caso.',WHITE)]]),
      ('n',115.80,130.56),
      ('c',6.0,[[('o melhor momento',WHITE)],[('para agir é ',WHITE),('antes',GOLD)],[('do processo.',WHITE)]])]
PLAN=CFG.get('PLAN',PLAN0)
SEGS=[]
for l in open(CFG.get('TXT',SP+'cnh.txt')):
    if l.startswith('['):
        a,b=l[1:l.index(']')].split('-'); SEGS.append((float(a),float(b),l[l.index(']')+2:].strip()))
CAPFIX=CFG.get('CAPFIX',{})
CAPFIX.update({'Mas de 73':'Mais de 73','Fate carteira':'A carteira','Oi Pati':'oi, Pati'})
def cap(t):
    for s in SEGS:
        if s[0]<=t<s[1]:
            x=s[2]
            for k,v in CAPFIX.items(): x=x.replace(k,v)
            return x
    return ''
# base fixa
base=Image.new('RGBA',(W,H),BG_BOT+(255,))
DRA=CFG.get('DRA')
if DRA:
    SH=Image.new('RGBA',(W,960),(12,8,7,255))
    g=np.zeros((960,W),np.uint8); g[560:700]=np.linspace(0,215,140)[:,None]; g[700:]=215; SH.putalpha(Image.fromarray(g))
    _dp=subprocess.Popen(['ffmpeg','-v','error','-stream_loop','-1','-i',DRA,'-vf',CFG.get('DRA_VF','crop=1215:1080:420:0,scale=1080:960,fps=30'),'-an','-f','rawvideo','-pix_fmt','rgb24','-'],stdout=subprocess.PIPE)
    def dra_next():
        r=_dp.stdout.read(1080*960*3); fr=Image.frombytes('RGB',(1080,960),r).convert('RGBA'); fr.alpha_composite(SH); return fr
else:
    dra=Image.open('/home/user/mvc-midias-posts/ferramentas/modelos_post/dra_b.png').convert('RGB').resize((670,1191),Image.LANCZOS).crop((0,40,670,1000)).convert('RGBA')
    m=np.full((960,670),255,np.float32); r=np.linspace(0,1,90); m[:,:90]*=r; m[:,-90:]*=r[::-1]
    dra.putalpha(Image.fromarray(m.astype(np.uint8))); base.alpha_composite(dra,(205,960))
    g=np.zeros((960,W),np.uint8); g[480:640]=np.linspace(0,225,160)[:,None]; g[640:]=225
    sh=Image.new('RGBA',(W,960),(12,8,7,255)); sh.putalpha(Image.fromarray(g)); base.alpha_composite(sh,(0,960))
d=ImageDraw.Draw(base); rr(base,(0,0,W,190),0,fill=WINE+(255,))
fh=mont('Black',104); d=ImageDraw.Draw(base); GH=CFG.get('GANCHO','ATENÇÃO!'); d.text(((W-d.textlength(GH,font=fh))/2,30),GH,font=fh,fill=WHITE)
fixo=Image.new('RGBA',(W,H),(0,0,0,0))
ImageDraw.Draw(fixo).rectangle((0,850,W,960),fill=BG_BOT+(255,))
fd=ImageDraw.Draw(fixo); fd.text((W-330,925),CFG.get('FONTE','fonte: JR Dinheiro'),font=mont('Medium',24),fill=(220,220,220))
hb=headline_box(*CFG.get('HEAD',('STF liberou apreensão da CNH por dívida','(mas não é bem assim)')))
fixo.alpha_composite(hb,((W-hb.width)//2,960-75))
rr(fixo,(60,960-120,250,960-72),24,fill=GOLD+(255,)); spaced(ImageDraw.Draw(fixo),(88,960-113),'REACT',mont('ExtraBold',26),BROWN,6)
L=logo(120,GOLD); fixo.alpha_composite(L,(W-L.width-30,H-L.height-30))
fcap=mont('ExtraBold',50); fc=mont('ExtraBold',66)
capcache={}
def cap_layer(txt):
    if txt not in capcache:
        im=Image.new('RGBA',(W,H),(0,0,0,0)); ls=wrap(txt.lower(),fcap,900)[:3]; y=1790-len(ls)*64
        for l in ls: shadow_text(im,(0,y),l,fcap,WHITE,center_w=W); y+=64
        capcache[txt]=im
    return capcache[txt]
def com_layer(lines,k):
    im=Image.new('RGBA',(W,H),(0,0,0,0)); y=1760-len(lines)*82
    for i,parts in enumerate(lines):
        if i<k: rich_line(im,y,parts,fc,W)
        y+=82
    return im
def news_frames(a,b):
    p=subprocess.Popen(['ffmpeg','-v','error','-ss',str(a),'-to',str(b),'-i',SRC,'-vf',CFG.get('NEWS_VF','crop=720:513:0:430,scale=1080:770,fps=30'),'-f','rawvideo','-pix_fmt','rgb24','-'],stdout=subprocess.PIPE)
    n=0
    while True:
        r=p.stdout.read(1080*770*3)
        if len(r)<1080*770*3: break
        yield n,Image.frombytes('RGB',(1080,770),r); n+=1
enc=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1080x1920','-r','30','-i','-','-c:v','libx264','-preset','medium','-crf','20','-pix_fmt','yuv420p',OUTV.replace('.mp4','_v.mp4')],stdin=subprocess.PIPE)
aud=[]; t=0.0; last=None
for it in PLAN:
    if it[0]=='n':
        a,b=it[1],it[2]
        for n,fr in news_frames(a,b):
            im=base.copy(); im.paste(fr,(0,190))
            if DRA: im.alpha_composite(dra_next(),(0,960))
            im.alpha_composite(fixo)
            c=cap(a+n/FPS)
            if c: im.alpha_composite(cap_layer(c))
            enc.stdin.write(im.convert('RGB').tobytes()); last=fr
        aud.append(('n',a,b,t)); t+=b-a
    else:
        dur,lines=it[1],it[2]; N=int(dur*FPS)
        dim=Image.eval(last,lambda v:int(v*.55))
        layers=[com_layer(lines,k) for k in range(len(lines)+1)]
        for n in range(N):
            k=min(len(lines),1+int(n/(0.55*FPS)))
            im=base.copy(); im.paste(dim,(0,190))
            if DRA: im.alpha_composite(dra_next(),(0,960))
            im.alpha_composite(fixo); im.alpha_composite(layers[k])
            enc.stdin.write(im.convert('RGB').tobytes())
        aud.append(('c',dur,t)); t+=dur
enc.stdin.close(); enc.wait()
# áudio: trechos da notícia + silêncio nos comentários; trilha por baixo
parts=[];fl=[]
for i,x in enumerate(aud):
    if x[0]=='n': fl.append(f"[0:a]atrim={x[1]}:{x[2]},asetpts=PTS-STARTPTS[a{i}]")
    else: fl.append(f"anullsrc=r=48000:cl=stereo,atrim=0:{x[1]}[a{i}]")
    parts.append(f"[a{i}]")
fl.append("".join(parts)+f"concat=n={len(aud)}:v=0:a=1,aresample=48000,aformat=channel_layouts=stereo[voz]")
# trilha: -24 dB sob a notícia, sobe nos comentários
vol="+".join(f"between(t,{x[2]:.2f},{x[2]+x[1]:.2f})" for x in aud if x[0]=='c')
fl.append(f"[1:a]aloop=-1:size=2e9,atrim=0:{t:.2f},volume='if({vol},0.45,0.07)':eval=frame,afade=t=out:st={t-1.5:.2f}:d=1.5[m]")
fl.append("[voz][m]amix=inputs=2:normalize=0,loudnorm=I=-14:TP=-1.5[out]")
subprocess.run(['ffmpeg','-v','error','-y','-i',SRC,'-stream_loop','-1','-i',CFG.get('TRILHA','/tmp/mvc/trilha.wav'),'-i',OUTV.replace('.mp4','_v.mp4'),
 '-filter_complex',";".join(fl),'-map','2:v','-map','[out]','-c:v','copy','-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart',OUTV],check=True)
print('ok',OUTV,t)
