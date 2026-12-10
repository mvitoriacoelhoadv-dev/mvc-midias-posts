import json,wave,numpy as np
D='/tmp/mvc/ed/'
PRE,POST=0.06,0.09
def gaps(i):
    w=wave.open(D+f'raw/{i}.wav');a=np.frombuffer(w.readframes(w.getnframes()),np.int16).astype(float)/32768;sr=16000
    hop=160;db=20*np.log10(np.array([np.sqrt((a[k:k+320]**2).mean()+1e-12) for k in range(0,len(a)-320,hop)]))
    act=db>np.percentile(db,8)+9;G=[];k=0;n=len(act)
    while k<n:
        if not act[k]:
            j=k
            while j<n and not act[j]: j+=1
            if (j-k)*.01>=0.18: G.append((k*.01,j*.01))
            k=j
        else:k+=1
    return G,len(a)/sr
def keep(i,t0,t1):
    G,dur=gaps(i);t1=min(t1,dur);segs=[];cur=t0
    for g0,g1 in G:
        if g1<=t0 or g0>=t1: continue
        a=max(g0,t0);b=min(g1,t1)
        if a+POST>cur: 
            if a>cur: segs.append((cur,min(a+POST,t1)))
        cur=max(cur,b-PRE)
    if cur<t1: segs.append((cur,t1))
    return [(i,round(a,3),round(b,3)) for a,b in segs if b-a>0.25]
edl=[]
edl+= [('hook',)+s[1:] for s in keep(3,2.04,5.60)]   # gancho
for i in (1,2,3,4): edl+=[(str(i),)+s[1:] for s in keep(i,0,99)]
# map words
words=[];t=0;out=[]
for tk,a,b in edl:
    src='3' if tk=='hook' else tk
    W=json.load(open(D+f'raw/{src}.json'))
    for x in W:
        m=(x['s']+x['e'])/2
        if a<=m<b: words.append({'w':x['w'],'s':round(t+max(x['s'],a)-a,3),'e':round(t+min(x['e'],b)-a,3),'take':tk})
    out.append({'take':tk,'src':src,'a':a,'b':b,'t':round(t,3)});t+=b-a
json.dump({'edl':out,'words':words,'dur':round(t,3)},open(D+'work/edl.json','w'),ensure_ascii=False,indent=0)
for o in out: print(o)
print('DUR',round(t,2))
