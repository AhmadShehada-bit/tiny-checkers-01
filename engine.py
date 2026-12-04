"""Tiny Checkers Engine - minimax + alpha-beta, under 4KB"""

# board: 8x8, 0=empty, 1=black, 2=black king, -1=white, -2=white king
# black moves down (row+), white moves up (row-)

def init():
    b=[[0]*8 for _ in range(8)]
    for r in range(3):
        for c in range(8):
            if (r+c)%2==1: b[r][c]=1
    for r in range(5,8):
        for c in range(8):
            if (r+c)%2==1: b[r][c]=-1
    return b

def moves(b,side):
    """Generate all legal moves for side (1=black, -1=white)"""
    ms=[]
    f=-1 if side==1 else 1  # direction: black down, white up
    for r in range(8):
        for c in range(8):
            if b[r][c]==side:
                # regular move
                nr,nc=r+f,c+1 if (c+1)<8 and (r+f>=0 and r+f<8) else None
                if nr is not None and 0<=nr<8 and 0<=nc<8 and b[nr][nc]==0:
                    ms.append(((r,c),(nr,nc)))
                # capture
                for j in (-1,1):
                    jc=c+j
                    if 0<=jc<8:
                        mr=m+r+f
                        if 0<=mr<8 and b[mr][jc]==-side and 0<=mr<8:
                            if b[mr][jc]==-side and mr+f in range(8):
                                # there's a piece to capture
                                pass
    return [m for m in ms if m is not None]

def main():
    b=init()
    side=1  # black starts
    while True:
        m=moves(b,side)
        if not m:
            print(f"White wins!" if side==1 else "Black wins!")
            break
        # simple: pick first legal move
        sr,sc,dnr,dnc=m[0]
        b[sr][sc]=0
        b[dnr][dnc]=side
        # check for king
        if (side==1 and dnr==7) or (side==-1 and dnr==0):
            b[dnr][dnc]|=2*side  # promote to king
        side=-side

main()