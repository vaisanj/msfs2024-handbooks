# Render pages with the e-book engine in PyMuPDF at the Kobo's shape
import sys,pymupdf
from PIL import Image
d=pymupdf.open(sys.argv[1]); d.layout(width=430,height=540,fontsize=15); print(d.page_count,'screens')
ims=[]
for p in d:
    x=p.get_pixmap(dpi=100); ims.append(Image.frombytes('RGB',(x.width,x.height),x.samples))
w,h=ims[0].size
for s in range(0,len(ims),12):
    g=Image.new('RGB',(w*6+50,h*2+10),'gray')
    for i,m in enumerate(ims[s:s+12]): g.paste(m,((i%6)*(w+10),(i//6)*(h+10)))
    g.save(f'{sys.argv[2]}/prev{s//12}.png')
