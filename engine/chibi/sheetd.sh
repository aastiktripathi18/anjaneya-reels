n=$1; python3 build.py $n || exit 1; rm -f review/s[0-9]*.jpg; T=$(python3 -c "
import sys;sys.argv=['x','n']
exec(open('$n.py').read().split(\"if __name__ == '__main__':\")[0])
ts=[s[0] for s in SH]
assert ts==sorted(ts),[(a,b) for a,b in zip(ts,ts[1:]) if b<a]
print(','.join('%.2f'%(a+min(.62*(b-a),2.2)) for a,b in zip(ts,ts[1:]+[DUR])))"); python3 $n.py stills "$T" 2>&1 | tail -5
python3 -c "
from PIL import Image;import glob,sys
fs=sorted(glob.glob('review/s[0-9]*.jpg'),key=lambda p:float(p.split('/s')[1][:-4]));print(len(fs));a=Image.open(fs[0]);land=a.width>a.height
c,w,h=(6,360,203) if land else (12,180,320)
W=Image.new('RGB',(c*w,h*((len(fs)+c-1)//c)))
for i,f in enumerate(fs): W.paste(Image.open(f).resize((w,h)),((i%c)*w,i//c*h))
W.save('review/sheet_$n.jpg',quality=88)"
