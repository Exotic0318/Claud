import os;os.chdir(os.path.dirname(os.path.abspath(__file__)))
import re,json,hashlib
D=re.search(r"D='''(.*?)'''",open('q_first.py').read(),re.S).group(1)
def parse(t,new):
    s='';r=[]
    for l in t.strip().split('\n'):
        if l[0]=='#':s=l[1:]
        else:
            p=l.split('|');r.append([s,p[0],p[1:5],p[5]])
    return r
Q=parse(D,0)+parse(open('q.txt').read(),1)+parse(open('q3.txt').read(),1)+[q+[1] for q in parse(open('q4.txt').read(),1)]
for l in (open('q5.txt').read().strip()+'\n'+open('q6.txt').read().strip()).split('\n'):
    if l[0]=='#':s=l[1:];continue
    p=l.split('|');assert len(p) in(6,7) and len(set(p[1:5]))==4,l
    Q.append([s,p[0],p[1:5],p[5],2]+p[6:])
assert len({q[1] for q in Q})==len(Q)
L={};s=''
for l in open('l.txt').read().strip().split('\n'):
    if l[0]=='#':s=l[1:];L[s]=[]
    elif l[0]=='=':L[s].append(['h',l[1:]])
    elif l[0]=='!':L[s].append(['t',l[1:]])
    elif l[0]=='@':L[s].append(['f',l[1:]])
    else:
        a=[x.strip() for x in l.split(' ~ ')];assert len(a)==3,l;L[s].append(['c',*a])
