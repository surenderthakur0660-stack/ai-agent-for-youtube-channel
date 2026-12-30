import os,subprocess,sys
os.chdir(os.path.dirname(os.path.abspath(__file__)))
C=[ # id,file,trim start,len
('s01','clips/s01.mp4',0,6.5),('s02','clips/s02.mp4',0,5.16),('s03','clips/s03.mp4',.9,6.0),('s04','clips/s04.mp4',.8,5.2),('s05','clips/s05.mp4',0,5.6),
('s06','clips/s06a.mp4',0,5.2),('s07','clips/s07.mp4',0,6.5),('s08','clips/s08b.mp4',0,5.14),('s09','clips/s09.mp4',0,6.5),('s10','clips/s10.mp4',0,6.5),
('s11','clips/s11.mp4',0,7.25),('s12','clips/s12.mp4',1.0,6.95),('s13','clips/s13b.mp4',0,5.14),('s14a','clips/s14a.mp4',0,6.1),('s14b','clips/s14b.mp4',0,6.25),
('s15','clips/owner.mp4',0,9.4)]
X=0.4
st={};t=0
for i,(k,f,a,l) in enumerate(C):
    st[k]=t; t+=l-X
T=t+X
def hasaudio(f): return 'audio' in subprocess.run(['ffprobe','-v','error','-show_entries','stream=codec_type','-of','csv=p=0',f],capture_output=True,text=True).stdout
def dur(f): return float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f],capture_output=True,text=True).stdout)
# narration: idx,scene,offset
N=[(0,'s01',.3),(1,'s02',1.2),(2,'s04',.7),(3,'s05',.8),(4,'s06',.7),(5,'s07',1.0),(6,'s08',1.0),(7,'s09',.9),(8,'s10',.9),(9,'s11',1.2),(10,'s14a',.35),(11,'s15',.8)]
SP=eval(open('speech.txt').read()) # spoken line times inside clip (after trim)
HI={0:["वह अकेली रहती थीं। पर हर न्यू ईयर की रात,\\Nवह दो गिलास सजाती थीं।"],
1:["एक अपने लिए।\\Nऔर एक तुम्हारे लिए।"],
2:["तुम हमेशा बारह बजे से पहले सो जाते थे।\\Nवह कभी नहीं सोती थीं।"],
3:["फिर तुम बड़े हो गए।\\Nऔर वह रात दोस्तों की हो गई।"],
4:["वह घड़ी देखतीं। फिर फ़ोन।\\Nकि शायद तुम्हारा फ़ोन आ जाए।"],
5:["तुम हर बार फ़ोन करना चाहते थे।\\Nऔर हर बार कहते थे, कल।"],
6:["और हर साल,\\Nएक गिलास भरा ही रह जाता।"],
7:["फिर इस साल, किसी ने तुम्हें एक गिलास दिया।\\Nऔर तुम्हें वह दूसरा गिलास याद आ गया।"],
8:["तो तुम घर चल पड़े।\\Nतीन घंटे, बर्फ़ के बीच।"],
9:["इंतज़ार करते-करते उनकी आँख लग गई थी।\\Nऔर तुम्हारा गिलास अब भी वहीं था।"],
10:["तुमने कभी एक वादा माँगा था।\\Nउन्होंने तीस साल निभाया।","अब तुम्हारी बारी है।\\Nउनका गिलास भरा मत रहने दो।","घर जाओ। या उन्हें फ़ोन करो।\\Nवह अब भी जाग रही हैं।"],
11:["देखने के लिए धन्यवाद। अगर यह कहानी\\Nआपके दिल को छू गई,","तो लाइक, कमेंट और सब्सक्राइब ज़रूर करें।"]}
SPLIT={10:[.37,.69],11:[.45]}
HS={'s03':"हर साल, माँ। बस आप और मैं।\\Nवादा?",'s12':"मैं बारह बजने का इंतज़ार नहीं कर रही थी, बेटा।\\Nमैं तुम्हारा इंतज़ार कर रही थी।",'s13':"मैं घर आ गया, माँ।\\Nमाफ़ करना, मुझे देर हो गई।"}
ev=[]
for i,k,o in N:
    a=st[k]+o; d=dur(f'audio/n{i}.mp3'); L=HI[i]
    p=[0]+SPLIT.get(i,[])+[1]
    for q,x in enumerate(L): ev.append((a+d*p[q],a+d*p[q+1]+(.3 if q==len(L)-1 else 0),x))
