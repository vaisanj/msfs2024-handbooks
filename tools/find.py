import re,sys
L=open(sys.argv[1],encoding='utf-8').read().split('\n')
for a in sys.argv[2:]:
    lo,hi=map(int,a.split('-'))
    for i in range(lo-1,min(hi,len(L))): 
        t=re.sub(r'(\. ){3,}','.. ',L[i]); t=re.sub(r'\s+',' ',t)
        if t.strip(): print(i+1,t)