assert set(L)<= {q[0] for q in Q} and len(L)==8
def box(x,y,w,h,t,sub='',c='#2b2519',tc='#f3ecdf'):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="9" fill="{c}" stroke="#6b5c3f"/><text x="{x+w/2}" y="{y+(h/2+5 if not sub else h/2-3)}" fill="{tc}" text-anchor="middle" font-size="14" font-weight="600">{t}</text>'+(''.join(f'<text x="{x+w/2}" y="{y+h/2+15+i*15}" fill="#c9bb9d" text-anchor="middle" font-size="12">{z}</text>' for i,z in enumerate(sub.split(';'))) if sub else '')
def svg(h,b):return f'<svg viewBox="0 0 340 {h}" width="100%"><defs><marker id="m" markerWidth="7" markerHeight="7" refX="6" refY="3.5" orient="auto"><path d="M0,0L7,3.5L0,7z" fill="#d9b36c"/></marker></defs>{b}</svg>'
def ar(x1,y1,x2,y2):return f'<path d="M{x1},{y1}L{x2},{y2}" stroke="#d9b36c" stroke-width="2" marker-end="url(#m)"/>'
def T(x,y,t,c='#c9bb9d',s=12,a='middle'):return f'<text x="{x}" y="{y}" fill="{c}" font-size="{s}" text-anchor="{a}">{t}</text>'
import math
bell=lambda x:150-120*math.exp(-((x-170)/42)**2/2)
P=lambda a,b:' '.join(f'L{x},{bell(x):.1f}' for x in range(a,b+1,2))
F={
'flow':svg(180,box(2,45,88,62,'Sensory','under 4 sec')+ar(91,76,123,76)+box(126,45,88,62,'Short-term','about 30 sec')+ar(215,76,247,76)+box(250,45,88,62,'Long-term','a lifetime')+T(108,32,'attention','#e0bd78')+T(232,32,'encoding','#e0bd78')+'<path d="M294,109 C294,152 170,152 170,112" fill="none" stroke="#8fdcb0" stroke-width="2" marker-end="url(#m)"/>'+T(232,162,'retrieval','#8fdcb0')),
'levels':svg(186,box(2,6,336,50,'Structural (shallow)','How it looks: does it have 5 letters?')+box(2,66,336,50,'Phonemic (shallow)','How it sounds: what does it rhyme with?')+box(2,126,336,54,'Semantic (deep, best memory)','What it means: how do I use it?','#1c5237')),
'serial':svg(170,'<path d="M34,10V134H330" fill="none" stroke="#6b5c3f" stroke-width="2"/><path d="M42,34 C80,60 95,110 150,112 C230,114 270,90 322,20" fill="none" stroke="#d9b36c" stroke-width="3"/>'+T(76,24,'Primacy','#8fdcb0',14)+T(270,24,'Recency','#8fdcb0',14)+T(175,98,'middle recalled least')+T(46,152,'first word',a='start')+T(328,152,'last word',a='end')+f'<text x="16" y="74" fill="#c9bb9d" font-size="12" text-anchor="middle" transform="rotate(-90 16 74)">recall</text>'),
'curve':svg(180,'<path d="M40,8V140H332" fill="none" stroke="#6b5c3f" stroke-width="2"/><path d="M42,16 C50,84 72,94 120,100 C200,108 260,112 326,114" fill="none" stroke="#d9b36c" stroke-width="3"/>'+T(34,20,'100%',a='end',s=11)+T(62,38,'fast loss at first','#8fdcb0',13,'start')+T(210,94,'then it levels off','#8fdcb0',13)+T(44,158,'learning',a='start')+T(328,158,'1 month later',a='end')),
'amnesia':svg(150,box(130,45,80,46,'Injury','','#642727')+ar(126,68,20,68)+ar(214,68,320,68)+T(66,28,'Retrograde','#e0bd78',15)+T(272,28,'Anterograde','#e0bd78',15)+T(66,100,'OLD memories lost')+T(272,100,'NEW ones cannot form')+T(272,118,'(hippocampus)')),
'bell':svg(206,f'<path d="M128,150 {P(128,212)} L212,150z" fill="#5a4722"/><path d="M40,{bell(40):.1f} {P(40,300)}" fill="none" stroke="#d9b36c" stroke-width="3"/><path d="M30,150H312" stroke="#6b5c3f" stroke-width="2"/>'+''.join(T(170+k*42,168,str(100+15*k)) for k in range(-3,4))+T(170,112,'68%','#f3ecdf',16)+T(106,142,'13.5%',s=11)+T(234,142,'13.5%',s=11)+T(170,190,'Mean 100, SD 15. 95% of people are between 70 and 130.',s=12)),
'iq':'<div class="eq">IQ = <span class="fr"><span>mental age</span><span>chronological age</span></span> × 100</div>',
'stores':'<table><tr><th></th><th>Sensory</th><th>Short-term</th><th>Long-term</th></tr><tr><th>How much</th><td>very large</td><td>7 ± 2 items</td><td>unlimited</td></tr><tr><th>How long</th><td>iconic under 1 s, echoic 3 to 4 s</td><td>under 30 s</td><td>up to a lifetime</td></tr><tr><th>Study</th><td>Sperling</td><td>Miller, digit span</td><td>Ebbinghaus</td></tr></table>',
'interf':'<table><tr><th></th><th>Proactive (ileriye)</th><th>Retroactive (geriye)</th></tr><tr><th>Blocks</th><td>OLD blocks NEW</td><td>NEW blocks OLD</td></tr><tr><th>Example</th><td>You type your old password, not the new one</td><td>Your new password makes you forget the old one</td></tr></table>'}
assert {x[1] for v in L.values() for x in v if x[0]=='f'}==set(F)
H=open('template.html').read()
for a,c in {'#2b2519':'#2d2751','#6b5c3f':'#6a5c9c','#d9b36c':'#ffd27a','#c9bb9d':'#c3b8dc','#f3ecdf':'#fff4e4','#e0bd78':'#ffd27a','#8fdcb0':'#8fe3a0','#1c5237':'#22483f','#5a4722':'#51477f','#642727':'#5a2742'}.items():
    F={k:v.replace(a,c) for k,v in F.items()}
ax='<path d="M44,10V140H330" fill="none" stroke="#6a5c9c" stroke-width="2"/>'
def bars(groups,labels,key,mx,step,yl):
    o=ax;W=276/len(groups)
    for v in range(0,mx+1,step):o+=T(38,144-v/mx*124,str(v),s=11,a='end')
    for i,g in enumerate(groups):
        x=52+i*W;w=min(34,(W-16)/len(g))
        for j,v in enumerate(g):o+=f'<rect x="{x+j*(w+3):.0f}" y="{140-v/mx*124:.1f}" width="{w:.0f}" height="{v/mx*124:.1f}" fill="{["#ffd27a","#8f7fd0"][j]}"/>'
        o+=T(x+len(g)*(w+3)/2,157,labels[i],s=12)
    for j,k in enumerate(key):o+=f'<rect x="{50+j*140}" y="170" width="11" height="11" fill="{["#ffd27a","#8f7fd0"][j]}"/>'+T(67+j*140,180,k,s=12,a='start')
    return T(44,8,yl,s=11,a='start')+svg(190,o).replace('<svg ','<svg ') if 0 else svg(206,'<g transform="translate(0,16)">'+o+'</g>'+T(8,12,yl,s=12,a='start'))
