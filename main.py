import os,json,urllib.request as U
E=os.environ["MAKEFUN_ENV_URL"]
def post(p,d):
 q=U.Request(E+p,data=json.dumps(d).encode(),headers={"Content-Type":"application/json"})
 return json.loads(U.urlopen(q).read())
NB=[];JM={}
for s in range(32):
 r,f=s>>2,((s&3)<<1)|(s>>2&1);row=[]
 for dr,df in((1,1),(1,-1),(-1,1),(-1,-1)):
  a=l=-1;r1,f1=r+dr,f+df
  if 0<=r1<8 and 0<=f1<8:
   a=r1*4+f1//2;r2,f2=r+2*dr,f+2*df
   if 0<=r2<8 and 0<=f2<8:l=r2*4+f2//2;JM[s,l]=a
  row.append((a,l))
 NB.append(row)
def dirs(p):
 return range(4)if p%2==0 else((0,1)if p==1 else(2,3))
def caps(b,s,p,path,out):
 fd=False
 for d in dirs(p):
  a,l=NB[s][d]
  if a<0 or l<0:continue
  m=b[a]
  if m and(m<3)!=(p<3)and not b[l]:
   b[s]=0;b[a]=0;b[l]=p;fd=True
   if(p==1 and l>27)or(p==3 and l<4)or not caps(b,l,p,path+[l],out):out.append(path+[l])
   b[s]=p;b[a]=m;b[l]=0
 return fd
def moves(b,sd):
 mine=(1,2)if sd==0 else(3,4);out=[]
 for s in range(32):
  if b[s]in mine:caps(b,s,b[s],[s],out)
 if out:return out
 for s in range(32):
  p=b[s]
  if p in mine:
   for d in dirs(p):
    a=NB[s][d][0]
    if a>=0 and not b[a]:out.append((s,a))
 return out
def iscap(m):
 return len(m)>2 or abs(m[1]//4-m[0]//4)==2
def apply(b,mv):
 b=list(b);p=b[mv[0]];b[mv[0]]=0
 for i in range(len(mv)-1):
  k=(mv[i],mv[i+1])
  if k in JM:b[JM[k]]=0
 if p==1 and mv[-1]>27:p=2
 if p==3 and mv[-1]<4:p=4
 b[mv[-1]]=p;return b
MB=[];KB=[]
for s in range(32):
 r,f=s>>2,((s&3)<<1)|(s>>2&1)
 MB.append(r*6+(3 if f in(3,4)else 0)+(5 if r==0 else 0)-(2 if f in(0,7)else 0))
 KB.append(int((7-abs(f-3.5)-abs(r-3.5))*2))
def ev(b):
 s=0;n=0
 for i,p in enumerate(b):
  if p==1:s+=100+MB[i];n+=1
  elif p==2:s+=300+KB[i];n+=1
  elif p==3:s-=100+MB[31-i];n+=1
  elif p:s-=300+KB[31-i];n+=1
 if n<20:
  t=20-n;s+=s*t//24 if s>=0 else-((-s)*t//24)
 return s
TT={};ND=[0];BUD=18000;INF=10**7
class X(Exception):pass
def mkey(b,m):
 s=0
 for i in range(len(m)-1):
  k=(m[i],m[i+1])
  if k in JM:s+=300 if b[JM[k]]in(2,4)else 100
 if m[-1]>27 or m[-1]<4:s+=40
 return s
def search(b,sd,dep,al,be,nc,ply):
 ND[0]+=1
 if ND[0]>BUD:raise X
 if nc>=40:return 0
 key=(bytes(b),sd);e=TT.get(key);tt=None
 if e:
  if e[0]>=dep:
   if e[2]==0:return e[1]
   if e[2]==1:al=max(al,e[1])
   else:be=min(be,e[1])
   if al>=be:return e[1]
  tt=e[3]
 mv=moves(b,sd)
 if not mv:return-1000000+ply
 if dep<=0 and not iscap(mv[0]):return ev(b)if sd==0 else-ev(b)
 mv.sort(key=lambda m:-mkey(b,m))
 if tt in mv:mv.remove(tt);mv.insert(0,tt)
 best=-INF;bm=mv[0];a0=al
 for m in mv:
  v=-search(apply(b,m),1-sd,dep-1,-be,-al,0 if iscap(m)else nc+1,ply+1)
  if v>best:best=v;bm=m
  if v>al:al=v
  if al>=be:break
 TT[key]=(dep,best,2 if best<=a0 else 1 if best>=be else 0,bm)
 return best
def bestmove(b,sd,nc):
 mv=moves(b,sd)
 if len(mv)==1:return mv[0]
 if len(TT)>300000:TT.clear()
 ND[0]=0;bm=mv[0];dep=1
 while dep<64:
  try:
   al=-INF;best=-INF;cb=bm
   ms=sorted(mv,key=lambda m:-mkey(b,m))
   if bm in ms:ms.remove(bm);ms.insert(0,bm)
   for m in ms:
    v=-search(apply(b,m),1-sd,dep-1,-INF,-al,0 if iscap(m)else nc+1,1)
    if v>best:best=v;cb=m
    if v>al:al=v
   bm=cb
  except X:break
  dep+=1
 return bm
def nm(s):
 return "abcdefgh"[((s&3)<<1)|(s>>2&1)]+str(s//4+1)
MP={".":0,"b":1,"B":2,"w":3,"W":4}
while True:
 g=post("/game",{})
 if g.get("status")=="done":break
 while g.get("status")=="your_move":
  ps=g["position"].split();b=[MP[c]for c in ps[0]]
  mv=bestmove(b,0 if ps[1]=="b"else 1,int(ps[2]))
  g=post("/move",{"game":g["game"],"move":"".join(nm(s)for s in mv)})
