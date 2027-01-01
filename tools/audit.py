"""List numbers in a book (incl. shared chapters) that are not in its facts file. Usage: audit.py <name> ..."""
import sys,re,pathlib,zipfile,subprocess,html
R=pathlib.Path(__file__).resolve().parent.parent
N=lambda s:{x.replace(',','') for x in re.findall(r'\d[\d,]*(?:\.\d+)?',s)}
for n in sys.argv[1:]:
    fp=R/'sources/facts'/(n+'.md')
    if not fp.exists(): print(n,'no facts'); continue
    facts=N(fp.read_text(encoding='utf-8'))
    for inc in re.findall(r'@include (\S+)\.txt',(R/'content'/(n+'.txt')).read_text(encoding='utf-8')):
        q=R/'sources/facts'/(inc+'.md')
        if q.exists(): facts|=N(q.read_text(encoding='utf-8'))
    o=subprocess.run([sys.executable,str(R/'tools/build.py'),n],capture_output=True,text=True).stdout
    z=zipfile.ZipFile(re.match(r'(.+\.epub) ',o.strip().splitlines()[-1])[1]); out=[]
    for x in z.namelist():
        if x.endswith('.xhtml') and not re.search(r'title|contents|sources|check|g-',x):
            s=re.sub(r'<td class="n">\d+</td>',' ',z.read(x).decode())
            for row in re.split(r'</tr>|</li>|</p>',s):
                t=html.unescape(re.sub(r'<[^>]+>',' ',row)); t=re.sub(r'\s+',' ',t).strip()
                miss=[k for k in N(t) if k not in facts and (len(k)>1)]
                if miss: out.append(f'  {x[6:-6]}: {t[:110]}  -> {miss}')
    print(f'== {n}: {len(facts)} facts, {len(out)} lines with unlisted numbers'); print('\n'.join(out[:12]))
