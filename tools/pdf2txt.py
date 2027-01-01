import sys,fitz
for p in sys.argv[1:]:
    d=fitz.open(p); n=0
    with open(p[:-4]+'.txt','w',encoding='utf-8') as f:
        for i,pg in enumerate(d):
            t=pg.get_text(sort=True); n+=len(t); f.write(f'\n##### PAGE {i+1}\n{t}')
    print(p,d.page_count,'pages',n,'chars')
