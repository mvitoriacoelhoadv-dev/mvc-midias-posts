"""Gera trilha própria (sem direitos autorais), única por seed.
Uso: python3 gerar_trilha.py ESTILO SEED DURACAO SAIDA.wav
Estilos: lofi, piano, corporativo, trap, bossa, cinematico
Cada trilha usada vai para musica/usadas.csv (estilo,seed,tom,bpm,data,post) — nunca repetir."""
import sys, wave, numpy as np
sr=48000
def nf(m): return 440*2**((m-69)/12)
PROGS={'menor':[[0,3,7],[-4,0,3],[3,7,10],[-2,2,5]],'maior':[[0,4,7],[-3,0,4],[5,9,12],[7,11,14]],
       'menor2':[[0,3,7],[5,8,12],[-2,2,5],[3,7,10]],'jazz':[[0,4,7,11],[2,5,9,12],[-3,0,4,7],[7,11,14,17]]}
def env(n,a,d):
    t=np.arange(n)/sr; return np.minimum(1,t/max(a,1e-3))*np.exp(-t*d)
def tone(f,n,kind,dec):
    t=np.arange(n)/sr
    if kind=='piano': w=np.sin(2*np.pi*f*t)+.45*np.sin(4*np.pi*f*t)+.2*np.sin(6*np.pi*f*t)
    elif kind=='rhodes': w=np.sin(2*np.pi*f*t+1.5*np.sin(2*np.pi*f*t)*np.exp(-t*3))
    elif kind=='pluck': w=np.sign(np.sin(2*np.pi*f*t))*.3+np.sin(2*np.pi*f*t)
    elif kind=='nylon': w=np.sin(2*np.pi*f*t)+.3*np.sin(4*np.pi*f*t)+.1*np.sin(8*np.pi*f*t)
    else: w=np.sin(2*np.pi*f*t)+.5*np.sin(2*np.pi*f*1.004*t)+.3*np.sin(2*np.pi*f*.996*t)
    return w*env(n,.004 if kind!='pad' else .6,dec)
def kick(n):
    t=np.arange(n)/sr; return np.sin(2*np.pi*(45+90*np.exp(-t*30))*t)*np.exp(-t*9)
def k808(n,f):
    t=np.arange(n)/sr; return np.tanh(2*np.sin(2*np.pi*(f+60*np.exp(-t*25))*t))*np.exp(-t*2.2)
def noise(n,d,rng,hp=True):
    x=rng.standard_normal(n)
    if hp: x=np.diff(np.r_[0,x])
    return x*np.exp(-np.arange(n)/sr*d)
def add(o,s,x,g):
    if s>=len(o): return
    e=min(len(o),s+len(x)); o[s:e]+=x[:e-s]*g
STY={'lofi':dict(bpm=(70,86),prog=['menor','jazz'],inst='rhodes',drums='lofi',swing=.12),
     'piano':dict(bpm=(60,76),prog=['menor','maior','menor2'],inst='piano',drums=None,swing=0),
     'corporativo':dict(bpm=(100,118),prog=['maior'],inst='pluck',drums='four',swing=0),
     'trap':dict(bpm=(130,150),prog=['menor','menor2'],inst='pad',drums='trap',swing=0),
     'bossa':dict(bpm=(120,136),prog=['jazz'],inst='nylon',drums='bossa',swing=0),
     'cinematico':dict(bpm=(64,80),prog=['menor2','menor'],inst='pad',drums='cine',swing=0)}
