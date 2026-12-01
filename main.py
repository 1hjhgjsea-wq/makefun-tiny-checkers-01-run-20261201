import json,os,sys,urllib.request as r
E=os.environ.get("MAKEFUN_ENV_URL")or sys.exit()
S=[];J=[];M=[];P=[];K=[]
A=[0,0,2,4,7,11,16,0]
def Q(a,b):return a*4+(b//2)if 0<=a<8 and 0<=b<8 else -1
for q in range(32):
 u=q//4;f=(q&3)*2+u%2;s=[];j=[];m=[]
 for d in(1,-1):
  for e in(1,-1):s.append(Q(u+d,f+e));m.append(Q(u+d,f+e));j.append(Q(u+2*d,f+2*e))
 S.append(s);J.append(j);M.append(m)
 v=A[u]+(3 if 2<=u<=5 and 2<=f<=5 else 0)-(1 if f in(0,7) else 0)+(8 if u==0 and f in(2,6) else 4 if u==0 and f==4 else 0)
 P.append(v);K.append(3*(min(f,7-f)+min(u,7-u))-6)
C=(15<<28,15)
N=22000
n=0;L=10**9;X=0;T={};Y=[[0,0]for _ in range(256)];H={};G=0
def F(b,w,k,s):
 m=0;p=0;v=b
 while v:
  l=v&-v;q=l.bit_length()-1;v^=l
  if(k>>q)&1:m+=165;p+=K[q]
  else:m+=100;p+=P[q]
 v=w
 while v:
  l=v&-v;q=l.bit_length()-1;v^=l;z=31-q
  if(k>>q)&1:m-=165;p-=K[z]
  else:m-=100;p-=P[z]
 return(m+p+int(m*(24-(b|w).bit_count())/96))*(1,-1)[s]
def I(g,s):return(0,1,2,3)if g else((0,1)if s==0 else(2,3))
def U(a,q,g,s,o,t,c,x):
 D=I(g,s);y=0
 for d in D:
  z=M[q][d];e=J[q][d]
  if z<0 or e<0:continue
  if((t>>z)&1)and not((o>>e)&1):
   y=1;w=c|(1<<z)
   if not g and((C[s]>>e)&1):x.append(((a,e),w,1))
   else:U(a,e,g,s,o&~(1<<z),t&~(1<<z),w,x)
 if not y and c:x.append(((a,q),c,0))
def W(b,w,k,s):
 u=b if s==0 else w;t=w if s==0 else b;o=b|w;c=[];v=[];m=u
 while m:
  l=m&-m;q=l.bit_length()-1;m^=l;g=(k>>q)&1
  U(q,q,g,s,o&~(1<<q),t,0,c)
  D=I(g,s)
  for d in D:
   e=S[q][d]
   if e>=0 and not((o>>e)&1):v.append(((q,e),0,1 if not g and((C[s]>>e)&1)else 0))
 if c:return c
 return v
def D(b,w,k,s,a):
 p,q,c,z=a[0][0],a[0][-1],a[1],a[2];g=(k>>p)&1
 if s==0:b=(b&~(1<<p))|(1<<q);w&=~c
 else:w=(w&~(1<<p))|(1<<q);b&=~c
 k=k&~c&~(1<<p)
 if g or z:k|=1<<q
 return b,w,k
def O(v,t,p,k):
 def d(a):
  if a==t:return 1<<30
  s=0;c=a[1]
  if c:s=100000+c.bit_count()*1000+(c&k).bit_count()*300
  if a[2]:s+=500
  if a==Y[p][0]:s+=400
  elif a==Y[p][1]:s+=300
  return s+H.get((a[0][0],a[0][-1]),0)
 return sorted(v,key=d,reverse=True)
def R(b,w,k,s,z,y,d,a,e):
 global n,X
 n+=1
 if n>=L:X=1;return 0
 if z>=40:return 0
 v=W(b,w,k,s)
 if not v:return-100000+y
 if G+y>=400:return 0
 c=v[0][1]!=0
 if d<=0 and not c:return F(b,w,k,s)
 u=(b,w,k,s,z);t=T.get(u);m=0
 if t and t[0]>=d:
  x,f,g=t[1],t[2],t[3]
  if f==0:return x
  if f==1 and x>=e:return x
  if f==2 and x<=a:return x
  m=g
 v=O(v,m,y,k);B=-100001;M=v[0];a0=a
 for i,a2 in enumerate(v):
  b2,w2,k2=D(b,w,k,s,a2);q2=0 if a2[1]else z+1
  if i==0:x=-R(b2,w2,k2,s^1,q2,y+1,d-1,-e,-a)
  else:
   x=-R(b2,w2,k2,s^1,q2,y+1,d-1,-a-1,-a)
   if not X and a<x<e:x=-R(b2,w2,k2,s^1,q2,y+1,d-1,-e,-a)
  if X:return 0
  if x>B:B=x;M=a2
  if x>a:a=x
  if a>=e:
   if not a2[1]and not a2[2]:
    if a2!=Y[y][0]:Y[y][1]=Y[y][0];Y[y][0]=a2
    h=(a2[0][0],a2[0][-1]);H[h]=H.get(h,0)+d*d
   break
 f=0 if B>a0 and B<e else(1 if B>=e else 2)
 if len(T)<400000 and abs(B)<99000:T[u]=(d,B,f,M)
 return B
def A(b,w,k,s,z,y):
 global n,X,L,G
 v=W(b,w,k,s)
 if len(v)==1:return v[0]
 n=0;X=0;L=10**9;G=y;o=list(v);B=v[0];d=1
 while d<=64:
  p=[];a=-100001;ok=1
  for a2 in o:
   b2,w2,k2=D(b,w,k,s,a2);q2=0 if a2[1]else z+1
   x=-R(b2,w2,k2,s^1,q2,1,d-1,-100001,-a)
   if X and d>1:ok=0;break
   p.append((x,a2))
   if x>a:a=x
  if not ok:break
  p.sort(key=lambda t:t[0],reverse=True);o=[a2 for _,a2 in p];B=o[0]
  if p[0][0]>=99800:break
  d+=1;L=N
  if n>=N:break
 return B
F2="abcdefgh"
def P2(t):
 a,b2,c=t.split();x=y=z=0
 for i,ch in enumerate(a):
  if ch=='.':continue
  if ch in'bB':x|=1<<i
  else:y|=1<<i
  if ch.isupper():z|=1<<i
 return x,y,z,0 if b2=='b'else 1,int(c)
def T2(p,b):
 q=r.Request(E+p,data=json.dumps(b).encode(),headers={"content-type":"application/json"})
 with r.urlopen(q)as s:return json.load(s)
def C2(t,g,p):
 b,w,k,s,z=P2(t);a=A(b,w,k,s,z,p);x="".join(F2[(q&3)*2+(q//4)%2]+str(q//4+1)for q in a[0])
 return x if x in g else g[0]
while 1:
 g=T2("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  g=T2("/move",{"game":g["game"],"move":C2(g["position"],g["legal_moves"],g.get("plies",0))})
