from fg_common import *
COL=dict(g='green',b='blue',o='orange',p='pink',y='yellow',w='white')
def x(scene,say,rows,**k):
    s=[tuple(p.split(' ',1)) for p in say.split('|')]
    s=[('pause',t) if w=='p' else (w,t) for w,t in s]
    nat=[i for i,p in enumerate(s) if p[0] in ('n','f')] or [0]
    out=[];j=0
    for row in rows.split('/'):
        cs=row.split('|'); size={1:80,2:68}.get(len(cs),58); r=[]
        for chip in cs:
            t,sub,col=chip.split('~'); r.append(c(t,sub,COL[col],nat[min(j,len(nat)-1)],size)); j+=1
        out.append(r)
    return B(scene,s,out,**k)
def cl(say,rows,**k): return x('class',say,rows,pose='point',**k)
def intro(say,rows): return x('intro','n Salut !|'+say,rows,wave=True)
def outro(): return x('intro','e Great work! Say today’s phrases out loud once more.|n À bientôt !','À bientôt !~See you soon!~y',wave=True,expr='joy')
def q(question,hint,answer): return quiz(question,hint,answer)
