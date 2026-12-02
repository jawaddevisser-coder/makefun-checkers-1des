import os,json
import urllib.request as R
D=((1,-1),(1,1),(-1,-1),(-1,1));G=(1,-1)
MP=[0]*32;KP=[0]*32
def F(q):return(q&3)*2+(q>>2&1)
for q in range(32):
 r=q>>2;f=F(q);v=(0,2,4,7,11,16,22,0)[r]
 if 2<=r<=5 and 2<=f<=5:v+=4
 if f%7==0:v-=2
 if r==0:v+=8 if f in(2,6)else 4 if f==4 else 0
 MP[q]=v;c=min(f,7-f)+min(r,7-r);KP[q]=4*c-8
TT={};KL=[[0,0]]*128;N=0;LIM=0
def jp(s0,q,kg,sd,tk,vv,oc,th,mv,K):
 a=0;f=F(q);s=G[sd]
 for ds,df in D:
  if not kg and ds!=s:continue
  l=q+8*ds+df
  if l<0 or l>31 or oc>>l&1 or not 0<=f+2*df<8:continue
  m=q+4*ds+(f&1)+(df-1)//2
  if not th>>m&1:continue
  a=1;t=tk|1<<m;w=vv+100+180*(K>>m&1)
  if(1-kg)*(l>>2==7-7*sd):mv.append((s0,l,t,1,w))
  else:jp(s0,l,kg,sd,t,w,oc&~(1<<m),th&~(1<<m),mv,K)
 if not a and tk:mv.append((s0,q,tk,0,vv))
def gen(B,W,K,sd):
 us=(B,W)[sd];th=(W,B)[sd];oc=B|W;mv=[];p=us
 while p:
  l=p&-p;q=l.bit_length()-1;p^=l;kg=K>>q&1
  jp(q,q,kg,sd,0,0,oc&~l,th,mv,K)
 if mv:return mv
 p=us
 while p:
  l=p&-p;q=l.bit_length()-1;p^=l;kg=K>>q&1;f=F(q);s=G[sd]
  for ds,df in D:
   if not kg and ds!=s:continue
   t=q+4*ds+(f&1)+(df-1)//2
   if 0<=t<32 and 0<=f+df<8 and not oc>>t&1:mv.append((q,t,0,(1-kg)*(t>>2==7-7*sd),0))
 return mv
def ev(B,W,K,sd):
 m=0;p=0;n=0;x=B|W
 while x:
  l=x&-x;q=l.bit_length()-1;x^=l;n+=1;g=2*(B>>q&1)-1;y=q if g>0 else 31-q
  if K>>q&1:m+=280*g;p+=KP[y]*g
  else:m+=100*g;p+=MP[y]*g
 s=m+p+m*(24-n)//64
 return s if sd==0 else -s
def ap(B,W,K,sd,qu,m):
 f,t,c,cr,_=m;X=[B,W];X[sd]^=(1<<f)|(1<<t);X[1-sd]&=~c
 K2=K&~c;K2^=(1<<f)|(1<<t) if K>>f&1 else 1<<t if cr else 0
 return X[0],X[1],K2,0 if c else qu+1
def ok(m,tm,pl):
 f,t,c,cr,v=m
 if m==tm:return 1<<30
 if c:return(1<<29)+v*8+(8 if cr else 0)
 if cr:return 1<<28
 if m in KL[pl]:return 1<<27
 return 0
def nm(B,W,K,sd,qu,pl,dp,al,be,gp):
 global N
 N+=1
 if LIM and N>=LIM:raise Exception
 if qu>=40:return 0
 mv=gen(B,W,K,sd)
 if not mv:return -100000+pl
 if gp>=400:return 0
 if pl>=120 or dp<=0 and not mv[0][2]:return ev(B,W,K,sd)
 ky=(B,W,K,sd,qu);e=TT.get(ky);tm=e[3] if e else None
 if e and e[0]>=dp:
  _,f2,s,_=e
  if f2==1 or f2==2 and s>=be or f2==3 and s<=al:return s
 mv.sort(key=lambda m:ok(m,tm,pl),reverse=True)
 a0=al;bs=-100001;bm=mv[0]
 for m in mv:
  B2,W2,K2,q2=ap(B,W,K,sd,qu,m)
  s=-nm(B2,W2,K2,sd^1,q2,pl+1,dp-1,-be,-al,gp+1)
  if s>bs:bs=s;bm=m
  if s>al:al=s
  if al>=be:
   f,t,c,cr,_=m
   if not c and not cr:
    if m not in KL[pl]:KL[pl]=[m,KL[pl][0]]
   break
 if len(TT)>300000:TT.clear()
 TT[ky]=(dp,3 if bs<=a0 else 2 if bs>=be else 1,bs,bm)
 return bs
def root(B,W,K,sd,qu,gp):
 global N,LIM
 mv=gen(B,W,K,sd)
 if len(mv)==1:return mv
 mv.sort(key=lambda m:ok(m,None,0),reverse=True)
 sc=[0]*len(mv);bd=3000+600*(B|W).bit_count();N=0
 for d in range(1,14):
  LIM=0 if d==1 else bd
  try:
   al=-100001
   for i,m in enumerate(mv):
    B2,W2,K2,q2=ap(B,W,K,sd,qu,m)
    s=-nm(B2,W2,K2,sd^1,q2,1,d-1,-100001,-al,gp+1)
    sc[i]=s
    if s>al:al=s
  except Exception:break
  z=sorted(zip(sc,mv),reverse=True);mv=[m for _,m in z];sc=[s for s,_ in z]
  if sc[0]>=99872:break
 return mv
def main():
 U=os.getenv('MAKEFUN_ENV_URL')
 def post(p,b):
  q=R.Request(U+p,data=json.dumps(b).encode())
  with R.urlopen(q) as x:return json.load(x)
 g={}
 while g.get('status')!='done':
  g=post('/game',{})
  while g.get('status')=='your_move':
   s,sd,qu=g['position'].split();B=W=K=0
   for i,ch in enumerate(s):
    if ch!='.':
     z=1<<i
     if ch in 'bB':B|=z
     else:W|=z
     if ch.isupper():K|=z
   sd=0 if sd=='b' else 1;qu=int(qu)
   mv=root(B,W,K,sd,qu,g.get('plies',0));D2={}
   for tx in g['legal_moves']:
    sq=[(int(tx[i+1])-1)*4+(ord(tx[i])-97)//2 for i in range(0,len(tx),2)];cp=0
    for a,b in zip(sq,sq[1:]):
     if abs((b>>2)-(a>>2))==2:
      cp|=1<<((a+b)//2+(F(a)&1&F(b)&1&(F(a)//2+F(b)//2&1)))
    D2[(sq[0],sq[-1],cp)]=tx
   for m in mv:
    tx=D2.get(m[:3])
    if tx:
     try:g=post('/move',{'game':g['game'],'move':tx});break
     except Exception:pass
   else:g=post('/move',{'game':g['game'],'move':g['legal_moves'][0]})
if __name__=='__main__':main()
