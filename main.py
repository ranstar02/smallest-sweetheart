import json,os,re
W=lambda s:re.findall(r'[^\W_]+',s)
M={'happy':'yay','sad':'sorry','tired':'rest','anxious':'breathe','angry':'vent','excited':'woohoo','lonely':'company','bored':'game'}
def N(s):
 e=[]
 for w in W(s):
  if w!='I' and w[0].isupper() and w not in e:e.append(w)
 return e
for f in os.listdir('/input'):
 if f[-3:]!='.in':continue
 d=json.load(open('/input/'+f))
 n=d['name'];g=d['message']
 s={w.lower() for w in W(g) if len(w)>=3}
 r=[]
 for x in d['history']:
  if x[:6]=='user: ' and any(len(w)>=3 and w.lower() in s for w in W(x[6:])):
   for w in N(x[6:]):
    if w not in r:r.append(w)
 t=n+', '+M[d['mood']]+'! '+(' '.join(r)+'?' if r else 'here for you')
 c=[x[11:] for x in d['history'] if x[:11]=='companion: ']
 if c and [w.lower() for w in W(t)]==[w.lower() for w in W(c[-1])]:t+=' truly'
 json.dump({'reply':t,'remember':N(g)[:10]},open('/output/'+f[:-3]+'.out','w'))
