"""Build a Kobo-friendly EPUB from content/<name>.txt. Usage: build.py <name>"""
import sys,re,html,zipfile,pathlib,datetime
R=pathlib.Path(__file__).resolve().parent.parent; C=R/'content'
CSS='''body{margin:0 2%;line-height:1.35}
h1{font-size:1.45em;margin:0 0 .5em;padding-bottom:.2em;border-bottom:2px solid #000;text-align:left;line-height:1.15}
h2{font-size:1.12em;margin:1em 0 .3em;text-align:left;page-break-after:avoid}
p{margin:.45em 0;text-align:left;text-indent:0}
ul{margin:.3em 0;padding:0 0 0 1.1em}li{margin:.3em 0;text-align:left}
table{width:100%;border-collapse:collapse;margin:.3em 0}
td,th{padding:.2em .35em .2em 0;border-bottom:1px solid #888;text-align:left;vertical-align:top}
th{border-bottom:2px solid #000}
.speeds td.v{text-align:right;padding-right:0}
.steps td{border-bottom:1px solid #ccc}.steps td.n{width:1.9em;font-weight:bold}
.steps p{margin:0}.steps p.d{font-size:.86em;margin-top:.1em}
.steps tr{page-break-inside:avoid}
.note{border-left:4px solid #000;padding-left:.6em;font-size:.9em}
.nav{margin:0 0 .3em;font-size:.8em;text-align:right}
.basics{font-size:.88em}.basics td{padding-top:.1em;padding-bottom:.1em}.basics h1{margin-bottom:.2em}.basics h2{margin-top:.5em}
.map{width:78%}
.c{text-align:center}img{max-width:100%}.lic{font-size:.8em;margin-top:2em}.title{margin-top:30%;text-align:center;border:0;font-size:2em}'''
LIC='By vaisanj, licensed under CC BY 4.0 (creativecommons.org/licenses/by/4.0). Source: github.com/vaisanj/msfs2024-handbooks'
TAGS=set(); VARS={}
def head(f):
    """Header of the main file: 'tags: a, b' switches on [a] lines, 'var.x: 80' fills {{x}}."""
    TAGS.add(f)
    for l in (C/(f+'.txt')).read_text(encoding='utf-8').splitlines():
        if l.startswith('# '): break
        k,_,v=l.partition(':'); k=k.strip(); v=v.strip()
        if k=='tags': TAGS.update(x.strip() for x in v.split(','))
        elif k.startswith('var.'): VARS[k[4:]]=v
def load(f):
    o=[]
    for l in (C/f).read_text(encoding='utf-8').splitlines():
        q=re.match(r'\[([a-z0-9-]+)\] ',l)  # line for some aircraft only
        if q:
            if q[1] not in TAGS: continue
            l=l[q.end():]
        for v in re.findall(r'\{\{(\w+)\}\}',l):
            if v not in VARS: sys.exit('missing var.'+v+' in header')
            l=l.replace('{{'+v+'}}',VARS[v])
        m=re.match(r'@include (\S+)',l); o+=load(m[1]) if m else [l]
    return o
