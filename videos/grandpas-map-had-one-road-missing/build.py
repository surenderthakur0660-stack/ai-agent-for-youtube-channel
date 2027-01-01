import os,subprocess,sys
os.chdir(os.path.dirname(os.path.abspath(__file__)))
CUT,FADE=1/24,.5
K70="eq=saturation=.86:gamma=1.06:contrast=.95,colorbalance=rs=.07:gs=.02:bs=-.07:rm=.03:bm=-.03,noise=alls=7:allf=t," # faded 1970s film
C=[ # id, file, trim start, length, crop (w:h:x:y of 768x1344), colour fix, transition into it
('s01','clips/s01.mp4',0,4.3,'','eq=gamma=1.06',CUT),
('s02','clips/s02.mp4',.2,6.3,'','eq=gamma=1.15',CUT),
('s03','clips/s03.mp4',3.25,4.0,'620:1085:60:150','eq=gamma=1.15',CUT),
('s04','clips/s04.mp4',.2,7.05,'','eq=gamma=1.15',CUT),
('s05','clips/s05a.mp4',0,6.3,'','eq=gamma=1.05',FADE),
('s07','clips/s07.mp4',.3,4.85,'','eq=gamma=1.08',FADE),
('s08','clips/s08.mp4',.4,7.5,'','eq=gamma=1.1',CUT),
('s09a','clips/s09a.mp4',.5,3.75,'','eq=gamma=1.06',CUT),
('s09b','clips/s09-walter.mp4',2.9,1.9,'468:832:0:70',K70[:-1],FADE),
('s09c','clips/s09-june.mp4',2.0,2.4,'468:832:300:400',K70[:-1],CUT),
('s09d','clips/s09-walter.mp4',5.0,1.55,'468:832:0:70',K70[:-1],CUT),
('s10','clips/s10.mp4',.3,6.1,'','eq=gamma=1.1',FADE),
('s11','clips/s11.mp4',0,5.1,'','eq=gamma=1.1',CUT),
('s12','clips/s12.mp4',.2,7.75,'','eq=gamma=1.08',CUT),
('s13','clips/s13.mp4',0,7.25,'','eq=gamma=1.08',CUT),
('s14','clips/s14.mp4',0,6.35,'','eq=gamma=1.08',CUT),
('s15','clips/s15.mp4',0,4.6,'','',FADE),
('s16','clips/owner.mp4',0,7.25,'640:1120:30:90','eq=gamma=1.15',FADE)]
st={};t=0
for i,c in enumerate(C):
    if i: t-=c[6]
    st[c[0]]=t; t+=c[3]
T=t; A={c[0]:c[2] for c in C}
# spoken lines: file, from, to, scene, offset (None = in step with the lips), Hindi, where the next subtitle starts
S3='clips/s03.mp4'; TR='unused/s06-no-belt.mp4'; VO='audio/vo.mp3'
L=[(S3,1.26,2.9,'s01',2.25,["दादाजी, आप एक सड़क भूल गए।"],[]),
('clips/s02.mp4',2.3,6.06,'s02',None,["इस इलाक़े की हर सड़क\\Nमैंने बनाई है।","मैं भूला नहीं।"],[.7]),
(S3,5.66,6.82,'s03',None,["तो फिर ये खाली क्यों है?"],[]),
('clips/s04.mp4',1.06,6.84,'s04',None,["पचास साल...","और कभी किसी ने नहीं पूछा।","अपना कोट पहन लो।"],[.31,.84]),
(TR,1.86,3.34,'s05',1.0,["लाल खलिहान से बाएँ?"],[]),
(TR,5.26,6.44,'s05',3.3,["लाल खलिहान से बाएँ।"],[]),
('clips/s07.mp4',3.46,4.86,'s07',None,["ये तो बस एक पुरानी\\Nकच्ची सड़क है।"],[]),
('clips/s08.mp4',1.06,7.46,'s08',None,["मैं बाईस साल का था।","नक्शे बनाता था।","और पूरी तरह भटक गया था।"],[.3,.68]),
('clips/s09a.mp4',1.08,3.72,'s09a',None,["साइकिल वाली एक लड़की ने\\Nमुझे रास्ता बताया।"],[]),
('clips/s10.mp4',1.88,5.72,'s10',None,["ये सड़क मैंने उसके लिए\\Nबचाकर रखी थी...","जो इसके बारे में पूछेगा।"],[.62]),
('clips/s12.mp4',.78,1.96,'s12',None,["क्या उसने रास्ता\\Nसही बताया था?"],[]),
('clips/s12.mp4',4.14,7.16,'s12',None,["बिल्कुल नहीं।","मैं तीन बार लौटकर आया।"],[.45]),
('clips/s13.mp4',2.46,6.58,'s13',None,["रास्ता मुझे पता था, वॉल्टर।","मैं चाहती थी\\Nकि तुम लौटकर आओ।"],[.6]),
('clips/s14.mp4',3.88,6.02,'s14',None,["आज अपने दादा-दादी से\\Nएक सवाल पूछिए।"],[]),
('clips/s14.mp4',6.62,7.76,'s15',.75,["जवाब उन्होंने आपके लिए\\Nबचाकर रखा है।"],[]),
(VO,3.72,5.02,'s16',.7,["साथ चलने के लिए धन्यवाद।"],[]),
(VO,5.58,7.56,'s16',2.5,["लाइक, कमेंट और\\Nसब्सक्राइब करें।"],[])]
ev=[];speak=[]
for f,a,b,k,o,H,sp in L:
    x=st[k]+(a-A[k] if o is None else o); d=b-a; speak.append((x,x+d,H[0])); p=[0]+sp+[1]
    for q,h in enumerate(H): ev.append([x+d*p[q],x+d*p[q+1]+(.45 if q==len(H)-1 else 0),h])
