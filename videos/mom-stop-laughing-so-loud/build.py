import os,subprocess,sys
os.chdir(os.path.dirname(os.path.abspath(__file__)))
CUT,FADE=1/24,.5
C=[ # id, file, trim start, length, crop (w:h:x:y of 768x1344), colour fix, transition into it
('s01','clips/s01.mp4',.25,4.1,'','eq=gamma=1.12',CUT),
('s02','clips/s02.mp4',.35,4.75,'','eq=gamma=1.15',CUT),
('s03','clips/s03.mp4',0,5.15,'','eq=gamma=1.1',CUT),
('s04','clips/s04.mp4',0,4.4,'','eq=gamma=1.15',FADE),
('s05','clips/s05a.mp4',0,4.9,'','',CUT),
('s06','clips/s06.mp4',0,5.1,'','',CUT),
('s07','clips/s07a.mp4',0,7.45,'','eq=gamma=1.12',CUT),
('s08','clips/s08.mp4',0,7.29,'640:1120:50:20','',CUT),
('s09','clips/s09.mp4',0,4.4,'','eq=gamma=1.15',CUT),
('s10','clips/s10.mp4',0,4.6,'','',CUT),
('s11','clips/s11.mp4',0,6.57,'','',CUT),
('s12','clips/s12.mp4',0,6.55,'','eq=gamma=1.12',CUT),
('s13','clips/s13.mp4',0,6.55,'','eq=gamma=1.12',CUT),
('s14','clips/s14.mp4',.9,4.26,'','',CUT),
('s15','clips/s15.mp4',0,4.45,'','eq=gamma=1.1',FADE),
('s16','clips/s16v.mp4',0,5.1,'','eq=gamma=1.1',CUT),
('s17','clips/s17.mp4',0,7.5,'','eq=gamma=1.1',FADE),
('s18','clips/ownera.mp4',0,9.4,'640:1120:40:110','eq=gamma=1.25',FADE)]
st={};t=0
for i,c in enumerate(C):
    if i: t-=c[6]
    st[c[0]]=t; t+=c[3]
T=t
def dur(f): return float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f],capture_output=True,text=True).stdout)
# Mom's voice: line, scene, offset
N=[('0','s03',.15),('1','s04',.75),('2','s06',.7),('3','s07',.8),('4','s09',1.1),('5','s10',.15),('6','s13',.5),('7','s15',.7),('8','s17',.6),('9','s18',.85)]
SP=eval(open('speech.txt').read()) # spoken lines on camera, seconds inside the trimmed clip
HI={'0':["वह सोलह साल की थी।","और मेरी हँसी\\Nउसकी ज़िंदगी बर्बाद कर रही थी।"],
'1':["तो मैंने तकिए में हँसना सीखा।","अपनी आस्तीन में।","बारह साल तक, मैं ओहायो की\\Nसबसे चुप माँ थी।"],
'2':["फिर उसने मुझे\\Nअपना सपना बताया।","वह अजनबियों को\\Nहँसाना चाहती थी।"],
'3':["उसका पहला शो।\\Nग्यारह लोग।","मैं पीछे बैठी,\\Nऔर वादा किया कि चुप रहूँगी।"],
'4':["सन्नाटा।\\Nएक भी हँसी नहीं।"],
'5':["मैं वह चेहरा पहचानती हूँ।","उसके जन्म के दिन से\\Nपहचानती हूँ।"],
'6':["बारह साल की हँसी\\Nएक साथ निकल पड़ी।","और फिर, पूरा कमरा\\Nहँस पड़ा।"],
'7':["बाद में उसने पूछा,\\Nयह हँसी अब तक कहाँ थी?"],
'8':["तो अगर आपका कोई अपना\\Nबहुत ज़ोर से हँसता है,\\Nतो हँसने दीजिए।","एक दिन, आप सबसे ज़्यादा\\Nवही आवाज़ सुनना चाहेंगे।"],
'9':["आप किसकी हँसी कहीं भी\\Nपहचान लेंगे? कमेंट में बताइए।","देखने के लिए धन्यवाद।","लाइक और सब्सक्राइब करें।\\Nआपकी सीट बचाकर रखूँगी।"]}
SPLIT={'0':[.33],'1':[.33,.51],'2':[.46],'3':[.5],'5':[.42],'6':[.5],'8':[.57],'9':[.46,.63]}
HS={'s02':["मम्मी! इतना ज़ोर से मत हँसो!","इसे बचाकर रखो!"],'s08':["आख़िरकार मैं माँ के घर से\\Nअलग रहने लगी!","अब मैं रहती हूँ...\\Nसड़क के उस पार।"],'s11':["हर सुबह, मेरी माँ\\Nमुझे हाथ हिलाती हैं।","दूरबीन के साथ।"],'s14':["यही हैं!","यह मेरी माँ हैं!"],'s16':["तुमने कहा था, बचाकर रखो।","तो मैंने बचाकर रखी।"]}
HSP={'s02':.74,'s08':.41,'s11':.78,'s14':.45,'s16':.63} # where the second half of a spoken line starts
ev=[];speak=[]
for i,k,o in N:
    a=st[k]+o; d=dur(f'audio/n{i}.mp3'); L=HI[i]; speak.append((a,a+d,i))
    p=[0]+SPLIT.get(i,[])+[1]
    for q,x in enumerate(L): ev.append([a+d*p[q],a+d*p[q+1]+(.35 if q==len(L)-1 else 0),x])
