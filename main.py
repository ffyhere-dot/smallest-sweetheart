import json,glob,os,re
I=os.getenv('MAKEFUN_INPUT_DIR')or'/input';O=os.getenv('MAKEFUN_OUTPUT_DIR')or'/output'
f=glob.glob(I+'/*.in')[0]
d=json.load(open(f,'rb'))
g=d['message']
w=lambda s:re.findall(r'\w+',s)
n=lambda s:[x for x in w(s)if x!='I'and x[0].isupper()]
m={x.lower()for x in w(g)if x[2:]}
r=[];l=''
for t in d['history']:
 if t[0]=='u':
  u=t[6:]
  if any(x[2:]and x.lower()in m for x in w(u)):r+=n(u)
 else:l=t[11:]
M='happy yay sad sorry tired rest anxious breathe angry vent excited thrilling lonely company bored game'.split()
s=' '.join([d['name'],M[M.index(d['mood'])+1]]+[*dict.fromkeys(r)]+['again'])
if w(s.lower())==w(l.lower()):s+=' again'
e=[]
for y in n(g):
 if e and len(e[-1])+len(y)<100:e[-1]+=' '+y
 else:e+=[y]
open(O+'/'+f[len(I)+1:-2]+'out','w').write(json.dumps({'reply':s,'remember':e}))
