"""Writes ../clips/s15.mp4: the finished map, with "Grandma's Road" appearing as if it is being written."""
import os,subprocess
from PIL import Image,ImageChops
os.chdir(os.path.dirname(os.path.abspath(__file__)))
base=Image.open('../characters/map.jpg').convert('RGB').resize((2304,4096),Image.LANCZOS)
def mul(b,o):
    w=Image.new('RGB',b.size,'white'); w.paste(o,(0,0),o.split()[3]); return ImageChops.multiply(b,w)
base=mul(base,Image.open('road.png')); text=Image.open('text.png'); x0,y0,x1,y1=text.getbbox(); done=mul(base,text)
N=112; p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','rgb24','-s','1080x1920','-r','24','-i','-','-c:v','libx264','-crf','14','-pix_fmt','yuv420p','../clips/s15.mp4'],stdin=subprocess.PIPE)
for i in range(N):
    f=min(1,max(0,(i-10)/46)); im=base
    if f: im=base.copy(); e=int(x0+(x1-x0)*f)+1; im.paste(done.crop((x0-9,y0-9,e,y1+9)),(x0-9,y0-9))
    t=i/(N-1); w=1500-380*(t*t*(3-2*t)); h=w*16/9; cx,cy=1168,2030
    p.stdin.write(im.resize((1080,1920),Image.LANCZOS,box=(cx-w/2,cy-h/2,cx+w/2,cy+h/2)).tobytes())
p.stdin.close(); p.wait()
