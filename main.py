import os,json,urllib.request as R
K=200;U=25000;TT={};H={};N=[0]
class A(Exception):pass
def q(f,r):return(r-1)*4+f//2 if 0<=f<8 and 1<=r<=8 and(f+r)%2 else -1
JT=[];ST=[];PM=[];PK=[];MD={}
for i in range(32):
 r=i//4+1;f=2*(i%4)+(r%2==0);j=[];t=[];v=3*r+(4 if 2<=f<=5 and 3<=r<=6 else 0)
 PM.append(100+v);PK.append(K+v)
 for a,c in((1,1),(1,-1),(-1,1),(-1,-1)):
  o=q(f+a,r+c);l=q(f+2*a,r+2*c)
  if o>=0:t.append((o,c))
  if o>=0 and l>=0:j.append((o,l,c));MD[(i,l)]=o
 JT.append(tuple(j));ST.append(tuple(t))
PM=tuple(PM);PK=tuple(PK)
def jp(b,i,s,p,o):
 x=0;k=abs(b[i])==2
 for t,u,dr in JT[i]:
  if(k or dr==s)and b[t]*s<0 and b[u]==0:
   x=1;w=b[:];w[u]=w[i];w[i]=0;w[t]=0
   if not k and u//4+1==(8 if s>0 else 1):o.append(p+(u,))
   else:jp(w,u,s,p+(u,),o)
 if not x and len(p)>1:o.append(p)
def gn(b,s):
 c=[]
 for i,p in enumerate(b):
  if p*s>0:jp(b,i,s,(i,),c)
 if c:return c
 m=[]
 for i,p in enumerate(b):
  if p*s>0:
   k=abs(p)==2
   for t,dr in ST[i]:
    if(k or dr==s)and b[t]==0:m.append((i,t))
 return m
def cp(m):
 for a,b in zip(m,m[1:]):
  if abs(b//4-a//4)==2:return 1
 return 0
def ap(b,m):
 b=b[:];p=b[m[0]];b[m[0]]=0;c=0
 for a,d in zip(m,m[1:]):
  o=MD.get((a,d))
  if o is not None:b[o]=0;c=1
 e=m[-1]
 if abs(p)==1 and e//4+1==(8 if p>0 else 1):p*=2
 b[e]=p;return b,c
def ev(b,s):
 v=0
 for i,p in enumerate(b):
  if p==1:v+=PM[i]
  elif p==2:v+=PK[i]
  elif p==-1:v-=PM[31-i]
  elif p==-2:v-=PK[31-i]
 return v*s
def qs(b,s,a,be,nc,ms):
 N[0]+=1
 if N[0]>U:raise A
 if nc>=40:return 0
 if not ms:return -9999
 t=ev(b,s)
 if t>=be:return be
 if t>a:a=t
 for m in ms:
  if cp(m):
   b2,c=ap(b,m);v=-qs(b2,-s,-be,-a,0,gn(b2,-s))
   if v>=be:return be
   if v>a:a=v
 return a
def od(ms,e):ms.sort(key=lambda m:(m==e[3] if e else 0,cp(m),H.get((m[0],m[-1]),0)),reverse=True)
def sc(b,s,d,a,be,nc):
 N[0]+=1
 if N[0]>U:raise A
 if nc>=40:return 0
 ms=gn(b,s)
 if not ms:return -9999-d
 if d<=0:return qs(b,s,a,be,nc,ms)
 k=(tuple(b),s,nc);e=TT.get(k)
 if e and e[0]>=d:
  if e[2]==0:return e[1]
  if e[2]==1 and e[1]>=be:return e[1]
  if e[2]==2 and e[1]<=a:return e[1]
 od(ms,e);bs=-99999;bm=ms[0];fl=2
 for j,m in enumerate(ms):
  b2,c=ap(b,m);n2=0 if c else nc+1
  if j==0:v=-sc(b2,-s,d-1,-be,-a,n2)
  else:
   v=-sc(b2,-s,d-1,-a-1,-a,n2)
   if a<v<be:v=-sc(b2,-s,d-1,-be,-a,n2)
  if v>bs:bs=v;bm=m
  if v>=be:TT[k]=(d,be,1,bm);H[(m[0],m[-1])]=H.get((m[0],m[-1]),0)+d*d;return be
  if v>a:a=v;fl=0
 TT[k]=(d,bs,fl,bm);return bs
def rs(b,s,d,b0,nc):
 ms=gn(b,s);e=TT.get((tuple(b),s,nc));od(ms,e);a=-99999;bm=b0
 for j,m in enumerate(ms):
  b2,c=ap(b,m);n2=0 if c else nc+1
  if j==0:v=-sc(b2,-s,d-1,-99999,-a,n2)
  else:
   v=-sc(b2,-s,d-1,-a-1,-a,n2)
   if a<v<99999:v=-sc(b2,-s,d-1,-99999,-a,n2)
  if v>a:a=v;bm=m
 return bm
def th(b,s,nc):
 ms=gn(b,s)
 if len(ms)==1:return ms[0]
 od(ms,None);N[0]=0;bs=ms[0];mx=16 if sum(map(bool,b))<=6 else 12
 if len(TT)>250000:TT.clear()
 for d in range(2,mx+1):
  try:bs=rs(b,s,d,bs,nc)
  except A:break
 return bs
E=os.environ['MAKEFUN_ENV_URL']
def P(p,o):
 q=R.Request(E+p,data=json.dumps(o).encode(),headers={'Content-Type':'application/json'})
 return json.load(R.urlopen(q,timeout=9))
def ps(t):
 x=t.split();b=[0]*32
 for i,c in enumerate(x[0]):b[i]={'b':1,'B':2,'w':-1,'W':-2}.get(c,0)
 return b,1 if x[1]=='b' else -1,int(x[2])
def nm(i):
 r=i//4+1;f=2*(i%4)+(r%2==0);return chr(97+f)+str(r)
while 1:
 try:g=P('/game',{})
 except Exception:break
 if g.get('status')=='done':break
 n=g['game']
 while g.get('status')=='your_move':
  b,s,nc=ps(g['position'])
  try:m=''.join(map(nm,th(b,s,nc)))
  except Exception:m=None
  lm=g.get('legal_moves') or []
  if m not in lm:m=lm[0] if lm else None
  if not m:break
  try:g=P('/move',{'game':n,'move':m})
  except Exception:
   try:P('/resign',{'game':n})
   except Exception:pass
   break
