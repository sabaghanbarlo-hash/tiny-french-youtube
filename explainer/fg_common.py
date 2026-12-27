import json,os,subprocess
LANG='fr'; HOST='Marinette'
NARRATOR='en-US-AvaMultilingualNeural'; NATIVE='fr-FR-DeniseNeural'; FRIEND_VOICE='fr-FR-HenriNeural'
def c(t,s='',col='white',at=0,size=76): return dict(t=t,s=s,c=col,at=at,size=size)
def B(scene,say,rows,**k): return dict(scene=scene,say=say,rows=rows,**k)
def e(x): return ('e',x)
def n(x): return ('n',x)
def quiz(q,hint,ans):
    return B('class',[e(q),('pause','4'),n(ans)],[[c(hint,'Your turn!')],[c(ans,'','green',2,80)]],expr='thinking')
def dialogue(lid):
    path=os.path.abspath(os.environ.get('SITE','site')+'/data/course-lessons.js')
    js="import(process.argv[1]).then(m=>console.log(JSON.stringify(m.courseLessons.find(l=>l.id==process.argv[2]).dialogue.filter(d=>d.fr))))"
    d=json.loads(subprocess.run(['node','-e',js,path,lid],capture_output=True,text=True,check=True).stdout)
    out=[B('street',[e('Now listen to it in a real conversation.')],[[c('Real conversation','','yellow',0,90)]],friend='Adrien')]
    for i in range(0,len(d),2):
        g=d[i:i+2]
        out.append(B('street',[('n' if x['who']=='Marinette' else 'f',x['fr']) for x in g],[[c(x['fr'],x['en'],'green' if x['who']=='Marinette' else 'blue',j,52)] for j,x in enumerate(g)],friend='Adrien'))
    return out
