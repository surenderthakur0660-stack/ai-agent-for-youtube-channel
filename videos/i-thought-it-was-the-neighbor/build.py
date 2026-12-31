import os,subprocess,sys
os.chdir(os.path.dirname(os.path.abspath(__file__)))
CUT,FADE=1/24,.5
C=[ # id, file, trim start, length, crop (w:h:x:y of 768x1344), colour fix, transition into it
('s01','clips/s01.mp4',0,6.3,'660:1155:54:150','eq=gamma=1.15',CUT),
('s02','clips/s02.mp4',0,7.3,'','',CUT),
('s03','clips/s03.mp4',0,5.1,'','eq=gamma=1.12',CUT),
('s04','clips/s04.mp4',0,5.1,'','',FADE),
('s05','clips/s05.mp4',1.2,4.9,'','',CUT),
('s06','clips/s06a.mp4',0,7.25,'','eq=gamma=1.3',FADE),
('s07','clips/s07.mp4',0,6.3,'','eq=gamma=1.12',CUT),
('s08','clips/s08.mp4',.9,4.25,'640:1120:90:150','',CUT),
('s09','clips/s09.mp4',1.2,6.75,'','eq=gamma=1.18',CUT),
('s10','clips/s10a.mp4',0,5.85,'714:1250:20:0','eq=gamma=1.1',CUT),
('s11','clips/s11.mp4',0,6.55,'','',FADE),
('s12','clips/s12.mp4',0,5.15,'','eq=gamma=1.3',FADE),
('s13','clips/s13.mp4',0,7.3,'','',FADE),
('s14','clips/s14.mp4',0,6.55,'','',CUT),
('s15','clips/owner.mp4',0,9.4,'600:1050:84:90','eq=gamma=1.35:saturation=1.05',FADE)]
st={};t=0
for i,c in enumerate(C):
    if i: t-=c[6]
    st[c[0]]=t; t+=c[3]
T=t
def dur(f): return float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f],capture_output=True,text=True).stdout)
# Emily's voice: line, scene, offset
N=[('0','s01',.3),('1','s02',.25),('2','s03',.3),('3','s04',.65),('4a','s06',.3),('5','s06',5.0),('6','s10',.25),('7','s11',1.55),('8','s12',.8),('9','s13',1.1),('10','s14',1.1),('11','s15',.75)]
SP=eval(open('speech.txt').read()) # spoken lines on camera, seconds inside the trimmed clip
HI={'0':["जब भी बर्फ़ गिरती है,\\Nकोई मेरी कार साफ़ कर जाता है।","और कभी अपना नाम नहीं छोड़ता।"],
'1':["मैं नर्स हूँ।\\Nसुबह छह बजे निकलती हूँ।","बाकी सारी कारें बर्फ़ में दबी हैं।\\Nमेरी बिल्कुल तैयार है।"],
'2':["बस एक सुराग?","जूतों के निशान,\\Nसड़क पर दूर जाते हुए।"],
'3':["मुझे लगा, यह मेरे पड़ोसी हैं।\\Nतो मैंने उनके लिए कुकीज़ बनाईं।"],
'4a':["तो न्यू ईयर की सुबह, मैं चार बजे उठी।\\Nऔर मैंने इंतज़ार किया।"],
'5':["और सड़क पर, बर्फ़ के बीच से,\\Nएक हरी टोपी आती दिखी।","वह टोपी मैंने बनाई थी।\\Nतब मैं दस साल की थी।"],
'6':["वे अड़सठ साल के हैं।\\Nनौ ब्लॉक दूर रहते हैं।","और वे पैदल आए, ताकि उनके ट्रक की\\Nआवाज़ से मेरी नींद न खुले।"],
'7':["मैंने पूछा,\\Nकभी बताया क्यों नहीं?","बोले, क्योंकि\\Nतुम मुझे रोक देतीं।"],
'8':["तो अगली बार जब बर्फ़ गिरी,\\Nमैं तीन बजे उठी।"],
'9':["मैंने उनका ट्रक साफ़ किया।\\Nउनके लिए कुकीज़ रखीं।","और एक पर्ची:\\Nआपकी पड़ोसन की ओर से।"],
'10':["कुछ लोग कभी “आई लव यू” नहीं कहते।\\Nवे बस जल्दी उठ जाते हैं।"],
'11':["आपके लिए कौन जल्दी उठता है?\\Nकमेंट में बताइए।","देखने के लिए धन्यवाद।","लाइक और सब्सक्राइब करें।\\Nअगली कहानी में मिलते हैं।"]}
SPLIT={'0':[.6],'1':[.44],'2':[.3],'5':[.6],'6':[.47],'7':[.45],'9':[.55],'11':[.36,.53]}
HS={'s05':["मैंने नहीं किया, बेटी।\\Nलेकिन कुकीज़ तो मैं रखूँगा।"],'s08':["पापा?"],'s09':["तुम सारा दिन अजनबियों का\\Nख़याल रखती हो।","किसी को तुम्हारा भी\\Nख़याल रखना चाहिए।"]}
ev=[];speak=[]
for i,k,o in N:
    a=st[k]+o; d=dur(f'audio/n{i}.mp3'); L=HI[i]; speak.append((a,a+d,i))
    p=[0]+SPLIT.get(i,[])+[1]
    for q,x in enumerate(L): ev.append([a+d*p[q],a+d*p[q+1]+(.35 if q==len(L)-1 else 0),x])
