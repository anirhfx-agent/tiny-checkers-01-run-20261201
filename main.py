import os,json,urllib.request as u
D=[]
for s in range(32):
 r=s//4;c=2*(s%4)+(r&1);x=[]
 for dr,dc in((1,1),(1,-1),(-1,1),(-1,-1)):
  a=l=-1
  if 0<=r+dr<8 and 0<=c+dc<8:a=(r+dr)*4+(c+dc)//2
  if 0<=r+2*dr<8 and 0<=c+2*dc<8:l=(r+2*dr)*4+(c+2*dc)//2
  x.append((a,l))
 D.append(x)
MR=[(7-s//4)*4+(7-(2*(s%4)+(s//4&1)))//2 for s in range(32)]
VM=[100+6*(s//4)+(8 if s<4 else 0) for s in range(32)]
VK=[260+(6 if 8<=s<24 else 0) for s in range(32)]
NB=20000
ND=0
TT={}
class A(Exception):pass
def ev(b):
 t=0
 for s,p in enumerate(b):
  if p==1:t+=VM[s]
  elif p==2:t+=VK[s]
  elif p==-1:t-=VM[MR[s]]
  elif p==-2:t-=VK[MR[s]]
 return t
def jm(b,sd,s,p,pa,ca,out):
 k=p*p==4
 ds=(0,1,2,3) if k else((0,1) if sd>0 else(2,3))
 f=0
 for d in ds:
  a,l=D[s][d]
  if a>=0 and b[a]*sd<0 and l>=0 and not b[l]:
   f=1;q=b[a];b[a]=0;b[s]=0;b[l]=p
   if p*p==1 and(l//4==7 if sd>0 else l//4==0):out.append((pa+(l,),ca+(a,)))
   else:jm(b,sd,l,p,pa+(l,),ca+(a,),out)
   b[a]=q;b[s]=p;b[l]=0
 if not f and ca:out.append((pa,ca))
def gen(b,sd):
 cp=[]
 for s,p in enumerate(b):
  if p*sd>0:
   k=p*p==4
   ds=(0,1,2,3) if k else((0,1) if sd>0 else(2,3))
   for d in ds:
    a,l=D[s][d]
    if a>=0 and b[a]*sd<0 and l>=0 and not b[l]:jm(b,sd,s,p,(s,),(),cp);break
 if cp:return cp
 st=[]
 for s,p in enumerate(b):
  if p*sd>0:
   k=p*p==4
   ds=(0,1,2,3) if k else((0,1) if sd>0 else(2,3))
   for d in ds:
    a,l=D[s][d]
    if a>=0 and not b[a]:st.append(((s,a),()))
 return st
def do(b,m):
 pa,ca=m;o=b[pa[0]];b[pa[0]]=0;cv=[]
 for c in ca:cv.append(b[c]);b[c]=0
 e=pa[-1];p=o
 if o==1 and e//4==7:p=2
 elif o==-1 and e//4==0:p=-2
 b[e]=p
 return pa[0],o,cv
def un(b,m,z):
 st,o,cv=z;pa,ca=m;b[pa[-1]]=0;b[st]=o
 for c,v in zip(ca,cv):b[c]=v
def sr(b,sd,d,al,be,pl):
 global ND
 ND+=1
 if ND>NB:raise A
 mv=gen(b,sd)
 if not mv:return -10000+pl
 if d<=0 and not mv[0][1]:return sd*ev(b)
 k=(tuple(b),sd)
 e=TT.get(k)
 if e and e[0]>=d:
  if e[2]==0:return e[1]
  if e[2]==1 and e[1]>=be:return e[1]
  if e[2]==2 and e[1]<=al:return e[1]
 bm=e[3] if e else None
 mv.sort(key=lambda m:(m!=bm,-len(m[1]),-(m[0][-1]//4 in(0,7))))
 bs=-1000000;fl=2
 for m in mv:
  z=do(b,m);v=-sr(b,-sd,d-1,-be,-al,pl+1);un(b,m,z)
  if v>bs:bs=v;bm=m
  if v>al:al=v
  if al>=be:fl=1;break
 TT[k]=(d,bs,fl,bm)
 return bs
def ch(b,sd):
 mv=gen(b,sd)
 if len(mv)==1:return mv[0]
 global ND,TT
 ND=0;TT={}
 bs=mv[0]
 mv.sort(key=lambda m:(-len(m[1]),-(m[0][-1]//4 in(0,7))))
 try:
  for d in range(1,40):
   al=-1000000;bm=None
   for m in mv:
    z=do(b,m);v=-sr(b,-sd,d-1,-1000000,-al,1);un(b,m,z)
    if v>al:al=v;bm=m
   bs=bm
 except A:pass
 return bs
def sq(s):
 r=s//4;return chr(97+2*(s%4)+(r&1))+str(r+1)
def ms(m):return ''.join(map(sq,m[0]))
def ps(p):
 a=p.split();b=[0]*32
 for i,c in enumerate(a[0]):b[i]={'b':1,'B':2,'w':-1,'W':-2}.get(c,0)
 return b,1 if a[1]=='b' else -1
def po(p,o):
 q=u.Request(U+p,data=json.dumps(o).encode(),headers={'Content-Type':'application/json'})
 with u.urlopen(q) as f:return json.load(f)
def main():
 global U
 U=os.environ['MAKEFUN_ENV_URL']
 while 1:
  g=po('/game',{})
  if g.get('status')=='done':return
  n=g['game']
  while g.get('status')=='your_move':
   b,sd=ps(g['position'])
   s=ms(ch(b,sd))
   if s not in g.get('legal_moves',[]):s=g['legal_moves'][0]
   g=po('/move',{'game':n,'move':s})
if __name__=='__main__':main()
