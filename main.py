import os,json
from urllib.request import Request,urlopen
R=[s>>2 for s in range(32)]
F=[2*(s&3)+(R[s]&1) for s in range(32)]
N=[chr(97+F[s])+chr(49+R[s]) for s in range(32)]
P=[100+3*R[i]+(0,1,2,2,2,2,1,0)[F[i]]+(4 if R[i]==0 else 0)for i in range(32)]
K=[200+max(0,int(6-abs(F[i]-3.5)-abs(R[i]-3.5)))for i in range(32)]
D=((1,-1),(1,1),(-1,-1),(-1,1))
def nb(s,d,e):
 r,f=R[s],F[s];x,y=r+d,f+e
 return x*4+(y-(x&1))//2 if 0<=x<8 and 0<=y<8 and(x+y)%2==0 else-1
S=[tuple(t for d,e in D if(t:=nb(s,d,e))>=0)for s in range(32)]
J=[tuple((u,v)for d,e in D if(v:=nb(s,d,e))>=0 and(u:=nb(v,d,e))>=0)for s in range(32)]
def jp(b,s,p,d,pa,ta,o):
 k=abs(p)==2
 for t,v in J[s]:
  if b[v]*d<0 and b[t]==0 and(k or(R[t]-R[s])*d>0):
   w=b[v];b[s]=0;b[v]=0;b[t]=p
   if not k and R[t]==7*(d>0):o.append((pa+(t,),ta+(v,)))
   else:
    n=len(o);jp(b,t,p,d,pa+(t,),ta+(v,),o)
    if len(o)==n:o.append((pa+(t,),ta+(v,)))
   b[s]=p;b[v]=w;b[t]=0
def gn(b,d,c=0):
 o=[]
 for s,p in enumerate(b):
  if p*d>0:jp(b,s,p,d,(s,),(),o)
 if o or c:return o
 m=[]
 for s,p in enumerate(b):
  if p*d>0:
   k=abs(p)==2
   for t in S[s]:
    if b[t]==0 and(k or(R[t]-R[s])*d>0):m.append(((s,t),()))
 return m
def ap(b,m,d):
 p=b[m[0][0]];b[m[0][0]]=0
 for o in m[1]:b[o]=0
 if abs(p)==1 and R[m[0][-1]]==7*(d>0):p=2*d
 b[m[0][-1]]=p
def ev(b,d):
 s=0;f=0
 for i,p in enumerate(b):
  if p==1:s+=P[i];f+=100
  elif p==2:s+=K[i];f+=200
  elif p==-1:s-=P[31-i];f+=100
  elif p==-2:s-=K[i];f+=200
 return (s+s*(2400-f)//4800)*d
G=0;U=25000;T={};H={}
class A(Exception):pass
def qs(b,d,a,e,y,n):
 global G
 G+=1
 if G>U:raise A
 if n>=40:return 0
 v=ev(b,d)
 if v>=e:return e
 if v>a:a=v
 if y>20:return a
 m=gn(b,d)
 if not m:return-10000+y
 for w in m:
  if not w[1]:continue
  c=b[:];ap(c,w,d);v=-qs(c,-d,-e,-a,y+1,0 if w[1] else n+1)
  if v>a:
   a=v
   if a>=e:break
 return a
def sr(b,d,p,a,e,y,n):
 global G
 G+=1
 if G>U:raise A
 if n>=40:return 0
 k=(tuple(b),d);g=T.get(k);t=None
 if g and g[0]>=p:
  if g[2]==0:return g[1]
  if g[2]==1 and g[1]>=e:return g[1]
  if g[2]==2 and g[1]<=a:return g[1]
  t=g[3]
 m=gn(b,d)
 if not m:return-10000+y
 if p<=0:return qs(b,d,a,e,y,n)
 z=[]
 for w in m:
  s=0
  if t is not None and w==t:s+=10000
  for o in w[1]:s+=abs(b[o])*200
  if abs(b[w[0][0]])==1 and R[w[0][-1]]==7*(d>0):s+=60
  s+=H.get((w[0][0],w[0][-1],d),0);z.append((-s,w))
 z.sort()
 v=-100000;f=None;a0=a
 for _,w in z:
  c=b[:];ap(c,w,d);u=-sr(c,-d,p-1,-e,-a,y+1,0 if w[1] else n+1)
  if u>v:v=u;f=w
  if v>a:
   a=v
   if a>=e:
    h=(w[0][0],w[0][-1],d);H[h]=H.get(h,0)+p*p;break
 if len(T)>300000:T.clear()
 T[k]=(p,v,2 if v<=a0 else(1 if v>=e else 0),f)
 return v
def bm(b,d,L,c):
 if len(L)==1:return L[0]
 global G
 G=0;w=L[0];n=sum(1 for p in b if p);x=16 if n<=6 else 12;r={m:0 for m in L};q=2
 while q<=x:
  try:
   a=-100000;f=None;L.sort(key=lambda m:-r[m])
   for m in L:
    z=b[:];ap(z,m,d);s=-sr(z,-d,q-1,-100000,-a,1,0 if m[1] else c+1);r[m]=s
    if s>a:a=s;f=m
   if f is not None:w=f
  except A:break
  q+=1
 return w
def ms(m):return ''.join(N[s] for s in m[0])
def ps(u,o):
 q=Request(u,json.dumps(o).encode(),{'Content-Type':'application/json'})
 with urlopen(q,timeout=30) as r:return json.loads(r.read())
def main():
 u=os.environ['MAKEFUN_ENV_URL'].rstrip('/')
 while 1:
  try:g=ps(u+'/game',{})
  except Exception:return
  if g.get('status')=='done':return
  while g.get('status')=='your_move':
   L=g.get('legal_moves') or []
   try:
    z=g['position'].split()
    b=[(0,1,2,-1,-2)['.bBwW'.index(c)]for c in z[0]];d=1 if z[1]=='b' else-1
    y={ms(m):m for m in gn(b,d)}
    c=[y[s] for s in L if s in y]
    if not c and L:m=L[0]
    else:m=ms(bm(b,d,c,int(z[2])))
   except Exception:
    m=L[0] if L else None
    if m is None:break
   try:g=ps(u+'/move',{'game':g['game'],'move':m})
   except Exception:
    try:g=ps(u+'/move',{'game':g['game'],'move':L[0]})
    except Exception:
     try:ps(u+'/resign',{'game':g['game']})
     except Exception:pass
     break
main()
