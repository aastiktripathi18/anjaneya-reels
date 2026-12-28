import sys; sys.argv=['x','n']
exec(open('karna.py').read().split("if __name__ == '__main__':")[0])
s,c=new(); cam(c,540,1240,1.55); kuru(c,1.2,1); dim(c,.25,.02,.05,.25)
c.save(); c.identity_matrix(); glow(c,560,520,820,'#FFB04A',.55); c.restore()
rath(c,850,1640,1.15,1,1)
put(c,250,karna_n,1.0,ex(brow=-1,mouth='sad',tears=1,look=(.3,-.2)),dict(armR=-1.0),s=1.55,y=1790)
o=arr(s)
o=cv2.multiply(o,VIG,scale=1/255); o[...,3]=255
def tx(o,t,sz,x,y,fill,stroke,sw,rot=0):
    im=Image.new('RGBA',(1300,int(sz*1.7)),(0,0,0,0)); ImageDraw.Draw(im).text((650,sz*.85),t,font=F(sz),fill=fill,anchor='mm',stroke_width=sw,stroke_fill=stroke)
    if rot: im=im.rotate(rot,expand=True,resample=Image.BICUBIC)
    return at(o,to_bgra(im),x,y)
o=np.ascontiguousarray(o)
o=tx(o,'AAKHRI',190,1370,170,(255,255,255,255),(30,8,20,255),22)
o=tx(o,'5 MINUTE',222,1370,385,(255,214,60,255),(150,16,24,255),24)
im=Image.new('RGBA',(640,220),(0,0,0,0)); d=ImageDraw.Draw(im); d.rounded_rectangle((10,10,630,210),radius=95,fill=(24,8,16,245),outline=(236,60,56,255),width=12); d.text((320,112),'0:05',font=F(170),fill=(255,96,84,255),anchor='mm'); o=at(o,to_bgra(im),1370,925)
cv2.imwrite('/home/claude/anjaneya-reels/out/karna-long-thumb.jpg',cv2.resize(o[...,:3],(1280,720),interpolation=cv2.INTER_AREA),[1,92])