for k,L in HS.items():
    a,b=SP[k]; speak.append((st[k]+a,st[k]+b,k)); m=a+(b-a)*.62
    ev+= [[st[k]+a,st[k]+b+.4,L[0]]] if len(L)==1 else [[st[k]+a,st[k]+m,L[0]],[st[k]+m,st[k]+b+.4,L[1]]]
speak.sort(); ev.sort()
for x,y in zip(speak,speak[1:]):
    if y[0]-x[1]<.3: print('voices close',x,y)
for x,y in zip(ev,ev[1:]):
    x[1]=min(x[1],y[0]) # subtitles never overlap
ts=lambda x:f"{int(x//3600)}:{int(x%3600//60):02d}:{x%60:05.2f}"
ass="""[Script Info]
PlayResX: 1080
PlayResY: 1920
WrapStyle: 2
ScaledBorderAndShadow: yes
[V4+ Styles]
Format: Name,Fontname,Fontsize,PrimaryColour,SecondaryColour,OutlineColour,BackColour,Bold,Italic,Underline,StrikeOut,ScaleX,ScaleY,Spacing,Angle,BorderStyle,Outline,Shadow,Alignment,MarginL,MarginR,MarginV,Encoding
Style: H,Noto Sans Devanagari,54,&H00FFFFFF,&H0,&H00101010,&H80000000,-1,0,0,0,100,100,0,0,1,4,2,2,60,60,470,1
Style: E,Caladea,100,&H00FFFFFF,&H0,&H00201008,&HA0000000,-1,0,0,0,100,100,0,0,1,6,3,7,70,60,270,1
Style: W,Noto Sans,44,&H38FFFFFF,&H0,&H90000000,&H0,-1,0,0,0,100,100,1,0,1,2,0,7,50,50,120,1
[Events]
Format: Layer,Start,End,Style,Name,MarginL,MarginR,MarginV,Effect,Text
"""
ass+=f"Dialogue: 0,{ts(0)},{ts(T+1)},W,,0,0,0,,@SKT-HR-Studio\n"
ass+=f"Dialogue: 2,{ts(0)},{ts(3.3)},E,,0,0,0,,WHO keeps\\Ncleaning {{\\c&H5CD65C&}}my car?\n"
ass+=f"Dialogue: 2,{ts(3.3)},{ts(6.2)},E,,0,0,0,,{{\\fad(0,250)}}They never\\Nleave {{\\c&H5CD65C&}}a name.\n"
for a,b,x in ev: ass+=f"Dialogue: 1,{ts(a)},{ts(b)},H,,0,0,0,,{{\\fad(150,150)}}{x}\n"
open('subs.ass','w').write(ass)
inp=[];fc=[]
def add(*a): inp.extend(a); return sum(1 for z in inp if z=='-i')-1
for i,(k,f,a,l,cr,co,x) in enumerate(C):
    n=add('-i',f)
    fc.append(f"[{n}:v]trim={a}:{a+l},setpts=PTS-STARTPTS,tpad=stop_mode=clone:stop_duration=0.5,trim=0:{l},fps=24,"+(f"crop={cr}," if cr else "")+(co+"," if co else "")+f"scale=1080:1920:flags=lanczos:force_original_aspect_ratio=increase,crop=1080:1920,unsharp=5:5:0.5:5:5:0,setsar=1,format=yuv420p,settb=AVTB[v{i}]")
prev='v0'
for i in range(1,len(C)):
    fc.append(f"[{prev}][v{i}]xfade=transition=fade:duration={C[i][6]:.4f}:offset={st[C[i][0]]:.4f}[x{i}]"); prev=f'x{i}'
