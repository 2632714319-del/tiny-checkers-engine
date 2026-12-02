import json,os,sys,urllib.request as u
U=os.environ.get("MAKEFUN_ENV_URL") or sys.exit("no env")
RK=[i//4 for i in range(32)]
FL=[(i%4)*2+(i//4)%2 for i in range(32)]
NM=[chr(97+FL[i])+str(RK[i]+1) for i in range(32)]
def S(r,f):
 return r*4+(f-(r&1))//2 if 0<=r<8 and 0<=f<8 else -1
ST=[[-1]*4 for _ in range(32)]
JP=[[None]*4 for _ in range(32)]
MID=[[-1]*32 for _ in range(32)]
for i in range(32):
 for d,(dr,dc) in enumerate(((-1,-1),(-1,1),(1,-1),(1,1))):
  t=S(RK[i]+dr,FL[i]+dc);ST[i][d]=t
  if t>=0:
   l=S(RK[i]+2*dr,FL[i]+2*dc)
   if l>=0:JP[i][d]=(t,l);MID[i][l]=t
PM=[0]*32;PK=[0]*32
for i in range(32):
 r=RK[i];f=FL[i];c=3-min(abs(f-3),abs(f-4))
 PM[i]=100+15*r+4*c+(8 if r==0 else 0)
 PK[i]=275+4*c+2*(3-min(abs(r-3),abs(r-4)))
M=100000
ND=[0];BG=30000;TT={}
class A(Exception):pass
def ev(b):
 return sum(PM[i] if p==1 else PK[i] if p==2 else -PM[31-i] if p==-1 else -PK[31-i] if p==-2 else 0 for i,p in enumerate(b))
def DS(p):return (0,1,2,3) if p*p==4 else (2,3) if p>0 else (0,1)
def jumps(b,i,p,path,out):
 any=False
 ds=DS(p)
 for d in ds:
  j=JP[i][d]
  if not j:continue
  m,l=j
  if b[m]*p<0 and b[l]==0:
   any=True;nb=b[:];nb[m]=0;nb[i]=0;nb[l]=p
   if abs(p)==1 and ((p>0 and RK[l]==7) or (p<0 and RK[l]==0)):out.append(path+[l])
   else:jumps(nb,l,p,path+[l],out)
 if not any and len(path)>1:out.append(path)
def gen(b,s):
 out=[]
 for i,p in enumerate(b):
  if p*s>0:jumps(b,i,p,[i],out)
 if out:return out
 for i,p in enumerate(b):
  if p*s>0:
   ds=DS(p)
   for d in ds:
    t=ST[i][d]
    if t>=0 and b[t]==0:out.append([i,t])
 return out
def apply(b,path):
 nb=b[:];p=nb[path[0]];nb[path[0]]=0
 for a,c in zip(path,path[1:]):
  if abs(RK[c]-RK[a])==2:nb[MID[a][c]]=0
 if p==1 and RK[path[-1]]==7:p=2
 if p==-1 and RK[path[-1]]==0:p=-2
 nb[path[-1]]=p;return nb
def qs(b,s,a,be,pl):
 ND[0]+=1
 if ND[0]>BG:raise A
 mv=gen(b,s)
 if not mv:return -M+pl
 st=ev(b)*s
 if st>=be:return be
 if st>a:a=st
 if pl>16:return a
 caps=[m for m in mv if abs(RK[m[1]]-RK[m[0]])==2]
 if not caps:return a
 caps.sort(key=lambda m:-(len(m)-1))
 for m in caps:
  v=-qs(apply(b,m),-s,-be,-a,pl+1)
  if v>=be:return be
  if v>a:a=v
 return a
def sr(b,s,d,a,be,pl):
 ND[0]+=1
 if ND[0]>BG:raise A
 mv=gen(b,s)
 if not mv:return -M+pl
 if d<=0:return qs(b,s,a,be,pl)
 key=(tuple(b),s);e=TT.get(key);ao=a;bo=be
 if e and e[0]>=d:
  if e[2]==0:return e[1]
  if e[2]==1 and e[1]>a:a=e[1]
  if e[2]==2 and e[1]<be:be=e[1]
  if a>=be:return e[1]
 if e and e[3] in mv:mv=[e[3]]+[m for m in mv if m!=e[3]]
 else:mv.sort(key=lambda m:(-(len(m)-1),-((b[m[0]]==1 and RK[m[-1]]==7) or (b[m[0]]==-1 and RK[m[-1]]==0))))
 best=-M;bm=mv[0]
 for n,m in enumerate(mv):
  rd=d-1+(abs(RK[m[1]]-RK[m[0]])==2)
  if n>1 and d>=3 and len(m)==2:rd-=1
  v=-sr(apply(b,m),-s,rd,-be,-a,pl+1)
  if rd<d-1 and v>a:v=-sr(apply(b,m),-s,d-1,-be,-a,pl+1)
  if v>best:best=v;bm=m
  if v>a:a=v
  if a>=be:break
 TT[key]=(d,best,2 if best<=ao else 1 if best>=bo else 0,bm)
 return best
def choose(pos,legal):
 f=pos.split();b=[{'.':0,'b':1,'B':2,'w':-1,'W':-2}[c] for c in f[0]];s=1 if f[1]=='b' else -1
 if len(legal)==1:return legal[0],0
 if len(TT)>800000:TT.clear()
 mv=gen(b,s);best=None;bv=-M;ND[0]=0
 for d in range(1,15):
  try:
   if best:mv=[best]+[m for m in mv if m!=best]
   cur=None;cv=-M
   for m in mv:
    v=-sr(apply(b,m),-s,d-1,-M,-cv,1)
    if v>cv:cv=v;cur=m
   bv=cv;best=cur
  except A:break
 if best is None:return legal[0],0
 return ''.join(NM[x] for x in best),bv
def post(p,body):
 req=u.Request(U+p,data=json.dumps(body).encode(),headers={"content-type":"application/json"})
 try:
  with u.urlopen(req) as r:return json.load(r)
 except Exception as e:sys.exit(str(e))
while True:
 g=post("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  mv,sc=choose(g["position"],g["legal_moves"])
  if sc<=-M+200:g=post("/resign",{"game":g["game"]})
  else:g=post("/move",{"game":g["game"],"move":mv})
 print("game",g["game"],g.get("outcome"),g.get("reason"),file=sys.stderr)
print("done",g.get("wins"),g.get("draws"),g.get("losses"),file=sys.stderr)
