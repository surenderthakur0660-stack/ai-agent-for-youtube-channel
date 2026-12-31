import subprocess,sys
P=sys.argv[1]
def dur(f): return float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f],capture_output=True,text=True).stdout)
X=.4; G="&H5CD0FF&"
# clips: file, trim start, output length, speed | N: line, clip index, offset, [subs], [splits]
# S: file, clip, offset, peak dB, length | T: clip, from, to, style, text
CFG=dict(
f=dict(wm='@SKT-HR-Studio',music='f/music.mp3',mv=.5,end=(9,4.6),
 C=[('f/s0.mp4',0,6.5,1),('f/s1.mp4',0,4.4,1),('f/s2.mp4',0,4.9,1),('f/s3.mp4',0,5.0,1),('f/s4.mp4',0,4.6,1),('f/s5.mp4',0,5.0,1),('f/s6.mp4',5.2,4.9,1),('f/s7.mp4',5.3,6.2,1),('f/s8.mp4',0,6.4,1),('f/s9.mp4',0,10.6,1)],
 N=[(0,0,.3,["2026 के बस पाँच मिनट बचे हैं।","यह दुआ उनके लिए है,\\Nजिन्हें कोई याद नहीं करता।"],[.45]),(1,1,.6,["वह नर्स, जो नए साल की घड़ी\\Nअस्पताल के गलियारे से सुनेगी।"],[]),(2,2,.5,["वह ट्रक ड्राइवर, जो फ़ोन की स्क्रीन को\\Nप्यार भेज रहा है।"],[]),
  (3,3,.5,["वह पिता, जिसकी नौकरी चली गई,\\Nफिर भी उसने पार्टी की टोपियाँ बनाईं।"],[]),(4,4,.5,["वह लड़की, जो नए शहर में\\Nअकेले खाना खा रही है।"],[]),(5,5,.5,["और वह दादाजी, जिन्होंने क़सम खाई थी\\Nकि इस बार जागते रहेंगे।"],[]),
  (6,6,.7,["आपने इस साल जितना सँभाला,\\Nउतना किसी ने देखा भी नहीं।"],[]),(7,7,.9,["इसलिए आपको बदलने की ज़रूरत नहीं।\\Nआप जैसे हैं, वैसे ही यहाँ तक आए हैं।"],[]),(8,8,1.2,["नया साल मुबारक हो।\\Nहमारे परिवार से, आपके परिवार को।"],[]),
  (9,9,.6,["यहाँ होने के लिए धन्यवाद। कोई याद आया हो,\\Nतो उन्हें यह वीडियो भेजिए।","लाइक, कमेंट और सब्सक्राइब कीजिए।\\Nचलिए, 2027 साथ बिताते हैं।"],[.48])],
 L=[],
 S=[('sfx/clock.wav',0,.1,-24,4),('sfx/clock.wav',1,.1,-25,4),('f/s3.mp4',3,0,-24,5),('f/s5.mp4',5,0,-24,5),('f/s7.mp4@5.3',7,0,-25,6.2),('sfx/fire.wav',8,.4,-17,6.5),('sfx/cheer.wav',8,2.2,-23,2.9),('sfx/shimmer.wav',8,1.1,-22,1.8)],
 T=[(0,.1,6.1,'E',"{\\fs150\\c%s}5 MINUTES{\\c&HFFFFFF&\\fs96}\\Nleft in 2026"%G),(8,1.2,6.2,'E',"{\\fs104}Happy New Year\\N{\\fs190\\c%s}2027"%G)]),
u=dict(wm='@SKT-HR-Studio',music='u/music.mp3',mv=.45,end=(6,3.2),
 C=[('u/s0.mp4',0,6.3,1),('u/s1.mp4',0,4.6,1),('u/s2.mp4',0,4.95,1),('u/s3.mp4',0,4.95,1),('u/s4.mp4',0,4.8,1),('u/s5.mp4',0,6.4,1),('u/s6.mp4',0,9.0,1)],
 N=[(0,0,.3,["प्यारे अमेरिका।","पाँच मिनट में, यहाँ UAE में\\N2027 शुरू हो जाएगा।"],[.24]),(1,1,.6,["न्यूयॉर्क, तुम्हारे पास\\Nअब भी नौ घंटे बाक़ी हैं।"],[]),(2,2,.5,["तो उसे फ़ोन करो,\\Nजिससे तुम बच रहे थे।"],[]),(3,3,.5,["वह धन्यवाद कह दो,\\Nजो दिल में रखा था।"],[]),
  (4,4,.6,["और ख़ुद को माफ़ कर दो,\\Nबस किसी एक बात के लिए।"],[]),(5,5,.8,["पहले हम चलते हैं।\\Nतुम्हारे लिए रोशनी जलती रहेगी।"],[]),(6,6,.5,["UAE से, नया साल मुबारक हो।\\Nबताइए, आप कहाँ से देख रहे हैं?","लाइक और सब्सक्राइब कीजिए।\\N2027 में मिलते हैं।"],[.54])],
 L=[],
 S=[('sfx/waves.wav',0,0,-28,6.3),('u/s3.mp4',3,0,-25,4.9),('sfx/fire.wav',5,.4,-17,6.2),('sfx/cheer.wav',5,1.8,-22,2.9)],
 T=[(0,.1,5.9,'E',"{\\fs150\\c%s}11:55 PM{\\c&HFFFFFF&\\fs84}\\Nin the UAE"%G),(1,.5,4.3,'E',"{\\fs150\\c%s}2:55 PM{\\c&HFFFFFF&\\fs84}\\Nin New York"%G),(5,1.4,6.1,'E',"{\\fs104}Happy New Year\\N{\\fs190\\c%s}2027"%G)]))
