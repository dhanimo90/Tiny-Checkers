import json,os,sys
from urllib.request import Request,urlopen
from urllib.error import HTTPError
U=os.environ["MAKEFUN_ENV_URL"]
A=[];J=[];M=[0]*1024
for s in range(32):
 r,f=s//4,(s%4)*2+(s//4)%2;a=[];j=[]
 for d,e in((1,1),(1,-1),(-1,1),(-1,-1)):
  p,q=r+d,f+e;t=p*4+q//2 if 0<=p<8 and 0<=q<8 and(p+q)%2==0 else-1;a.append(t)
  if t>=0:
   p,q=r+2*d,f+2*e;l=p*4+q//2 if 0<=p<8 and 0<=q<8 and(p+q)%2==0 else-1
   if l>=0:M[s*32+l]=t
  else:l=-1
  j.append((t,l))
 A.append(tuple(a));J.append(tuple(j))
N=tuple("abcdefgh"[(s%4)*2+(s//4)%2]+str(s//4+1)for s in range(32))
D=((),(0,1),(0,1,2,3),(2,3),(0,1,2,3))
P=[[0]*32 for _ in range(5)]
for s in range(32):
 r,f=s//4,(s%4)*2+(s//4)%2;c=3-min(abs(f-3),abs(f-4));k=3-min(abs(r-3),abs(r-4))
 P[1][s]=100+r*6+c*2+(r==0)*4;P[3][s]=100+(7-r)*6+c*2+(r==7)*4;P[2][s]=P[4][s]=300+c*2+k*2
B=bytearray(32);T={};Z=0;G=0
class X(Exception):pass
def j(s,p,h,o):
 f=0
 for d in D[p]:
  m,l=J[s][d]
  if m>=0 and l>=0 and not B[l] and B[m] and(B[m]<3)!=(p<3):
   f=1;c=B[m];B[m]=0;B[s]=0
   if p%2 and((p<3 and l>=28)or(p>2 and l<4)):o.append(tuple(h+[l]))
   else:B[l]=p;j(l,p,h+[l],o);B[l]=0
   B[s]=p;B[m]=c
 if not f and len(h)>1:o.append(tuple(h))
def g(s,c=0):
 o=[]
 for i in range(32):
  p=B[i]
  if p and(p<3)==(s==1):j(i,p,[i],o)
 if o or c:return o
 m=[]
 for i in range(32):
  p=B[i]
  if p and(p<3)==(s==1):
   for d in D[p]:
    t=A[i][d]
    if t>=0 and not B[t]:m.append((i,t))
 return m
def E(s):
 v=0
 for i,p in enumerate(B):
  if p:v+=P[p][i] if p<3 else-P[p][i]
 return v if s==1 else-v
def C(m):
 s=m[0];p=B[s];B[s]=0;c=[]
 for x,y in zip(m,m[1:]):
  if abs(x//4-y//4)==2:
   k=M[x*32+y];c.append((k,B[k]));B[k]=0
 z=m[-1];B[z]=p+1 if p%2 and((p<3 and z>=28)or(p>2 and z<4)) else p
 return p,c
def R(m,p,c):
 B[m[-1]]=0
 for k,v in c:B[k]=v
 B[m[0]]=p
def Q(a,b,s,l):
 global Z;Z+=1
 if Z>G:raise X
 v=E(s)
 if v>=b:return b
 if v>a:a=v
 if l>30:return a
 for m in g(s,1):
  p,c=C(m)
  try:v=-Q(-b,-a,3-s,l+1)
  except X:R(m,p,c);raise
  R(m,p,c)
  if v>=b:return b
  if v>a:a=v
 return a
def S(d,a,b,s,l):
 global Z;Z+=1
 if Z>G:raise X
 k=(bytes(B),s);y=T.get(k)
 if y and y[0]>=d:
  if y[2]==0:return y[1]
  if y[2]==1 and y[1]>=b:return y[1]
  if y[2]==2 and y[1]<=a:return y[1]
 m=g(s)
 if not m:return -9999+l
 if d<=0:return Q(a,b,s,l)
 m.sort(key=len,reverse=True)
 if y and y[3] in m:m.remove(y[3]);m.insert(0,y[3])
 o=a;v=-10**9;n=m[0]
 for w in m:
  p,c=C(w)
  try:r=-S(d-1,-b,-a,3-s,l+1)
  except X:R(w,p,c);raise
  R(w,p,c)
  if r>v:v,n=r,w
  if v>a:a=v
  if a>=b:break
 T[k]=(d,v,0 if v>o and v<b else(1 if v>=b else 2),n)
 return v
def K(s,L):
 global Z,G
 if len(L)==1:return L[0]
 m=g(s)
 if not m:return L[0]
 m.sort(key=len,reverse=True)
 G=10000+(24-sum(1 for p in B if p))*1000
 if len(T)>200000:T.clear()
 b=m[0];Z=0
 for d in range(2,13):
  try:
   a=-10**9
   for w in m:
    p,c=C(w)
    try:r=-S(d-1,-10**9,-a,3-s,1)
    except X:R(w,p,c);raise
    R(w,p,c)
    if r>a:a=r;b=w
   m.remove(b);m.insert(0,b)
  except X:break
 t="".join(N[x] for x in b)
 return t if t in L else L[0]
def H(p,y):
 q=Request(U+p,data=json.dumps(y).encode(),headers={"content-type":"application/json"})
 try:
  with urlopen(q) as r:return json.load(r)
 except HTTPError:return{"_":1}
while 1:
 z=H("/game",{})
 if z.get("status")=="done":break
 while z.get("status")=="your_move":
  f=z["position"].split()
  for i,ch in enumerate(f[0]):B[i]={"b":1,"B":2,"w":3,"W":4}.get(ch,0)
  s=1 if f[1]=="b" else 2;L=z["legal_moves"];v=K(s,L)
  r=H("/move",{"game":z["game"],"move":v})
  if"_"in r:
   r=H("/move",{"game":z["game"],"move":L[0]})
   if"_"in r:sys.exit("move failed")
  z=r