for k,v in HS.items(): a,b=SP[k]; ev.append((st[k]+a,st[k]+b+.4,v))
ts=lambda x:f"{int(x//3600)}:{int(x%3600//60):02d}:{x%60:05.2f}"
ass="""[Script Info]
PlayResX: 1080
PlayResY: 1920
WrapStyle: 2
ScaledBorderAndShadow: yes
[V4+ Styles]
Format: Name,Fontname,Fontsize,PrimaryColour,SecondaryColour,OutlineColour,BackColour,Bold,Italic,Underline,StrikeOut,ScaleX,ScaleY,Spacing,Angle,BorderStyle,Outline,Shadow,Alignment,MarginL,MarginR,MarginV,Encoding
Style: H,Noto Sans Devanagari,52,&H00FFFFFF,&H0,&H00101010,&H80000000,-1,0,0,0,100,100,0,0,1,4,2,2,60,60,470,1
Style: E,Noto Sans,82,&H00FFFFFF,&H0,&H00101010,&H90000000,-1,0,0,0,100,100,0,0,1,6,3,8,60,60,250,1
Style: W,Noto Sans,44,&H38FFFFFF,&H0,&H90000000,&H0,-1,0,0,0,100,100,1,0,1,2,0,7,50,50,120,1
[Events]
Format: Layer,Start,End,Style,Name,MarginL,MarginR,MarginV,Effect,Text
"""
ass+=f"Dialogue: 0,{ts(0)},{ts(T+1)},W,,0,0,0,,@SKT-HR-Studio\n"
ass+=f"Dialogue: 2,{ts(0)},{ts(5.3)},E,,0,0,0,,{{\\fad(0,300)}}She lived alone.\\NBut every New Year's Eve,\\Nshe set out {{\\c&H4FC8FF&}}TWO{{\\c&HFFFFFF&}} glasses.\n"
for a,b,x in sorted(ev): ass+=f"Dialogue: 1,{ts(a)},{ts(b)},H,,0,0,0,,{{\\fad(200,200)}}{x}\n"
open('subs.ass','w').write(ass)
inp=[];fc=[]
def add(*a): inp.extend(a); return sum(1 for z in inp if z=='-i')-1
for i,(k,f,a,l) in enumerate(C):
    n=add('-i',f)
    fc.append(f"[{n}:v]trim={a}:{a+l},setpts=PTS-STARTPTS,tpad=stop_mode=clone:stop_duration=0.5,trim=0:{l},fps=24,scale=-2:1920:flags=lanczos,crop=1080:1920,unsharp=5:5:0.5:5:5:0,setsar=1,format=yuv420p[v{i}]")
prev='v0'
for i in range(1,len(C)):
    fc.append(f"[{prev}][v{i}]xfade=transition=fade:duration={X}:offset={st[C[i][0]]:.3f}[x{i}]"); prev=f'x{i}'
e=add('-loop','1','-t',f'{T:.2f}','-i','end.png'); a14=st['s15']+.8
fc.append(f"[{e}:v]format=rgba,fade=in:st={a14:.2f}:d=0.5:alpha=1[ec];[{prev}][ec]overlay=enable='gte(t,{a14:.2f})':shortest=0[o1];[o1]ass=subs.ass,fade=out:st={T-.7:.2f}:d=0.7[v]")
bg=[]
def lay(n,tr,vol,at,name,extra=''):
    fc.append(f"[{n}:a]{tr}aresample=48000,aformat=channel_layouts=stereo,{extra}volume={vol}dB,adelay={int(at*1000)}:all=1[{name}]"); bg.append(name)
G={'s03':0,'s12':0,'s13':0} # only the spoken lines use the clips' own sound
for i,(k,f,a,l) in enumerate(C):
    if k in G and hasaudio(f): lay(i,f"atrim={a}:{a+l},asetpts=PTS-STARTPTS,",G[k],st[k],f"c{i}",f"afade=in:d=0.25,afade=out:st={l-.25}:d=0.25,"+("loudnorm=I=-17:TP=-2," if k in HS else ""))
