import json as j,os
from urllib import request as q
U=os.environ["MAKEFUN_ENV_URL"]
M=100000;N=8000;A=((1,-1),(1,1),(-1,-1),(-1,1))
V=" )%)!!! \"&&#%(($'++(,//+0111!!! "
K='"(+%(.+%(.1+.41++14.+1.(%+.(%+("'
C=(0xF0000000,15)
def J(s,q,g,a,b,o,t,k,c,m):
 n=0;r=q>>2;f=(q&3)*2+(r&1)
 for d in range(a,b):
  dr,df=A[d];h=r+2*dr;i=f+2*df
  if not(0<=h<8 and 0<=i<8):continue
  l=h*4+(i>>1);e=(r+dr)*4+((f+df)>>1)
  if o>>l&1 or not t>>e&1:continue
  n=1;v=k|(1<<e)
  if not g and c>>l&1:m.append(s|l<<5|1<<10|v<<11)
  else:J(s,l,g,a,b,o&~(1<<e),t&~(1<<e),v,c,m)
 if not n and k:m.append(s|q<<5|k<<11)
def G(b,w,k,s):
 u=b if s==0 else w;t=w if s==0 else b;o=b|w;y=C[s];d,e=(0,2)if s==0 else(2,4);m=[];n=[];p=u
 while p:
  l=p&-p;q=l.bit_length()-1;p^=l;g=k>>q&1;r=q>>2;f=(q&3)*2+(r&1)
  if g:J(q,q,1,0,4,o^1<<q,t,0,y,m)
  else:J(q,q,0,d,e,o^1<<q,t,0,y,m)
  a,z=(0,4)if g else(d,e)
  for h in range(a,z):
   dr,df=A[h];x=r+dr;v=f+df
   if 0<=x<8 and 0<=v<8:
    to=x*4+(v>>1)
    if not o>>to&1:n.append(q|to<<5|(1<<10 if y>>to&1 and not g else 0))
 return list(dict.fromkeys(m))if m else n
def X(b,w,k,s,v):
 f=v&31;t=v>>5&31;c=v>>11
 if s==0:b=b^1<<f|1<<t;w&=~c
 else:w=w^1<<f|1<<t;b&=~c
 k&=~c
 if k>>f&1:k=k^1<<f|1<<t
 elif v>>10&1:k|=1<<t
 return b,w,k
def E(b,w,k,s):
 a=p=0
 for m,n in((b,1),(w,-1)):
  while m:
   l=m&-m;q=l.bit_length()-1;m^=l;h=q if n>0 else 31-q
   if k>>q&1:a+=300*n;p+=(ord(K[h])-40)*n
   else:a+=100*n;p+=(ord(V[h])-33)*n
 c=(b|w).bit_count();d=a+p+a*(24-c)//96
 return d if s==0 else -d
T={};Y=[0]*256;H=[0]*2048;O=0;D=0
def R(b,w,k,s,e,a,f,p,y,g):
 global O,D
 O+=1
 if O>N:D=1;return 0
 if y>=40 or g>=400:return 0
 v=G(b,w,k,s)
 if not v:return -M+p
 if e<=0 and not v[0]>>11:return E(b,w,k,s)
 if e<0:e=0
 z=b|w<<32|k<<64|s<<96|y<<97
 t=T.get(z);u=0
 if t and t[0]>=e:
  q=t[2]+(p if t[2]<-M+200 else -p if t[2]>M-200 else 0)
  if t[1]==1 or(t[1]==2 and q>=f)or(t[1]==3 and q<=a):return q
  u=t[3]
 o=p*2;n=s*1024;d=[]
 for m in v:
  if m==u:q=1<<30
  elif m>>11:q=10000+(m>>11).bit_count()*1000
  elif m==Y[o] or m==Y[o+1]:q=100
  else:q=H[n+(m&31)*32+(m>>5&31)]
  d.append((-q,m))
 d.sort();x=a;B=-M-1;W=d[0][1];F=1
 for _,m in d:
  nb,nw,nk=X(b,w,k,s,m)
  if F:
   q=-R(nb,nw,nk,1-s,e-1,-f,-a,p+1,0 if m>>11 else y+1,g+1);F=0
  else:
   q=-R(nb,nw,nk,1-s,e-1,-a-1,-a,p+1,0 if m>>11 else y+1,g+1)
   if D:return 0
   if a<q<f:q=-R(nb,nw,nk,1-s,e-1,-f,-a,p+1,0 if m>>11 else y+1,g+1)
  if D:return 0
  if q>B:B=q;W=m
  if q>a:a=q
  if a>=f:
   if not m>>11 and not m>>10&1:
    if Y[o]!=m:Y[o+1]=Y[o];Y[o]=m
    H[n+(m&31)*32+(m>>5&31)]+=e*e+1
   break
 q=B+p if B>M-200 else B-p if B<-M+200 else B
 T[z]=(e,3 if B<=x else 2 if B>=f else 1,q,W)
 if len(T)>200000:T.clear()
 return B
def r(b,w,k,s,y,g,l):
 global O,D
 o=[]
 for x in l:
  p=[(int(x[i+1])-1)*4+(ord(x[i])-97>>1)for i in range(0,len(x),2)];c=0
  for a,b in zip(p,p[1:]):
   if abs((a>>2)-(b>>2))==2:c|=1<<((a+b)//2+((a>>2)&1))
  d=1 if not k>>p[0]&1 and(p[-1]>=28 if s==0 else p[-1]<4)else 0
  o.append((p[0]|p[-1]<<5|d<<10|c<<11,x))
 if len(o)==1:return o[0][1]
 B=o[0][1]
 for e in range(1,13):
  O=0;D=0;a=-M-1;d=[]
  for v,s0 in o:
   nb,nw,nk=X(b,w,k,s,v)
   q=-R(nb,nw,nk,1-s,e-1,-M-1,-a,1,0 if v>>11 else y+1,g+1)
   if D:break
   d.append((-q,v,s0))
   if q>a:a=q
  if D:break
  d.sort();o=[(v,s0)for _,v,s0 in d];B=o[0][1]
  if d[0][0]<=-(M-200):break
 return B
def o(p,b):
 r=q.Request(U+p,j.dumps(b).encode(),{"content-type":"application/json"})
 try:
  with q.urlopen(r)as v:return j.load(v)
 except Exception as e:return{"_":1}
while 1:
 g=o("/game",{})
 if g.get("status")=="done":break
 while g.get("status")=="your_move":
  f=g["position"].split();b=w=k=0
  for i,c in enumerate(f[0]):
   if c==".":continue
   h=1<<i
   if c in"bB":b|=h
   else:w|=h
   if c.isupper():k|=h
  s=0 if f[1]=="b" else 1;y=int(f[2])
  v=r(b,w,k,s,y,g["plies"],g["legal_moves"])
  h=o("/move",{"game":g["game"],"move":v})
  if"_"in h:
   for v in g["legal_moves"]:
    h=o("/move",{"game":g["game"],"move":v})
    if"_"not in h:break
   else:o("/resign",{"game":g["game"]});break
  g=h
