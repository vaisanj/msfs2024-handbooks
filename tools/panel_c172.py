# Simplified own drawing of the cockpit layout with numbered controls
from PIL import Image,ImageDraw,ImageFont
W,H=1000,1010; im=Image.new('L',(W,H),255); d=ImageDraw.Draw(im)
f=lambda s,b=True:ImageFont.truetype('C:/Windows/Fonts/'+('arialbd.ttf' if b else 'arial.ttf'),s)
def rr(b,fill=235,w=3,r=10): d.rounded_rectangle(b,r,fill=fill,outline=0,width=w)
def tx(x,y,s,sz=24,fill=0): d.text((x,y),s,font=f(sz,False),fill=fill,anchor='mm')
def num(x,y,n): d.ellipse((x-23,y-23,x+23,y+23),fill=0); d.text((x,y),str(n),font=f(28),fill=255,anchor='mm')
rr((10,20,990,640),r=40); rr((395,640,640,1000))
rr((185,50,440,330),255); tx(312,120,'PFD',34)
rr((455,50,520,330),215)
rr((535,50,800,330),255); tx(667,120,'MFD',34)
for x in(470,560,650): d.ellipse((x-40,355,x+40,435),fill=255,outline=0,width=3)
rr((35,70,160,140),255); rr((35,165,90,255),255); rr((105,165,160,255),255)
rr((35,350,390,440),255)
for k in range(6): d.line((140+k*40,372,140+k*40,418),fill=0,width=6)
d.ellipse((35,500,115,580),fill=255,outline=0,width=3)
rr((135,470,410,600),255)
for y in(495,535,575):
    for x in range(160,400,26):
        if abs(x-272)>34 or y!=535: d.ellipse((x-7,y-7,x+7,y+7),fill=120)
rr((190,610,320,660),200)
d.ellipse((437,517,463,543),fill=255,outline=0,width=3)
d.ellipse((485,500,555,570),fill=40); d.ellipse((585,500,655,570),fill=150,outline=0,width=3)
rr((735,480,800,600),255); rr((420,670,455,810),150); 
d.ellipse((560,870,610,920),fill=255,outline=0,width=3); rr((425,930,600,970),150)
for x,y,n in((97,105,1),(62,210,2),(132,210,3),(85,395,4),(75,540,5),(272,535,6),(255,636,7),(312,200,8),(487,200,9),(667,200,10),(560,395,11),(520,535,12),(620,535,13),(767,540,14),(450,480,15),(500,740,16),(585,895,17),(512,950,18)): num(x,y,n)
im.save('content/c172/panel.png',optimize=True)
