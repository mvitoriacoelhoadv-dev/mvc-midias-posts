"""Reels mudo com frase + música própria.
Uso: python3 reels_mudo.py TAKE.mov INICIO SAIDA.mp4 "branco1|branco2" "dourado1|dourado2" "branco3|branco4" "dourado3|dourado4"
Quadro 1 (0-3.5s): branco ; quadro 2 (3.5-7s): branco+dourado ; quadro 3 (7-12s): fechamento + logo."""
import sys, subprocess
sys.path.insert(0,'/home/user/mvc-midias-posts/ferramentas/modelos_post')
from gen import *
W,H=1080,1920
SP='/tmp/mvc/'
import os
TRILHA=os.environ.get('TRILHA',SP+'takes3011/trilha.wav')
def grad():
    g=np.zeros((H,W,4),np.uint8); g[...,:3]=(12,8,7); a=np.zeros(H)
    a[700:1100]=np.linspace(0,235,400); a[1100:]=235; g[...,3]=a[:,None].astype(np.uint8); return Image.fromarray(g,'RGBA')
def ov(lw,lg,logo_on=False,y0=1230):
    im=Image.new('RGBA',(W,H),(0,0,0,0)); im.alpha_composite(grad())
    f1=play('Bold',74); f2=play('SemiBold Italic',66,it=True); y=y0
    for l in lw: shadow_text(im,(0,y),l,f1,WHITE,center_w=W); y+=92
    y+=14
    for l in lg:
        g=gold_text(l,f2); im.alpha_composite(g,((W-g.width)//2,y)); y+=84
    if logo_on: L=logo(330,GOLD); im.alpha_composite(L,((W-L.width)//2,H-L.height-150))
    return im
take,ini,out=sys.argv[1],float(sys.argv[2]),sys.argv[3]
w1,g1,w2,g2=[x.split('|') for x in sys.argv[4:8]]
base=out[:-4]
ov(w1,[]).save(base+'_o1.png'); ov(w1,g1).save(base+'_o2.png'); ov(w2,g2,True,1120).save(base+'_o3.png')
fc=("[0:v]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,setpts=1.2*PTS,trim=0:12,setpts=PTS-STARTPTS,fps=30[v];"
    "[v][1:v]overlay=0:0:enable='lt(t,3.5)'[a];[a][2:v]overlay=0:0:enable='between(t,3.5,7)'[b];[b][3:v]overlay=0:0:enable='gte(t,7)',fade=t=in:st=0:d=0.4[vo];"
    "[4:a]atrim=0:12,afade=t=in:d=0.8,afade=t=out:st=10.5:d=1.5,loudnorm=I=-16:TP=-1.5[ao]")
subprocess.run(['ffmpeg','-v','error','-y','-ss',str(ini),'-i',take,'-i',base+'_o1.png','-i',base+'_o2.png','-i',base+'_o3.png','-i',TRILHA,
  '-filter_complex',fc,'-map','[vo]','-map','[ao]','-t','12','-c:v','libx264','-crf','20','-preset','medium','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-movflags','+faststart',out],check=True)
print('ok',out)