# small sounds: name, scene, offset, peak level in dBFS (the voices peak near -2), length
S=[('flame',k,0,-31,l) for k,f,a,l in C if k in('s01','s02','s03','s04','s06','s08','s11','s12','s13','s14a','s14b')]
S+=[('clink','s02',3.3,-24,1.1),('party','s05',0,-25,5.6),('clock','s06',.2,-25,4),('party','s07',0,-26,6.5),('buzz','s07',1.2,-23,1.2),('clock','s08',.4,-26,4),
('party','s09',0,-29,6.5),('wind','s10',0,-28,6.5),('snow','s10',.2,-24,5.8),('door','s11',.1,-26,2.6),('clink','s14a',2.9,-24,1.1),('fire','s14a',5.0,-26,6.6)]
def peak(s): return float(subprocess.run(f"ffmpeg -i sfx/{s}.wav -af lowpass=f=5000,volumedetect -f null -",shell=True,capture_output=True,text=True).stderr.split('max_volume: ')[1].split()[0])
PK={s:peak(s) for s in {x[0] for x in S}}
for j,(s,k,o,v,l) in enumerate(S): lay(add('-stream_loop','1','-i',f'sfx/{s}.wav'),f"atrim=0:{l},asetpts=PTS-STARTPTS,",v-PK[s],st[k]+o,f"s{j}","lowpass=f=5000,afade=in:d=%s,afade=out:st=%.2f:d=%s,"%((.01,max(l-.5,0),.5) if s in('clink','buzz') else (.4,l-.7,.7)))
nar=[]
for i,k,o in N:
    n=add('-i',f'audio/n{i}.mp3'); fc.append(f"[{n}:a]aresample=48000,aformat=channel_layouts=stereo,volume=1dB,adelay={int((st[k]+o)*1000)}:all=1[n{i}]"); nar.append(f"[n{i}]")
fc.append("".join(nar)+f"amix=inputs={len(nar)}:normalize=0,apad=whole_dur={T:.2f},asplit=2[nm][nk]")
m=add('-i','audio/music.mp3')
fc.append("".join(f"[{b}]" for b in bg)+f"amix=inputs={len(bg)}:normalize=0,apad=whole_dur={T:.2f}[bg]")
# music dips for the on-camera lines, too
dip="+".join(f"between(t,{st[k]+SP[k][0]-.3:.2f},{st[k]+SP[k][1]+.3:.2f})" for k in HS)
fc.append(f"[{m}:a]aresample=48000,aformat=channel_layouts=stereo,apad=whole_dur={T:.2f},atrim=0:{T:.2f},volume='if({dip},0.32,0.5)':eval=frame[mu];[mu][nk]sidechaincompress=threshold=0.03:ratio=3:attack=80:release=700[md]")
fc.append(f"[nm][bg][md]amix=inputs=3:normalize=0,atrim=0:{T:.2f},loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000,afade=out:st={T-1:.2f}:d=1[a]")
print('total',round(T,2),{k:round(v,1) for k,v in st.items()})
cmd=['ffmpeg','-y','-loglevel','error']+inp+['-filter_complex',';'.join(fc),'-map','[v]','-map','[a]','-t',f'{T:.2f}','-r','24','-c:v','libx264','-preset','fast','-crf','21','-pix_fmt','yuv420p','-c:a','aac','-b:a','256k','-movflags','+faststart','final.mp4']
if 'sound' in sys.argv:  # new sound mix only, on the finished picture
    n=add('-i','final.mp4'); keep=[x for x in fc if ':v]' not in x and 'xfade' not in x and 'overlay' not in x]
    sys.exit(subprocess.call(['ffmpeg','-y','-loglevel','error']+inp+['-filter_complex',';'.join(keep),'-map',f'{n}:v','-map','[a]','-t',f'{T:.2f}','-c:v','copy','-c:a','aac','-b:a','256k','-movflags','+faststart','final-new-sound.mp4']))
if 'go' in sys.argv: sys.exit(subprocess.call(cmd))