e=add('-loop','1','-t',f'{T:.2f}','-i','end.png'); a15=st['s15']+3.4
fc.append(f"[{e}:v]format=rgba,fade=in:st={a15:.2f}:d=0.5:alpha=1[ec];[{prev}][ec]overlay=enable='gte(t,{a15:.2f})':shortest=0[o1];[o1]ass=subs.ass,fade=out:st={T-.6:.2f}:d=0.6[v]")
bg=[]
def lay(n,tr,vol,at,name,extra=''):
    fc.append(f"[{n}:a]{tr}aresample=48000,aformat=channel_layouts=stereo,{extra}volume={vol}dB,adelay={int(at*1000)}:all=1[{name}]"); bg.append(name)
for i,c in enumerate(C): # only the lines spoken on camera use the clips' own sound
    k,f,a,l=c[:4]
    if k in SP:
        b0,b1=max(SP[k][0]-.35,0),SP[k][1]+.35
        lay(i,f"atrim={a+b0}:{a+b1},asetpts=PTS-STARTPTS,",0 if k!='s08' else -5,st[k]+b0,f"c{i}",f"afade=in:d=0.12,afade=out:st={b1-b0-.25:.2f}:d=0.25,"+("loudnorm=I=-17:TP=-2," if k!='s08' else ""))
# small sounds: name, scene, offset, peak level in dBFS (the voices peak near -2), length
S=[('wind','s01',0,-30,6.3),('brush','s01',.5,-27,1.7),('brush','s01',2.4,-28,1.7),('steps','s01',4.3,-28,1.9),
('wind','s02',0,-32,12),('steps','s02',1.0,-29,3.0),('birds','s04',0,-31,9.5),('plate','s04',2.6,-30,1.1),
('wind','s06',0,-31,13),('steps','s07',.4,-28,5.6),('door','s08',0,-30,1.2),('wind','s08',0,-32,14),
('birds','s11',0,-31,6.3),('wind','s12',0,-31,5),('brush','s12',.4,-27,1.7),('brush','s12',2.9,-28,1.7),
('door','s13',.1,-29,1.2),('steps','s13',1.8,-29,4.4),('birds','s13',.3,-32,12.5)]
def peak(s): return float(subprocess.run(f"ffmpeg -i sfx/{s}.wav -af lowpass=f=5000,volumedetect -f null -",shell=True,capture_output=True,text=True).stderr.split('max_volume: ')[1].split()[0])
PK={s:peak(s) for s in {x[0] for x in S}}
for j,(s,k,o,v,l) in enumerate(S): lay(add('-stream_loop','2','-i',f'sfx/{s}.wav'),f"atrim=0:{l},asetpts=PTS-STARTPTS,",v-PK[s],st[k]+o,f"s{j}",f"lowpass=f=5000,afade=in:d=0.2,afade=out:st={max(l-.6,.1):.2f}:d=0.6,")
nar=[]
for q,(i,k,o) in enumerate(N):
    n=add('-i',f'audio/n{i}.mp3'); fc.append(f"[{n}:a]aresample=48000,aformat=channel_layouts=stereo,volume=1dB,adelay={int((st[k]+o)*1000)}:all=1[n{q}]"); nar.append(f"[n{q}]")
fc.append("".join(nar)+f"amix=inputs={len(nar)}:normalize=0,apad=whole_dur={T:.2f},asplit=2[nm][nk]")
m=add('-i','audio/music.mp3')
fc.append("".join(f"[{b}]" for b in bg)+f"amix=inputs={len(bg)}:normalize=0,apad=whole_dur={T:.2f}[bg]")
dip="+".join(f"between(t,{st[k]+SP[k][0]-.3:.2f},{st[k]+SP[k][1]+.3:.2f})" for k in HS)
fc.append(f"[{m}:a]aresample=48000,aformat=channel_layouts=stereo,apad=whole_dur={T:.2f},atrim=0:{T:.2f},volume='if({dip},0.22,0.34)':eval=frame[mu];[mu][nk]sidechaincompress=threshold=0.03:ratio=3:attack=80:release=700[md]")
fc.append(f"[nm][bg][md]amix=inputs=3:normalize=0,atrim=0:{T:.2f},loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000,afade=out:st={T-1:.2f}:d=1[a]")
print('total',round(T,2),{k:round(v,1) for k,v in st.items()})
out=['-t',f'{T:.2f}','-r','24','-c:v','libx264','-preset','fast','-crf','20','-pix_fmt','yuv420p','-c:a','aac','-b:a','256k','-movflags','+faststart','final.mp4']
cmd=['ffmpeg','-y','-loglevel','error']+inp+['-filter_complex',';'.join(fc),'-map','[v]','-map','[a]']+out
if 'go' in sys.argv: sys.exit(subprocess.call(cmd))
