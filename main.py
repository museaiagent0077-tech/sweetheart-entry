import json as j,os,glob as g,re
def W(s):return re.findall(r'[^\W_]+',s)
z='yay wonderful sorry hug rest nap breathe steady vent unfair thrilling buzzing together friend game puzzle'.split()
O=['happy','sad','tired','anxious','angry','excited','lonely','bored']
I=os.getenv('MAKEFUN_INPUT_DIR','/input');U=os.getenv('MAKEFUN_OUTPUT_DIR','/output')
p=sorted(g.glob(I+'/*.in'))[0];d=j.load(open(p))
m=W(d['message']);k={w.lower() for w in m if len(w)>2}
r=[];l=None
for h in d['history']:
 if h[:6]=='user: ':
  t=W(h[6:])
  if {x.lower() for x in t if len(x)>2}&k:r+=[x for x in t if x[0].isupper() and x!='I' and x not in r]
 elif h[:11]=='companion: ':l=[x.lower() for x in W(h[11:])]
i=O.index(d['mood'])*2;a,b=z[i],z[i+1]
s=d['name']+', '+a+(' with '+', '.join(r) if r else '')+'!'
while l and [x.lower() for x in W(s)]==l:s+=' '+b
n=[x for x in m if x[0].isupper() and x!='I']
open(U+'/'+os.path.basename(p)[:-3]+'.out','w').write(j.dumps({'reply':s,'remember':[' '.join(n)] if n else []})+'\n')