c=CFG[P]; C=c['C']; st=[];t=0
for f,a,l,s in C: st.append(t); t+=l-X
T=t+X
ts=lambda x:f"{int(x//3600)}:{int(x%3600//60):02d}:{x%60:05.2f}"
ass="""[Script Info]
PlayResX: 1080
PlayResY: 1920
WrapStyle: 2
ScaledBorderAndShadow: yes
[V4+ Styles]
Format: Name,Fontname,Fontsize,PrimaryColour,SecondaryColour,OutlineColour,BackColour,Bold,Italic,Underline,StrikeOut,ScaleX,ScaleY,Spacing,Angle,BorderStyle,Outline,Shadow,Alignment,MarginL,MarginR,MarginV,Encoding
Style: H,Noto Sans Devanagari,82,&H00FFFFFF,&H0,&H00101010,&H80000000,-1,0,0,0,100,100,0,0,1,4,2,2,50,50,430,1
Style: B,Noto Serif Devanagari,100,&H00FFFFFF,&H0,&H00201008,&H90000000,-1,0,0,0,100,100,0,0,1,5,3,8,50,50,230,1
Style: E,Noto Serif,96,&H00FFFFFF,&H0,&H00201008,&H90000000,-1,0,0,0,100,100,0,0,1,5,3,8,50,50,240,1
Style: W,Noto Sans,40,&H38FFFFFF,&H0,&H90000000,&H0,-1,0,0,0,100,100,1,0,1,2,0,9,50,50,110,1
[Events]
Format: Layer,Start,End,Style,Name,MarginL,MarginR,MarginV,Effect,Text
"""
def D(a,b,s,x,fx='{\\fad(200,200)}'):
    global ass; x=x.replace("UAE","{\\fs60}UAE{\\fs82}") if s=="H" else x; ass+=f"Dialogue: 1,{ts(a)},{ts(b)},{s},,0,0,0,,{fx}{x}\n"
D(0,T+1,'W',c['wm'],''); talk=[]
for i,k,o,L,sp in c['N']:
    a=st[k]+o; d=dur(f'{P}/n{i}.mp3'); talk.append((a,a+d,f'n{i}')); p=[0]+sp+[1]
    for q,x in enumerate(L): D(a+d*p[q],a+d*p[q+1]+(.2 if q==len(L)-1 else 0),'H',x)
for f,a,l,k,x,y,h in c['L']: talk.append((st[k]+x,st[k]+y,f)); D(st[k]+x,st[k]+y+.2,'H',h)
for k,a,b,s,x in c['T']: D(st[k]+a,st[k]+b,s,x,'{\\fad(%d,350)}'%(0 if k==0 else 300))
open(f'{P}/subs.ass','w').write(ass)
talk.sort()
for (a,b,n),(a2,b2,n2) in zip(talk,talk[1:]): print(f'{n} {a:.2f}-{b:.2f} gap {a2-b:.2f}', '' if a2-b>.3 else '<<<')
print(talk[-1],'total',round(T,2))
inp=[];fc=[]
def add(*a): inp.extend(a); return sum(1 for z in inp if z=='-i')-1
for i,(f,a,l,s) in enumerate(C):
    n=add('-i',f); slow=f",setpts=(PTS-STARTPTS)/{s},minterpolate=fps=24:mi_mode=blend" if s!=1 else ",setpts=PTS-STARTPTS"
    fc.append(f"[{n}:v]trim={a}:{a+l*s}{slow},tpad=stop_mode=clone:stop_duration=0.5,trim=0:{l},fps=24,scale=-2:1920:flags=lanczos,crop=1080:1920,unsharp=5:5:0.4:5:5:0,setsar=1,format=yuv420p,settb=1/24[v{i}]")
