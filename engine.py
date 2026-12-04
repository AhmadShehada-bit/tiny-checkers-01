"""Tiny Checkers Engine - minimax + alpha-beta, under 4KB"""
b=[[0]*8 for _ in range(8)]
for i in range(3):
    for j in range(8):
        if (i+j)%2:b[i][j]=1
for i in range(5,8):
    for j in range(8):
        if (i+j)%2:b[i][j]=-1

def m(side):
    ms=[]
    f=-1 if side==1 else 1
    for r in range(8):
        for c in range(8):
            if b[r][c]==side:
                if 0<=r+f<8 and 0<=c+1<8 and b[r+f][c+1]==0:ms.append(((r,c),(r+f,c+1)))
                if 0<=r+f<8 and 0<=c-1<8 and b[r+f][c-1]==0:ms.append(((r,c),(r+f,c-1)))
                for j in(-1,1):
                    jc=c+j
                    if 0<=jc<8 and 0<=r+f<8 and b[r+f][jc]==-side:ms.append(((r,c),(r+f,jc)))
    return ms

def v(b):
    s=0
    for r in range(8):
        for c in range(8):
            if b[r][c]>0:s+=1
            elif b[r][c]<0:s-=1
    return s

def mf(b,side,d):
    if d==0:return v(b)
    ml=m(side)
    if not ml:return v(b)
    best=-99999 if side==1 else 99999
    for s,dn in ml:
        nb=[row[:]for row in b];nr,nc=dn;ns=side
        sr,sc=s
        nb[nr][nc]=ns;nb[sr][sc]=0
        if ns==1 and nr==7:nb[nr][nc]=2
        if ns==-1 and nr==0:nb[nr][nc]=-2
        r=-mf(nb,-side,d-1)
        if side==1:
            if r>best:best=r
        else:
            if r<best:best=r
        if side==1 and best>r-1:return best
        if side==-1 and best<r+1:return best
    return best

def bestmove(side,d=3):
    best=-99999;bm=None
    for s,dn in m(side):
        nb=[row[:]for row in b];nr,nc=dn;ns=side
        sr,sc=s
        nb[nr][nc]=ns;nb[sr][sc]=0
        if ns==1 and nr==7:nb[nr][nc]=2
        if ns==-1 and nr==0:nb[nr][nc]=-2
        r=-mf(nb,-side,d-1)
        if r>best:best=r;bm=s,dn
    return bm

def play():
    side=1
    while m(side):
        mv=bestmove(side)
        if not mv:break
        sr,sc,dnr,dnc=mv
        b[sr][sc]=0;b[dnr][dnc]=side
        if side==1 and dnr==7:b[dnr][dnc]=2
        if side==-1 and dnr==0:b[dnr][dnc]=-2
        side=-side
    print("Black wins!" if v(b)>0 else "White wins!")

play()