nb=lambda m,sd,c:'<path d="'+''.join(('L' if x>30 else 'M')+f'{x},{140-(2600/sd)*math.exp(-((x-m)/sd)**2/2):.1f}' for x in range(30,331,2))+f'" fill="none" stroke="{c}" stroke-width="3"/>'
G={
'normal':svg(170,nb(180,26,'#ffd27a')+'<path d="M24,140H336" stroke="#6a5c9c" stroke-width="2"/>'+''.join(T(180+k*26*1.55,158,str(60+8*k)) for k in range(-3,4))),
'two':svg(176,nb(180,44,'#ffd27a')+nb(180,24,'#8fe3a0')+'<path d="M24,140H336" stroke="#6a5c9c" stroke-width="2"/>'+T(180,158,'100')+T(70,100,'Group A','#ffd27a',13)+T(262,50,'Group B','#8fe3a0',13)+T(180,173,'test score',s=11)),
'hist':svg(196,'<g transform="translate(0,14)">'+ax+''.join(T(38,144-v*10.5,str(v),s=11,a='end') for v in(0,2,4,6,8,10,12))+''.join(f'<rect x="{58+i*50}" y="{140-v*10.5}" width="48" height="{v*10.5}" fill="#ffd27a"/>' for i,v in enumerate((4,11,10,4,1)))+''.join(T(57+i*50,157,str(70+15*i),s=12) for i in range(6))+T(182,174,'IQ score',s=12)+'</g>'+T(8,12,'students',s=12,a='start')),
'scatter':svg(196,'<g transform="translate(0,14)">'+ax+''.join(f'<circle cx="{44+(x-3)*46:.0f}" cy="{140-y*6}" r="4.5" fill="#ffd27a"/>' for x,y in((4,5),(4.5,4),(5,7),(5.4,9),(5.8,8),(6.2,11),(6.6,10),(7,13),(7.4,12),(7.8,16),(8.2,15),(8.6,18),(5.1,10),(6.9,15),(8,13)))+''.join(T(44+(x-3)*46,157,str(x),s=12) for x in range(4,10))+''.join(T(38,144-y*6,str(y),s=11,a='end') for y in(0,5,10,15,20))+T(182,174,'hours of sleep',s=12)+'</g>'+T(8,12,'words recalled',s=12,a='start')),
'prime':bars([[7,2],[2,3],[3,7]],['Weather','Animals','Other'],['Story group','No story'],8,2,'people who named each type'),
'testing':bars([[78,72],[40,66]],['After 5 minutes','After 1 week'],['Reread','Self-test'],80,20,'percent remembered'),
'serialq':svg(186,'<g transform="translate(0,14)">'+ax+'<path d="M52,42 C82,58 98,112 160,114 C232,116 276,92 322,24" fill="none" stroke="#ffd27a" stroke-width="3"/>'+''.join(T(52+i*54,157,str(n),s=12) for i,n in enumerate((1,4,8,12,16,20)))+'</g>'+T(8,12,'chance of recall',s=12,a='start')+T(182,184,'place of the word in the list',s=11)),
'room':'<table><tr><th>Test room</th><th>Mean</th><th>Median</th></tr><tr><td>Room 1 (same)</td><td>17 / 20</td><td>17</td></tr><tr><td>Room 2 (new)</td><td>12 / 20</td><td>13</td></tr></table>'}
assert {q[5] for q in Q if len(q)>5}==set(G)
F.update({'q_'+k:v for k,v in G.items()})
d=lambda o:json.dumps(o,ensure_ascii=False).replace('</','<\\/')
PW=[['Proactive interference','ileriye karışma','OLD information blocks NEW information. You type your old password, not the new one.'],
['Retroactive interference','geriye karışma','NEW information blocks OLD information. Your new password makes you forget the old one.'],
['State-dependent memory','duruma bağlı bellek','You recall better in the same INTERNAL condition, such as tired or calm.'],
['Context-dependent memory','bağlama bağlı bellek','You recall better in the same SURROUNDINGS as when you learned: the room, the sounds, the smells or the people.'],
['Retrieval cue','hatırlatıcı ipucu','Anything that helps bring a memory back, such as a hint, a photo or the first words of a song.'],
['Source amnesia','kaynak unutma','You remember the information but not where you learned it.'],
['Metacognition','düşünme üzerine düşünme','Thinking about your own thinking. Knowing what you know and what you do not know.'],
['Semantic memory','anlamsal bellek','Facts and meanings. Paris is the capital of France. Your own events are episodic.'],
['Short-term memory','kısa süreli bellek','Holds about 7 plus or minus 2 items for under 30 seconds.'],
['Long-term memory','uzun süreli bellek','No known limit. Can last a lifetime.'],
['Phonological loop','sesli döngü','The part of working memory that holds words and sounds. You repeat a number in your head.'],
['Maintenance rehearsal','düz tekrar','Repeating without adding meaning. Keeps information in short-term memory for a while.'],
['Elaborative rehearsal','anlam katarak tekrar','Adding meaning and examples. Builds long-term memory.'],
['Deep processing','derin işleme','Encoding by MEANING, not by how a word looks or sounds. Gives the best memory.'],
['Association','ilişkilendirme','Linking new information to something you already know.'],
['Heuristic','zihinsel kısa yol','A fast mental shortcut that can be wrong. An algorithm is slow but certain.'],
['Availability heuristic','kolay akla gelme','You judge by what comes to mind easily, such as news stories.'],
['Representativeness heuristic','temsil edicilik','You judge by how well something matches a stereotype. Often a wrong option next to availability.'],
['Framing effect','çerçeveleme','The same fact with different wording leads to a different choice.'],
['Charles Spearman','g faktörü','One general intelligence, called g, is behind many abilities.'],
['Functional fixedness','işleve takılma','You see only the usual use of an object, such as a backpack only for carrying books.'],
['Prospective memory','ileriye dönük bellek','Remembering to do something in the future, such as packing your bag.']]
import collections
RX=re.compile(r'retrieval cue|proactive interference|retroactive interference|retroactive, then|proactive, then|state-dependent|context-dependent|source amnesia|source memory|metacognition|^semantic|short-term memory|long-term memory|phonological|maintenance rehearsal|elaborative rehearsal|deeper processing|^association$|heuristic|^availability|^representativeness$|framing|spearman|functional fixedness|prospective',re.I)
RQ=re.compile(r'best definition of a heuristic|semantic memory|short-term memory is|is using maintenance rehearsal|uses elaborative rehearsal|elaborative rehearsal different|DEEP processing|DEEPEST|algorithms and heuristics|context-dependent memory\\?|and state-dependent|phonological loop|Spearman|suggests the wording|best plan uses|coin could turn|same facts',re.I)
R2=[q[1] for q in Q if q[0][0]=='2' and q[0][:3]!='2.1' and (RX.search(q[2][0]) or RQ.search(q[1]))]
print('priority',len(R2));print('\n'.join('  '+x[:95]+' => '+next(q[2][0] for q in Q if q[1]==x)[:45] for x in R2))
def curl(o):
    if isinstance(o,str):return re.sub(r'(^|[\s(])"',lambda m:m[1]+'\u201c',o).replace('"','\u201d')
    return [curl(x) for x in o] if isinstance(o,list) else {k:curl(v) for k,v in o.items()} if isinstance(o,dict) else o