def build(name):
    head(name)
    L=load(name+'.txt'); meta={}
    while L and not L[0].startswith('# '):
        l=L.pop(0)
        if ':' in l: k,v=l.split(':',1); meta[k.strip()]=v.strip()
    pages=[]
    for l in L:
        m=re.match(r'# (.+?) \{([\w-]+)\}$',l)
        if m: pages.append([m[2],m[1],[]])
        elif l.startswith('# '): sys.exit('page without id: '+l)
        else: pages[-1][2].append(l)
    ids=[p[0] for p in pages]; assert len(ids)==len(set(ids)),'duplicate id'
    def il(s):
        s=html.escape(s,False); s=re.sub(r'\*\*(.+?)\*\*',r'<b>\1</b>',s)
        def a(m):
            if m[2] not in ids: sys.exit('broken link #'+m[2])
            return f'<a href="{m[2]}.xhtml">{m[1]}</a>'
        return re.sub(r'\[([^\]]+)\]\(#([\w-]+)\)',a,s)
    def body(lines):
        o=[];mode=None;n=0
        def close():
            nonlocal mode
            if mode=='ul':o.append('</ul>')
            if mode in('steps','speeds','table'):o.append('</table>')
            mode=None
        for l in lines+['']:
            if mode in('speeds','table') and l!='@end':
                c=[x.strip() for x in l.split(' | ')]
                if mode=='speeds':
                    assert len(c)==2,l; o.append(f'<tr><td>{il(c[0])}</td><td class="v">{il(c[1])}</td></tr>')
                else:
                    t='th' if head else 'td'; head=False; o.append('<tr>'+''.join(f'<{t}>{il(x)}</{t}>' for x in c)+'</tr>')
                continue
            if l=='@end': close(); continue
            if l.startswith('1. '):
                if mode!='steps': close(); o.append('<table class="steps">'); mode='steps'; n=0
                n+=1; a,_,d=l[3:].partition(' || ')
                o.append(f'<tr><td class="n">{n}</td><td><p>{il(a)}</p>'+(f'<p class="d">{il(d)}</p>' if d else '')+'</td></tr>'); continue
            if l.startswith('- '):
                if mode!='ul': close(); o.append('<ul>'); mode='ul'
                o.append(f'<li>{il(l[2:])}</li>'); continue
            close()
            if l in('@speeds','@table'): mode=l[1:]; head=True; o.append('<table class="speeds">' if mode=='speeds' else '<table>')
            elif l.startswith('## '): o.append(f'<h2>{il(l[3:])}</h2>')
            elif l.startswith('> '): o.append(f'<p class="note">{il(l[2:])}</p>')
            elif l.startswith('!'): o.append(f'<p class="c"><img class="map" src="{l[1:]}" alt="Cockpit layout"/></p>')
            elif l.strip(): o.append(f'<p>{il(l)}</p>')
        return '\n'.join(o)
    X=lambda t,b,extra='':f'<?xml version="1.0" encoding="utf-8"?>\n<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.1//EN" "http://www.w3.org/TR/xhtml11/DTD/xhtml11.dtd">\n<html xmlns="http://www.w3.org/1999/xhtml" xml:lang="en"><head><title>{html.escape(t)}</title><link rel="stylesheet" type="text/css" href="style.css"/></head><body>\n{b}\n</body></html>'
    F={'style.css':CSS}
    F['title.xhtml']=X(meta['title'],f'<h1 class="title">{html.escape(meta["title"])}</h1><p class="c">{html.escape(meta["subtitle"])}</p><p class="c">For simulator use only, not for real flying.</p><p class="c lic">{LIC}</p>')
    F['contents.xhtml']=X('Contents','<h1>Contents</h1><table>'+''.join(f'<tr><td><a href="{i}.xhtml">{html.escape(t)}</a></td></tr>' for i,t,_ in pages)+'</table>')
    for i,t,b in pages:
        nav=[] if i=='basics' else ['<a href="basics.xhtml">Basics</a>']
        nav.append('<a href="contents.xhtml">Contents</a>')
        F[i+'.xhtml']=X(t,f'<div class="{i}"><p class="nav">{" | ".join(nav)}</p>\n<h1>{html.escape(t)}</h1>\n'+body(b)+'</div>')
    docs=['title','contents']+ids
    nt={'title':meta['title'],'contents':'Contents',**{i:t for i,t,_ in pages}}
    imgs=sorted({l[1:] for p in pages for l in p[2] if l.startswith('!')})
    man=''.join(f'<item id="{d}" href="{d}.xhtml" media-type="application/xhtml+xml"/>' for d in docs)+''.join(f'<item id="{i.split(".")[0]}-img" href="{i}" media-type="image/png"/>' for i in imgs)
    F['content.opf']=f'''<?xml version="1.0" encoding="utf-8"?>
<package xmlns="http://www.idpf.org/2007/opf" version="2.0" unique-identifier="id"><metadata xmlns:dc="http://purl.org/dc/elements/1.1/"><dc:title>{html.escape(meta["title"])}</dc:title><dc:creator>Flight Simulator 2024 handbooks</dc:creator><dc:language>en</dc:language><dc:rights>{LIC}</dc:rights><dc:identifier id="id">{meta["id"]}</dc:identifier><dc:date>{datetime.date.today()}</dc:date></metadata>
<manifest><item id="ncx" href="toc.ncx" media-type="application/x-dtbncx+xml"/><item id="css" href="style.css" media-type="text/css"/>{man}</manifest>
<spine toc="ncx">{"".join(f'<itemref idref="{d}"/>' for d in docs)}</spine></package>'''
    F['toc.ncx']=f'''<?xml version="1.0" encoding="utf-8"?>
<ncx xmlns="http://www.daisy.org/z3986/2005/ncx/" version="2005-1"><head><meta name="dtb:uid" content="{meta["id"]}"/><meta name="dtb:depth" content="1"/></head><docTitle><text>{html.escape(meta["title"])}</text></docTitle><navMap>{"".join(f'<navPoint id="n{k}" playOrder="{k}"><navLabel><text>{html.escape(nt[d])}</text></navLabel><content src="{d}.xhtml"/></navPoint>' for k,d in enumerate(docs,1))}</navMap></ncx>'''
    out=R/'books'/(re.sub(r'[()]','',meta['title'])+'.epub')
    with zipfile.ZipFile(out,'w') as z:
        z.writestr('mimetype','application/epub+zip',zipfile.ZIP_STORED)
        z.writestr('META-INF/container.xml','<?xml version="1.0"?><container version="1.0" xmlns="urn:oasis:names:tc:opendocument:xmlns:container"><rootfiles><rootfile full-path="OEBPS/content.opf" media-type="application/oebps-package+xml"/></rootfiles></container>',zipfile.ZIP_DEFLATED)
        for k,v in F.items(): z.writestr('OEBPS/'+k,v,zipfile.ZIP_DEFLATED)
        for i in imgs: z.write(C/name/i,'OEBPS/'+i)
    print(out,len(pages),'pages')
build(sys.argv[1])