for k,L in HS.items():
    a,b=SP[k]; speak.append((st[k]+a,st[k]+b,k)); m=a+(b-a)*HSP[k]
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
Style: E,Inter Display Black,112,&H00FFFFFF,&H0,&H00101010,&HA0000000,0,0,0,0,100,100,-1,0,1,7,3,2,40,40,430,1
Style: W,Noto Sans,44,&H38FFFFFF,&H0,&H90000000,&H0,-1,0,0,0,100,100,1,0,1,2,0,7,50,50,120,1
[Events]
Format: Layer,Start,End,Style,Name,MarginL,MarginR,MarginV,Effect,Text
"""
ass+=f"Dialogue: 0,{ts(0)},{ts(T+1)},W,,0,0,0,,@SKT-HR-Studio\n"
ass+=f"Dialogue: 2,{ts(0)},{ts(.7)},E,,0,0,0,,MOM, STOP\\N{{\\alpha&HFF&}}LAUGHING\\NSO LOUD!\n"
ass+=f"Dialogue: 2,{ts(.7)},{ts(1.3)},E,,0,0,0,,MOM, STOP\\NLAUGHING\\N{{\\alpha&HFF&}}SO LOUD!\n"
ass+=f"Dialogue: 2,{ts(1.3)},{ts(4.0)},E,,0,0,0,,{{\\fad(0,150)}}MOM, STOP\\NLAUGHING\\N{{\\c&H3DC8FF&}}SO LOUD!\n"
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
e=add('-loop','1','-t',f'{T:.2f}','-i','end.png'); a15=st['s18']+3.9
fc.append(f"[{e}:v]format=rgba,fade=in:st={a15:.2f}:d=0.5:alpha=1[ec];[{prev}][ec]overlay=enable='gte(t,{a15:.2f})':shortest=0[o1];[o1]ass=subs.ass,fade=out:st={T-.6:.2f}:d=0.6[v]")
bg=[]
QUIET_END="volume='1+4*min(1,max(0,(t-5.62)/.1))':eval=frame," # the end of "binoculars" is almost whispered
def lay(n,tr,vol,at,name,extra=''):
    fc.append(f"[{n}:a]{tr}aresample=48000,aformat=channel_layouts=stereo,{extra}volume={vol}dB,adelay={int(at*1000)}:all=1[{name}]"); bg.append(name)
for i,c in enumerate(C): # only the lines spoken on camera use the clips' own sound
    k,f,a,l=c[:4]
    if k in SP:
        b0,b1=max(SP[k][0]-.35,0),SP[k][1]+.35
        lay(i,f"atrim={a+b0}:{a+b1},asetpts=PTS-STARTPTS,",0,st[k]+b0,f"c{i}",f"afade=in:d=0.12,afade=out:st={min(b1-b0,l-b0)-(.25 if k!='s11' else .06):.2f}:d={.25 if k!='s11' else .06},"+(QUIET_END if k=='s11' else "")+"loudnorm=I=-17:TP=-2,")
# the laughs recorded in the clips: clip, from, length, start scene, offset, gain in dB
L=[('s01',.25,4.0,'s01',0,-3),('s04',0,4.35,'s04',0,-14),('s12',0,6.5,'s12',0,-3),('s12',4.5,2.0,'s13',0,-10),('s13',2.4,4.1,'s13',2.4,-10),('s17',0,1.0,'s17',0,-9),('s17',.8,6.4,'s17',.8,-17)]
for j,(f,a,l,k,o,v) in enumerate(L):
    n=add('-i',f'clips/{f}.mp4'); lay(n,f"atrim={a}:{a+l},asetpts=PTS-STARTPTS,",v,st[k]+o,f"l{j}",f"afade=in:d=0.1,afade=out:st={l-.35:.2f}:d=0.35,")
# small sounds: name, scene, offset, peak level in dBFS (the voices peak near -2), length
S=[('popcorn','s03',0,-31,4.9),('cafe','s07',0,-33,23.5),('cough','s09',.35,-27,.73),('cafe','s10',0,-35,11),('crowd','s14',0,-29,4.2),('clap','s14',2.9,-29,3.0),('cafe','s15',0,-34,9.3)]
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
fc.append(f"[{m}:a]aresample=48000,aformat=channel_layouts=stereo,apad=whole_dur={T:.2f},atrim=0:{T:.2f},volume='if(between(t,{st['s09']-.2:.2f},{st['s10']:.2f})+between(t,{st['s12']:.2f},{st['s12']+4.1:.2f}),0.07,if({dip},0.2,0.34))':eval=frame[mu];[mu][nk]sidechaincompress=threshold=0.03:ratio=3:attack=80:release=700[md]")
fc.append(f"[nm][bg][md]amix=inputs=3:normalize=0,atrim=0:{T:.2f},loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000,afade=out:st={T-1:.2f}:d=1[a]")
print('total',round(T,2),{k:round(v,1) for k,v in st.items()})
out=['-t',f'{T:.2f}','-r','24','-c:v','libx264','-preset','fast','-crf','20','-pix_fmt','yuv420p','-c:a','aac','-b:a','256k','-movflags','+faststart','final.mp4']
cmd=['ffmpeg','-y','-loglevel','error']+inp+['-filter_complex',';'.join(fc),'-map','[v]','-map','[a]']+out
if 'go' in sys.argv: sys.exit(subprocess.call(cmd))