def gen(style,seed,dur):
    rng=np.random.default_rng(seed); S=STY[style]
    bpm=int(rng.integers(*S['bpm'])); key=int(rng.integers(45,57)); pk=S['prog'][rng.integers(len(S['prog']))]
    prog=[list(c) for c in PROGS[pk]]; rng.shuffle(prog[1:])
    beat=60/bpm; n=int(sr*dur); o=np.zeros(n); bar=4*beat
    nb=int(np.ceil(dur/bar))
    for b in range(nb):
        ch=[key+x for x in prog[b%4]]; s=int(b*bar*sr)
        if S['inst']=='pad':
            for m in ch: add(o,s,tone(nf(m),int((bar+.6)*sr),'pad',.4),.05)
            pat=rng.permutation(ch+[ch[0]+12])
            for k in range(8):
                add(o,s+int(k*bar/8*sr),tone(nf(pat[k%len(pat)]+12),int(.9*sr),'piano',4),.05)
        elif S['inst']=='piano':
            for k,m in enumerate(ch+[ch[0]+12,ch[1]+12]+ch[::-1][:2]):
                add(o,s+int(k*bar/6*sr),tone(nf(m+12),int(2.5*sr),'piano',1.6),.08)
            add(o,s,tone(nf(ch[0]-12),int(bar*sr),'piano',.8),.09)
        elif S['inst']=='nylon':
            for k,pos in enumerate([0,1.5,2,3,3.5]):
                for m in (ch if k%2==0 else ch[1:]): add(o,s+int(pos*beat*sr),tone(nf(m+12),int(.8*sr),'nylon',5),.05)
            add(o,s,tone(nf(ch[0]-12),int(1.2*sr),'nylon',3),.12); add(o,s+int(2*beat*sr),tone(nf(ch[0]-5),int(1.2*sr),'nylon',3),.1)
        else:
            sub=8; 
            for k in range(sub):
                m=ch[k%len(ch)]+(12 if k%4==3 else 0)
                sw=S['swing']*beat if k%2 else 0
                add(o,s+int((k*bar/sub+sw)*sr),tone(nf(m+12),int(.7*sr),S['inst'],3.5),.07)
            add(o,s,tone(nf(ch[0]-12),int(bar*sr),'pad',.6),.06)
        d=S['drums']
        if d=='lofi':
            for q in range(4):
                t0=s+int(q*beat*sr)
                if q in(0,2): add(o,t0,kick(int(.4*sr)),.5)
                else: add(o,t0,noise(int(.25*sr),18,rng),.12)
                for h in(0,.5): add(o,t0+int((h*beat+(S['swing']*beat if h else 0))*sr),noise(int(.05*sr),80,rng),.05)
        elif d=='four':
            for q in range(4):
                t0=s+int(q*beat*sr); add(o,t0,kick(int(.35*sr)),.45)
                add(o,t0+int(beat/2*sr),noise(int(.06*sr),70,rng),.06)
                if q%2: add(o,t0,noise(int(.2*sr),25,rng),.1)
        elif d=='trap':
            add(o,s,k808(int(1.6*sr),nf(ch[0]-24)),.35); add(o,s+int(2.5*beat*sr),k808(int(1.2*sr),nf(ch[0]-24)),.3)
            add(o,s+int(2*beat*sr),noise(int(.22*sr),20,rng),.16)
            for h in range(16 if rng.random()<.5 else 12):
                add(o,s+int(h*bar/16*sr),noise(int(.03*sr),120,rng),.05)
        elif d=='bossa':
            for pos in [0,1.5,2,3.5]: add(o,s+int(pos*beat*sr),kick(int(.3*sr)),.25)
            for h in range(8): add(o,s+int(h*beat/2*sr),noise(int(.04*sr),90,rng),.035)
        elif d=='cine' and b%2==0:
            add(o,s,kick(int(1.2*sr))*1.2,.4)
    for dl,g in [(.07,.3),(.13,.22),(.21,.15),(.34,.1)]:
        k=int(dl*sr); o[k:]+=o[:-k]*g
    f=np.ones(n); fi=int(.4*sr); fo=int(1.5*sr); f[:fi]=np.linspace(0,1,fi); f[-fo:]=np.linspace(1,0,fo)
    o*=f; o/=np.max(np.abs(o))*1.2
    return np.stack([o,np.roll(o,int(.011*sr))],1),bpm,key
if __name__=='__main__':
    st,seed,dur,out=sys.argv[1],int(sys.argv[2]),float(sys.argv[3]),sys.argv[4]
    a,bpm,key=gen(st,seed,dur)
    w=wave.open(out,'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(sr); w.writeframes((a*32767).astype(np.int16).tobytes()); w.close()
    print('ok',out,st,seed,'bpm',bpm,'tom',key)
