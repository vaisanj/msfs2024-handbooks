import sys,os,shutil,hashlib,pathlib
src,tsv,allow=sys.argv[1:4]; D='D:/Flight Simulator/'
h=lambda p:hashlib.sha256(open(p,'rb').read()).hexdigest()
n=new=0
T=dict(l.rstrip('\n').split('\t') for l in open(tsv,encoding='utf8'))
for f in sorted(os.listdir(src)):
    k=f[:-5]; t=D+T[k]; s=os.path.join(src,f)
    if not(os.path.exists(t) and h(t)==h(s)): shutil.copyfile(s,t); new+=1
    assert h(t)==h(s),t; n+=1
print('verified on Kobo',n,'copied',new,'| files in folder',len(os.listdir(D)),'| size KB',sum(x.stat().st_size for x in pathlib.Path(D).iterdir())//1024)