Q=curl(Q);L=curl(L);PW=curl(PW);R2=curl(R2)
H=H.replace('__PW__',d(PW)).replace('__R2__',d(R2)).replace('__Q__',d(Q)).replace('__L__',d(L)).replace('__F__',d(F))
assert '\u2014' not in H
W='../'
open(W+'index.html','w').write(H)
v=hashlib.md5(H.encode()).hexdigest()[:8]
open(W+'sw.js','w').write(f"""const C='u2-{v}',P=['./','manifest.json','icon.png'];
self.addEventListener('install',e=>e.waitUntil(caches.open(C).then(c=>c.addAll(P.map(u=>new Request(u,{{cache:'reload'}})))).then(()=>self.skipWaiting())));
self.addEventListener('activate',e=>e.waitUntil(caches.keys().then(k=>Promise.all(k.filter(x=>x.startsWith('u2-')&&x!==C).map(x=>caches.delete(x)))).then(()=>self.clients.claim())));
self.addEventListener('fetch',e=>{{const r=e.request;if(r.method!=='GET'||new URL(r.url).origin!==location.origin||!r.url.startsWith(self.registration.scope))return;
e.respondWith(caches.open(C).then(c=>c.match(r.mode==='navigate'?'./':r,{{ignoreSearch:true}})).then(h=>h||fetch(r)))}});
""")
print(len(Q),v,len(H))
