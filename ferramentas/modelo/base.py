import json,subprocess
D='/tmp/mvc/ed/'
E=json.load(open(D+'work/edl.json'));edl=E['edl']
edl[-1]['b']=round(edl[-1]['b']+0.35,3)
json.dump(E,open(D+'work/edl.json','w'),ensure_ascii=False)
inp=[];fc=[];n=len(edl)
for i in range(1,5): inp+=['-i',D+f'raw/{i}.mov']
for k,s in enumerate(edl):
    src=int(s['src'])-1;a,b=s['a'],s['b'];d=b-a
    fc.append(f"[{src}:v]trim={a}:{b},setpts=PTS-STARTPTS,scale=1080:1920:flags=lanczos:in_range=full:out_range=tv,setsar=1,fps=30,format=yuv420p[v{k}]")
    fc.append(f"[{src}:a]atrim={a}:{b},asetpts=PTS-STARTPTS,aresample=48000,afade=t=in:d=0.012,afade=t=out:st={d-0.015:.3f}:d=0.015[a{k}]")
fc.append("".join(f"[v{k}][a{k}]" for k in range(n))+f"concat=n={n}:v=1:a=1[v][a0]")
fc.append("[a0]highpass=f=70,loudnorm=I=-14:TP=-1.0:LRA=9,aresample=48000[a]")
cmd=['ffmpeg','-v','error','-y']+inp+['-filter_complex',';'.join(fc),'-map','[v]','-map','[a]','-c:v','libx264','-preset','medium','-crf','14','-c:a','aac','-b:a','192k','-ac','1',D+'work/base.mp4']
subprocess.run(cmd,check=True)