for x,y in zip(speak,speak[1:]):
    if y[0]-x[1]<.4: print('voices close',x,y)
for x,y in zip(ev,ev[1:]): x[1]=min(x[1],y[0]) # subtitles never overlap
ts=lambda x:f"{int(x//3600)}:{int(x%3600//60):02d}:{x%60:05.2f}"
ass="""[Script Info]
PlayResX: 1080
PlayResY: 1920
WrapStyle: 2
ScaledBorderAndShadow: yes
[V4+ Styles]
Format: Name,Fontname,Fontsize,PrimaryColour,SecondaryColour,OutlineColour,BackColour,Bold,Italic,Underline,StrikeOut,ScaleX,ScaleY,Spacing,Angle,BorderStyle,Outline,Shadow,Alignment,MarginL,MarginR,MarginV,Encoding
Style: H,Noto Sans Devanagari,54,&H00FFFFFF,&H0,&H00101010,&H80000000,-1,0,0,0,100,100,0,0,1,4,2,2,60,60,470,1
Style: E,Caveat,232,&H00FFFFFF,&H0,&H0016263A,&HA0000000,-1,0,0,0,100,100,0,0,1,9,4,8,40,40,215,1
Style: W,Noto Sans,44,&H38FFFFFF,&H0,&H90000000,&H0,-1,0,0,0,100,100,1,0,1,2,0,7,50,50,120,1
[Events]
Format: Layer,Start,End,Style,Name,MarginL,MarginR,MarginV,Effect,Text
"""
ass+=f"Dialogue: 0,{ts(0)},{ts(T+1)},W,,0,0,0,,@SKT-HR-Studio\n"
ass+=f"Dialogue: 2,{ts(0)},{ts(4.15)},E,,0,0,0,,{{\\frz2\\fad(0,200)}}One road\\Nis missing\n"
ass+=f"Dialogue: 2,{ts(st['s09b']+.3)},{ts(st['s09c'])},E,,0,0,0,,{{\\an7\\pos(48,185)\\fs165\\fad(200,0)}}1974\n"
for a,b,x in ev: ass+=f"Dialogue: 1,{ts(a)},{ts(b)},H,,0,0,0,,{{\\fad(150,150)}}{x}\n"
open('subs.ass','w').write(ass)
inp=[];fc=[]
def add(*a): inp.extend(a); return sum(1 for z in inp if z=='-i')-1
for i,(k,f,a,l,cr,co,x) in enumerate(C):
    n=add('-i',f)
    fc.append(f"[{n}:v]trim={a}:{a+l},setpts=PTS-STARTPTS,tpad=stop_mode=clone:stop_duration=0.5,trim=0:{l},fps=24,"+(f"crop={cr}," if cr else "")+f"scale=1080:1920:flags=lanczos:force_original_aspect_ratio=increase,crop=1080:1920,"+("" if k=='s15' else "unsharp=5:5:0.5:5:5:0,")+(co+"," if co else "")+f"setsar=1,format=yuv420p,settb=AVTB[v{i}]")
