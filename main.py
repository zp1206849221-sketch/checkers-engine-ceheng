import json,os,sys
from urllib.request import Request,urlopen
from random import Random
U=os.environ["MAKEFUN_ENV_URL"]
ST=[-1]*128;JM=[-1]*128
for s in range(32):
 r=s>>2;f=((s&3)<<1)|(r&1)
 for d in range(4):
  dr=1-d//2*2;df=d%2*2-1;r1,f1=r+dr,f+df
  if 0<=r1<8 and 0<=f1<8:ST[s*4+d]=r1*4+(f1>>1)
for i in range(128):
 t=ST[i]
 if t>=0:JM[i]=ST[t*4+i%4]
T=[ord(c)-41 for c in "(1-1)))(*..+-00,/33047738999)))(#),&)/,&)/2,/52,,25/,2/)&,/)&,)#"]
R=Random(1);Z=[R.getrandbits(64)for _ in range(170)]
TT={};ND=[0];BD=8000;M=100000
class Ab(Exception):pass
def P(p,b):
 return json.load(urlopen(Request(U+p,data=json.dumps(b).encode(),headers={"content-type":"application/json"})))
def J(a,s,k,ds,oc,th,t,sd,ms,cs):
 ay=False
 for d in ds:
  l=JM[s*4+d]
  if l<0 or(oc>>l)&1:continue
  m=ST[s*4+d]
  if not(th>>m)&1:continue
  ay=True;t2=t|(1<<m)
  if not k and(l>>2)==7-7*sd:ms.append(a|l<<5|1024);cs.append(t2)
  else:J(a,l,k,ds,oc&~(1<<m),th&~(1<<m),t2,sd,ms,cs)
 if not ay and t:ms.append(a|s<<5);cs.append(t)
def G(B,W,K,sd):
 us=B if sd==0 else W;th=W if sd==0 else B;oc=us|th
 fw=(0,1)if sd==0 else(2,3);ms=[];cs=[];qm=[];pcs=us
 while pcs:
  b=pcs&-pcs;pcs^=b;s=b.bit_length()-1;k=(K>>s)&1
  ds=(0,1,2,3)if k else fw
  J(s,s,k,ds,oc&~b,th,0,sd,ms,cs)
  for d in ds:
   t=ST[s*4+d]
   if t>=0 and not(oc>>t)&1:qm.append(s|t<<5|(1024 if not k and(t>>2)==7-7*sd else 0))
 if ms:return ms,cs
 return qm,[0]*len(qm)
def A(B,W,K,sd,m,c):
 a=m&31;fb=1<<a;tb=1<<((m>>5)&31)
 if sd==0:B=(B^fb)|tb;W&=~c
 else:W=(W^fb)|tb;B&=~c
 K&=~c
 if K&fb:K=(K&~fb)|tb
 elif m&1024:K|=tb
 return B,W,K
def N(B,W,K,sd,dp,al,be,pl,q,gp):
 ND[0]+=1
 if(ND[0]&1023)==0 and ND[0]>BD:raise Ab
 if q>=40 or gp>=400:return 0
 h=Z[128]if sd else 0;mt=0;ps=0;n=0
 for bs,bx,sg in((B,0,1),(W,64,-1)):
  m=bs
  while m:
   b=m&-m;m^=b;s=b.bit_length()-1;n+=1;k=(K>>s)&1
   h^=Z[bx+s+32*k];t=s if sg>0 else 31-s
   mt+=sg*(160 if k else 100);ps+=sg*T[t+32*k]
 t=mt*(24-n);ev=mt+ps+(t//96 if t>=0 else-((-t)//96));h^=Z[129+min(q,40)]
 en=TT.get(h)if gp<380 else None;tm=-1;tc=0
 if en is not None:
  tm,tc=en[3],en[4]
  if en[0]>=dp:
   sc=en[1];sc=sc-pl if sc>M-200 else sc+pl if sc<-M+200 else sc
   if en[2]==0 or(en[2]==1 and sc>=be)or(en[2]==2 and sc<=al):return sc
 ms,cs=G(B,W,K,sd)
 if not ms:return-M+pl
 if dp<=0 and not cs[0]:return ev if sd==0 else-ev
 if dp<0:dp=0
 ky=[0]*len(ms)
 for i in range(len(ms)):
  m=ms[i];c=cs[i]
  if m==tm and c==tc:ky[i]=6<<20
  elif c:ky[i]=(5<<20)+(c.bit_count()*4+(c&K).bit_count())*2+(1 if m&1024 else 0)
  elif m&1024:ky[i]=4<<20
 od=sorted(range(len(ms)),key=ky.__getitem__,reverse=True)
 bt=-M-1;bm=ms[0];bc=cs[0];a0=al
 for i in od:
  m=ms[i];c=cs[i];B2,W2,K2=A(B,W,K,sd,m,c)
  sc=-N(B2,W2,K2,sd^1,dp-1,-be,-al,pl+1,0 if c else q+1,gp+1)
  if sc>bt:bt=sc;bm=m;bc=c
  if sc>al:al=sc
  if al>=be:break
 TT[h]=(dp,bt+pl if bt>M-200 else bt-pl if bt<-M+200 else bt,2 if bt<=a0 else 1 if bt>=be else 0,bm,bc)
 return bt
def E(mv):
 pt=[(ord(mv[i+1])-49)*4+((ord(mv[i])-97)>>1)for i in range(0,len(mv),2)];cp=0
 for a,b in zip(pt,pt[1:]):
  for d in range(4):
   if JM[a*4+d]==b:cp|=1<<ST[a*4+d]
 return pt[0],pt[-1],cp
def C(g):
 lg=g["legal_moves"]
 if len(lg)==1:return lg[0]
 pp=g["position"].split();B=W=K=0
 for i,ch in enumerate(pp[0]):
  if ch==".":continue
  if ch in"bB":B|=1<<i
  else:W|=1<<i
  if ch.isupper():K|=1<<i
 sd=0 if pp[1]=="b"else 1;q=int(pp[2]);gp=g["plies"]
 ms,cs=G(B,W,K,sd)
 rt=[[ms[i],cs[i],0]for i in range(len(ms))]
 if len(TT)>300000:TT.clear()
 ND[0]=0;bst=rt[0];dp=1
 while dp<=64:
  al=-M-1
  try:
   for r in rt:
    B2,W2,K2=A(B,W,K,sd,r[0],r[1])
    r[2]=-N(B2,W2,K2,sd^1,dp-1,-M-1,-al,1,0 if r[1] else q+1,gp+1)
    if r[2]>al:al=r[2]
  except Ab:break
  rt.sort(key=lambda r:-r[2]);bst=rt[0]
  if bst[2]>=M-200 or ND[0]>BD:break
  dp+=1
 w=(bst[0]&31,(bst[0]>>5)&31,bst[1])
 for mv in lg:
  if E(mv)==w:return mv
 return lg[0]
while True:
 g=P("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":g=P("/move",{"game":g["game"],"move":C(g)})
print(g.get("wins"),g.get("draws"),g.get("losses"),file=sys.stderr)
