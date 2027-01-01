import sys,re
import xml.etree.ElementTree as E
def t(n): return re.sub(r'\s+',' ',''.join(n.itertext())).strip() if n is not None else ''
r=E.parse(sys.argv[1]).getroot()
def walk(n,d=0):
    for c in n:
        if c.tag in('Group','List','Section','Checklist','Page'): print('\n'+'#'*(d+1),c.get('name') or t(c.find('Name'))or ''); walk(c,d+1)
        elif c.tag=='Item':
            a=[t(x) for x in c if t(x)]; print('- '+' | '.join(a) if a else '- ('+str(c.attrib)+')')
        else: walk(c,d)
walk(r)