prev='v0'
for i in range(1,len(C)):
    fc.append(f"[{prev}][v{i}]xfade=transition=fade:duration={C[i][6]:.4f}:offset={st[C[i][0]]:.4f}[x{i}]"); prev=f'x{i}'
e=add('-loop','1','-t',f'{T:.2f}','-i','end.png'); a15=st['s16']+3.5
fc.append(f"[{e}:v]format=rgba,fade=in:st={a15:.2f}:d=0.5:alpha=1[ec];[{prev}][ec]overlay=enable='gte(t,{a15:.2f})':shortest=0[o1];[o1]ass=subs.ass,fade=out:st={T-.6:.2f}:d=0.6[v]")
bg=[];vo=[]
def lay(to,n,tr,vol,at,name,extra=''):
    fc.append(f"[{n}:a]{tr}aresample=48000,aformat=channel_layouts=stereo,{extra}volume={vol}dB,adelay={int(at*1000)}:all=1[{name}]"); to.append(name)
for j,((f,a,b,k,o,H,sp),(x,y,_)) in enumerate(zip(L,speak)):
    p0,p1=(.12,.2) if f in(TR,VO) else (.3,.35); p0=min(p0,a)
    lay(vo,add('-i',f),f"atrim={a-p0}:{b+p1},asetpts=PTS-STARTPTS,",0,x-p0,f"v{j}v",f"afade=in:d=0.08,afade=out:st={b-a+p0+p1-.18:.2f}:d=0.18,"+("highpass=f=110,afftdn=nf=-38," if f==TR else "")+"loudnorm=I=-17:TP=-2,")
# her giggle and his laugh, recorded in the clip
lay(bg,add('-i','clips/s14.mp4'),"atrim=0:3.5,asetpts=PTS-STARTPTS,",-3,st['s14'],"gig","afade=out:st=3.2:d=0.3,")
# small sounds: name, scene, offset, peak level in dBFS (the voices peak near -2), length
S=[('truck','s05',0,-27,5.8),('birds','s07',0,-32,9.4),('steps','s08',.3,-29,6.9),('birds','s09b',.2,-27,5.4),('bell','s09c',.35,-25,.9),('birds','s10',.3,-34,9.4),('pencil','s11',.3,-27,4.4),('birds','s12',0,-34,20),('pencil','s15',2.1,-27,1.0),('birds','s16',.3,-33,6.5)]
def peak(s): return float(subprocess.run(f"ffmpeg -i sfx/{s}.wav -af lowpass=f=5000,volumedetect -f null -",shell=True,capture_output=True,text=True).stderr.split('max_volume: ')[1].split()[0])
PK={s:peak(s) for s in {x[0] for x in S}}
for j,(s,k,o,v,l) in enumerate(S): lay(bg,add('-stream_loop','3','-i',f'sfx/{s}.wav'),f"atrim=0:{l},asetpts=PTS-STARTPTS,",v-PK[s],st[k]+o,f"s{j}",f"lowpass=f=5000,afade=in:d=0.2,afade=out:st={max(l-.5,.1):.2f}:d=0.5,")
fc.append("".join(f"[{b}]" for b in vo)+f"amix=inputs={len(vo)}:normalize=0,apad=whole_dur={T:.2f},asplit=2[nm][nk]")
fc.append("".join(f"[{b}]" for b in bg)+f"amix=inputs={len(bg)}:normalize=0,apad=whole_dur={T:.2f}[bg]")
m=add('-i','audio/music.mp3')
fc.append(f"[{m}:a]aresample=48000,aformat=channel_layouts=stereo,apad=whole_dur={T:.2f},atrim=0:{T:.2f},volume=0.42[mu];[mu][nk]sidechaincompress=threshold=0.03:ratio=3.5:attack=120:release=800[md]")
fc.append(f"[nm][bg][md]amix=inputs=3:normalize=0,atrim=0:{T:.2f},loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000,afade=out:st={T-1.2:.2f}:d=1.2[a]")
print('total',round(T,2),{k:round(v,1) for k,v in st.items()})
out=['-t',f'{T:.2f}','-r','24','-c:v','libx264','-preset','fast','-crf','20','-pix_fmt','yuv420p','-c:a','aac','-b:a','256k','-movflags','+faststart','final.mp4']
cmd=['ffmpeg','-y','-loglevel','error']+inp+['-filter_complex',';'.join(fc),'-map','[v]','-map','[a]']+out
if 'go' in sys.argv: sys.exit(subprocess.call(cmd))
