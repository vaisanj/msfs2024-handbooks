"""Build and check books. Usage: check.py <name> [<name> ...]. Prints PASS or the problems for each."""
import sys,subprocess,pathlib,re,zipfile
import xml.etree.ElementTree as E
import pymupdf
R=pathlib.Path(__file__).resolve().parent.parent
NEED=['basics','start1','takeoff','landing','shutdown','yoke','check','sources']
bad=0
for n in sys.argv[1:]:
    P=[]; r=subprocess.run([sys.executable,str(R/'tools/build.py'),n],capture_output=True,text=True)
    if r.returncode: print('FAIL',n,'build:',(r.stderr.strip().splitlines() or ['?'])[-1]); bad+=1; continue
    f=re.match(r'(.+\.epub) \d+ pages',r.stdout.strip().splitlines()[-1])[1]
    z=zipfile.ZipFile(f); names=z.namelist(); T=''
    for x in names:
        if x.endswith(('.xhtml','.opf','.ncx')):
            s=z.read(x).decode(); T+=s
            try: E.fromstring(re.sub(r'<!DOCTYPE[^>]+>','',s))
            except E.ParseError as e: P.append(f'{x}: {e}')
    for p in NEED:
        if f'OEBPS/{p}.xhtml' not in names: P.append('missing page {'+p+'}')
    if '{{' in T or re.search(r'>\[[a-z0-9-]+\] ',T): P.append('unfilled variable or tag')
    d=pymupdf.open(f); d.layout(width=430,height=540,fontsize=15)
    t=z.read('OEBPS/basics.xhtml').decode(); rows=t.count('<tr>')
    pg=[p.get_text() for p in d]; a=[i for i,x in enumerate(pg) if re.search(r'^Basics\s*$',x,re.M) and re.search(r'^Limits\s*$',x,re.M)]
    w=re.findall(r'[\w./]+',re.sub(r'<[^>]+>',' ',t))[-3:]
    if not a or not all(x in pg[a[0]] for x in w): P.append(f'Basics does not fit one screen ({rows} rows): shorten it')
    if not (R/'sources/facts'/(n+'.md')).exists() and n not in('c172','c208','sf50','cj4'): P.append('no sources/facts/'+n+'.md')
    print('FAIL' if P else 'PASS',n,d.page_count,'screens','; '.join(P)); bad+=bool(P)
sys.exit(bad>0)
