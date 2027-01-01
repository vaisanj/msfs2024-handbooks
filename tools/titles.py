"""Print 'name<TAB>epub file' for each book that exists."""
import re,pathlib
R=pathlib.Path(__file__).resolve().parent.parent
for p in sorted((R/'content').glob('*.txt')):
    m=re.match(r'title: *(.+)',p.read_text(encoding='utf-8'))
    if m:
        f=R/'books'/(re.sub(r'[()]','',m[1].strip())+'.epub')
        if f.exists(): print(p.stem+'\t'+f.name)
