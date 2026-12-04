import json,os,sys,urllib.request as u
E=os.environ["MAKEFUN_ENV_URL"]
S=[(f,r)for r in range(1,9)for f in range(1,9)if(f+r)%2==0]
N=[chr(96+f)+str(r)for f,r in S]
I={s:i for i,s in enumerate(S)}
D=[(1,1),(-1,1),(1,-1),(-1,-1)]
def P(a,b):
 q=u.Request(E+a,json.dumps(b).encode(),{"Content-Type":"application/json"})
 return json.load(u.urlopen(q))
def d(x):
 return D if x in"BW"else([(1,1),(-1,1)]if x=="b"else[(1,-1),(-1,-1)])
def o(x,s):return x!="."and x.lower()==s
def e(x,s):return x!="."and x.lower()!=s
def j(b,s,i,pa,out):
 f,r=S[i];x=b[i]
 for df,dr in d(x):
  mf,mr=f+df,r+dr;lf,lr=f+2*df,r+2*dr
  if not(1<=mf<=8 and 1<=mr<=8 and 1<=lf<=8 and 1<=lr<=8):continue
  m,l=I[(mf,mr)],I[(lf,lr)]
  if e(b[m],s)and b[l]==".":
   v=b[m];b[m]=".";b[i]=".";b[l]=x;pa.append(l)
   if x in"bw"and((s=="b"and lr==8)or(s=="w"and lr==1)):
    b[l]=x.upper();out.append(tuple(pa))
   else:
    n=len(out);j(b,s,l,pa,out)
    if len(out)==n:out.append(tuple(pa))
   pa.pop();b[l]=".";b[i]=x;b[m]=v
def L(b,s):
 c=[]
 for i in range(32):
  if o(b[i],s):j(b,s,i,[i],c)
 if c:return c
 v=[]
 for i in range(32):
  if o(b[i],s):
   f,r=S[i]
   for df,dr in d(b[i]):
    nf,nr=f+df,r+dr
    if 1<=nf<=8 and 1<=nr<=8:
     k=I[(nf,nr)]
     if b[k]==".":v.append((i,k))
 return v
def A(b,pa,s):
 n=list(b);x=n[pa[0]];n[pa[0]]="."
 for k in range(1,len(pa)):
  a,c=pa[k-1],pa[k]
  if abs(S[c][0]-S[a][0])==2:n[I[((S[a][0]+S[c][0])//2,(S[a][1]+S[c][1])//2)]]="."
 t=pa[-1];r=S[t][1]
 if x in"bw"and((s=="b"and r==8)or(s=="w"and r==1)):x=x.upper()
 n[t]=x;return n
def V(b):
 s=0
 for i in range(32):
  x=b[i]
  if x==".":continue
  v=130 if x in"BW"else 100
  f,r=S[i]
  if x in"bB":s+=v+(r if x=="b"else 0)
  else:s-=v+(9-r if x=="w"else 0)
 return s
NE=[0];CP=60000;SN=set();CK=[360000];GL=[24]
def M(b,s,dp,a,bt):
 NE[0]+=1
 mv=L(b,s)
 if not mv:return -100000
 if dp<=0 or NE[0]>CP:return V(b)if s=="b"else-V(b)
 bs=-1000000
 mv.sort(key=lambda m:-len(m))
 for m in mv:
  v=-M(A(b,m,s),"w"if s=="b"else"b",dp-1,-bt,-a)
  if v>bs:bs=v
  if bs>a:a=bs
  if a>=bt:break
 return bs
def C(b,s):
 mv=L(b,s)
 if not mv:return None
 if len(mv)==1:return mv[0]
 t=CK[0]<14000*GL[0]
 dp=4 if t else 6
 if sum(1 for x in b if x!=".")<=14:dp=6 if t else 10
 NE[0]=0
 bs,bm=-1000000,mv[0]
 mv.sort(key=lambda m:-len(m))
 op="w"if s=="b"else"b"
 for m in mv:
  nb=A(b,m,s)
  v=-M(nb,op,dp,-1000000,1000000)
  if("".join(nb),op)in SN:v-=500
  if v>bs:bs,bm=v,m
 return bm
def g():
 gm=0
 while 1:
  r=P("/game",{})
  if r.get("status")=="done":return
  gm=r["game"];SN.clear();CK[0]=r.get("clock_left_ms",300000);GL[0]=max(1,r.get("games",24)-gm+1)
  t=r["position"].split();b=list(t[0]);s=t[1];SN.add((t[0],s))
  while r.get("status")=="your_move":
   m=C(b,s)
   if m is None:
    P("/resign",{"game":gm});break
   r=P("/move",{"game":gm,"move":"".join(N[i]for i in m)})
   CK[0]=r.get("clock_left_ms",CK[0])
   if r.get("status")=="your_move":
    t=r["position"].split();b=list(t[0]);s=t[1];SN.add((t[0],s))
g()
