import os,subprocess,sys
os.chdir(os.path.dirname(os.path.abspath(__file__)))
C=[ # id,file,trim start,len
('s01','clips/s01b.mp4',0,6.0),('s02','clips/s02.mp4',0,7.4),('s03','clips/s03.mp4',1.0,4.17),('s04','clips/s04r.mp4',0,6.6),('s05','clips/s05.mp4',0,6.8),
('s06','clips/s06.mp4',1.5,3.65),('s07','clips/s07.mp4',0,6.4),('s08','clips/s08.mp4',0,7.2),('s09','clips/s09.mp4',0,7.9),('s10','clips/s10.mp4',0,7.95),
('s11','clips/s11r.mp4',1.4,5.0),('s12','clips/s12.mp4',1.4,5.15),('s13','clips/s13.mp4',0,12.2),('s14','clips/s14.mp4',0,9.4)]
X=0.4
st={};t=0
for i,(k,f,a,l) in enumerate(C):
    st[k]=t; t+=l-X
T=t+X
def hasaudio(f): return 'audio' in subprocess.run(['ffprobe','-v','error','-show_entries','stream=codec_type','-of','csv=p=0',f],capture_output=True,text=True).stdout
def dur(f): return float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f],capture_output=True,text=True).stdout)
# narration: idx,scene,offset
N=[(0,'s01',.8),(1,'s02',.7),(2,'s04',.9),(3,'s05',.8),(4,'s07',.9),(5,'s08',1.0),(6,'s09',.7),(7,'s10',1.0),(8,'s13',1.3),(9,'s14',.7)]
SP=eval(open('speech.txt').read()) # spoken line times inside clip (after trim)
HI={0:["वह सड़सठ साल की थीं जब उन्होंने\\Nमैसेज करना सीखा। सिर्फ़ तुम्हारे लिए।"],
1:["जब तुम छोटे थे, माँ ने तुम्हें\\Nएक-एक अक्षर सिखाया। वह कभी नहीं थकीं।"],
2:["फिर तुम बड़े हुए और दूर चले गए।\\Nऔर घर सूना हो गया।"],
3:["इसलिए हर रात वह सीखती रहीं।\\Nधीरे-धीरे। एक-एक अक्षर।"],
4:["तुम थके हुए थे।\\Nइसलिए बस एक शब्द लिखा: \"बिज़ी।\""],
5:["वह फिर भी मुस्कुराईं। और बाकी बातें वहाँ\\Nलिखीं, जहाँ तुम्हें परेशानी न हो।"],
6:["सालों बाद, घर बदलने में मदद करते हुए,\\Nतुम्हें वह डायरी मिली।","पन्ने भरे थे उन संदेशों से,\\Nजो उन्होंने कभी भेजे ही नहीं।"],
7:["\"तुम्हारा पसंदीदा सूप बनाया है। आज बर्फ़ गिरी।","तुम्हारी याद आती है, पर चिंता मत करना।\""],
8:["उन्होंने पूरी ज़िंदगी तुम्हारा इंतज़ार किया।\\Nअब उन्हें और इंतज़ार मत करवाओ।","उन्होंने तुम्हारे लिए सब कुछ किया।\\Nअब तुम्हारी बारी है। आज ही उन्हें फ़ोन करो।"],
9:["देखने के लिए धन्यवाद। अगर यह कहानी\\Nआपके दिल को छू गई,","तो लाइक, कमेंट और सब्सक्राइब ज़रूर करें।"]}
SPLIT={6:.52,7:.55,8:.47,9:.45}
HS={'s03':"देखो माँ! मैंने तुम्हारा नाम लिखा!",'s06':"बेटा, आज खाना खाया?",'s11':"मैं तुम्हें परेशान नहीं करना चाहती थी, बेटा।",'s12':"मैं बिज़ी नहीं हूँ, माँ। मैं यहीं हूँ।"}
ev=[]
for i,k,o in N:
    a=st[k]+o; d=dur(f'audio/n{i}.mp3'); L=HI[i]
    if len(L)==1: ev.append((a,a+d+.3,L[0]))
    else: m=a+d*SPLIT[i]; ev+= [(a,m,L[0]),(m,a+d+.3,L[1])]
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
Style: W,Noto Sans,44,&H38FFFFFF,&H0,&H90000000,&H0,-1,0,0,0,100,100,1,0,1,2,0,7,50,50,120,1
[Events]
Format: Layer,Start,End,Style,Name,MarginL,MarginR,MarginV,Effect,Text
"""
ass+=f"Dialogue: 0,{ts(0)},{ts(T+1)},W,,0,0,0,,@SKT-HR-Studio\n"
for a,b,x in sorted(ev): ass+=f"Dialogue: 1,{ts(a)},{ts(b)},H,,0,0,{330 if a<5 else 0},,{{\\fad(200,200)}}{x}\n"
open('subs.ass','w').write(ass)
inp=[];fc=[]
def add(*a): inp.extend(a); return sum(1 for z in inp if z=='-i')-1
for i,(k,f,a,l) in enumerate(C):
    n=add('-i',f)
    fc.append(f"[{n}:v]trim={a}:{a+l},setpts=PTS-STARTPTS,fps=24,scale=-2:1920:flags=lanczos,crop=1080:1920,unsharp=5:5:0.5:5:5:0,setsar=1,format=yuv420p[v{i}]")
prev='v0'
for i in range(1,len(C)):
    fc.append(f"[{prev}][v{i}]xfade=transition=fade:duration={X}:offset={st[C[i][0]]:.3f}[x{i}]"); prev=f'x{i}'
e=add('-loop','1','-t',f'{T:.2f}','-i','end.png'); a14=st['s14']+.8
fc.append(f"[{e}:v]format=rgba,fade=in:st={a14:.2f}:d=0.5:alpha=1[ec];[{prev}][ec]overlay=enable='gte(t,{a14:.2f})':shortest=0[o1];[o1]ass=subs.ass,fade=in:st=0:d=0.5,fade=out:st={T-.7:.2f}:d=0.7[v]")
bg=[]
def lay(n,tr,vol,at,name,extra=''):
    fc.append(f"[{n}:a]{tr}aresample=48000,aformat=channel_layouts=stereo,{extra}volume={vol}dB,adelay={int(at*1000)}:all=1[{name}]"); bg.append(name)
G={'s01':4,'s03':0,'s04':-4,'s06':0,'s07':-12,'s10':-13,'s11':0,'s12':1,'s13':-15}
for i,(k,f,a,l) in enumerate(C):
    if k in G and hasaudio(f): lay(i,f"atrim={a}:{a+l},asetpts=PTS-STARTPTS,",G[k],st[k],f"c{i}",f"afade=in:d=0.25,afade=out:st={l-.4}:d=0.4,"+("loudnorm=I=-17:TP=-2," if k in HS else ""))
S=[('pencil','s02',.3,-23,6.5),('taps','s05',1.0,-25,3),('taps','s05',4.2,-27,2),('clock','s05',0,-24,4),('clock','s05',3.6,-24,3),('sent','s06',3.4,-14,.3),('pen','s08',4.0,-20,2.4),('drawer','s09',.2,-20,1.8),('page','s09',4.2,-17,1.6),('page','s09',6.0,-19,1.6)]
for j,(s,k,o,v,l) in enumerate(S): lay(add('-i',f'sfx/{s}.wav'),f"atrim=0:{l},",v,st[k]+o,f"s{j}","lowpass=f=5000,afade=in:d=0.1,")
for j,(k,l,v) in enumerate([('s01',6.0,-15),('s04',6.6,-7),('s05',6.8,-16),('s08',7.2,-16)]):
    lay(add('-i','audio/rain.wav'),f"atrim=0:{l},asetpts=PTS-STARTPTS,",v,st[k],f"r{j}",f"afade=in:d=0.4,afade=out:st={l-.6}:d=0.6,")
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
cmd=['ffmpeg','-y','-loglevel','error']+inp+['-filter_complex',';'.join(fc),'-map','[v]','-map','[a]','-t',f'{T:.2f}','-r','24','-c:v','libx264','-preset','medium','-crf','21','-pix_fmt','yuv420p','-c:a','aac','-b:a','256k','-movflags','+faststart','final.mp4']
if 'sound' in sys.argv:  # new sound mix only, on the finished picture
    n=add('-i','final.mp4'); keep=[x for x in fc if ':v]' not in x and 'xfade' not in x and 'overlay' not in x]
    sys.exit(subprocess.call(['ffmpeg','-y','-loglevel','error']+inp+['-filter_complex',';'.join(keep),'-map',f'{n}:v','-map','[a]','-t',f'{T:.2f}','-c:v','copy','-c:a','aac','-b:a','256k','-movflags','+faststart','final-new-sound.mp4']))
if 'go' in sys.argv: sys.exit(subprocess.call(cmd))