pv='v0'
for i in range(1,len(C)): fc.append(f"[{pv}][v{i}]xfade=transition=fade:duration={X}:offset={st[i]:.3f}[x{i}]"); pv=f'x{i}'
if c['end']:
    k,o=c['end']; a=st[k]+o; e=add('-loop','1','-framerate','24','-t',f'{T:.2f}','-i','end.png')
    fc.append(f"[{e}:v]format=rgba,fade=in:st={a:.2f}:d=0.4:alpha=1[ec];[{pv}][ec]overlay=enable='gte(t,{a:.2f})'[o1]"); pv='o1'
fc.append(f"[{pv}]ass={P}/subs.ass,fade=out:st={T-.6:.2f}:d=0.6[v]")
bg=[];vo=[]
def peak(f,a,l): return float(subprocess.run(['ffmpeg','-ss',str(a),'-t',str(l),'-i',f,'-af','volumedetect','-f','null','-'],capture_output=True,text=True).stderr.split('max_volume: ')[1].split()[0])
for j,(f,k,o,v,l) in enumerate(c['S']):
    f,_,a=f.partition('@'); a=float(a or 0); n=add('-i',f)
    l=min(l,dur(f)-a)
    fc.append(f"[{n}:a]atrim={a}:{a+l},asetpts=PTS-STARTPTS,aresample=48000,aformat=channel_layouts=stereo,afade=in:d=0.1,afade=out:st={l-.6}:d=0.6,volume={v-peak(f,a,l)}dB,adelay={int((st[k]+o)*1000)}:all=1[s{j}]"); bg.append(f"[s{j}]")
for i,k,o,_,_ in c['N']:
    n=add('-i',f'{P}/n{i}.mp3'); fc.append(f"[{n}:a]aresample=48000,aformat=channel_layouts=stereo,adelay={int((st[k]+o)*1000)}:all=1[n{i}]"); vo.append(f"[n{i}]")
for f,a,l,k,x,y,_ in c['L']:
    n=add('-i',f); g=peak('k/n1.mp3',0,5)-peak(f,a,l)
    fc.append(f"[{n}:a]atrim={a}:{a+l},asetpts=PTS-STARTPTS,aresample=48000,aformat=channel_layouts=stereo,afade=in:d=0.1,afade=out:st={l-.3}:d=0.3,volume={g}dB,adelay={int(st[k]*1000)}:all=1[l0]"); vo.append('[l0]')
fc.append("".join(vo)+f"amix=inputs={len(vo)}:normalize=0,apad=whole_dur={T:.2f},asplit=2[nm][nk]")
fc.append("".join(bg)+f"amix=inputs={len(bg)}:normalize=0,apad=whole_dur={T:.2f}[bg]")
m=add('-i',c['music'])
fc.append(f"[{m}:a]aresample=48000,aformat=channel_layouts=stereo,apad=whole_dur={T:.2f},atrim=0:{T:.2f},loudnorm=I=-20:TP=-3,aresample=48000,volume={c['mv']*2}[mu];[mu][nk]sidechaincompress=threshold=0.03:ratio=4:attack=80:release=600[md]")
fc.append(f"[nm][bg][md]amix=inputs=3:normalize=0,atrim=0:{T:.2f},loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000,afade=out:st={T-.8:.2f}:d=0.8[a]")
sys.exit(subprocess.call(['ffmpeg','-y','-loglevel','error']+inp+['-filter_complex',';'.join(fc),'-map','[v]','-map','[a]','-t',f'{T:.2f}','-r','24','-c:v','libx264','-preset','veryfast','-crf','19','-pix_fmt','yuv420p','-c:a','aac','-b:a','256k','-movflags','+faststart',f'{P}/final.mp4']))
