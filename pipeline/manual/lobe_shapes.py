"""Shapes for a building that is only part of its Overture footprint."""
import math

def volume(b,pts,eave,mat="wall",h0=0.0):
    """Walls for an explicit lobe polygon (UTM rel centroid)."""
    b.walls(eave,h0,mat,[list(p) for p in pts])
def rect_pts(cx,cy,sx,sy,yaw=0.0):
    cs,sn=math.cos(yaw),math.sin(yaw); out=[]
    for xs,ys in [(-1,-1),(1,-1),(1,1),(-1,1)]:
        x,y=xs*sx/2,ys*sy/2; out.append([cx+x*cs-y*sn,cy+x*sn+y*cs])
    return out
def roof_prism(b,cx,cy,sx,sy,eave,ridge,yaw=0.0,hip=False,mat="roof",over=0.4):
    """Gable/hip prism over rectangle; ridge along local x rotated yaw."""
    cs,sn=math.cos(yaw),math.sin(yaw)
    def T(x,y,h): return [cx+x*cs-y*sn,h,-(cy+x*sn+y*cs)]
    hx,hy=sx/2+over,sy/2+over
    rl=hx*(0.55 if hip else 0.92)
    corners=[(-hx,-hy),(hx,-hy),(hx,hy),(-hx,hy)]
    for i in range(4):
        a,c=corners[i],corners[(i+1)%4]
        # ridge end nearer edge midpoint x
        mx=(a[0]+c[0])/2
        if abs(a[0]-c[0])<0.01:  # gable/hip end
            b.tri(mat,T(a[0],a[1],eave),T(c[0],c[1],eave),T(rl if mx>0 else -rl,0,ridge))
        else:
            b.quad(mat,T(a[0],a[1],eave),T(c[0],c[1],eave),T(rl if c[0]>0 else -rl,0,ridge),T(rl if a[0]>0 else -rl,0,ridge))
    if not hip:
        for sgn in (-1,1):
            b.tri("wall",T(sgn*(hx-over),-hy+over,eave),T(sgn*(hx-over),hy-over,eave),T(sgn*rl,0,ridge))
def flat_slab(b,pts,h,mat="roof"):
    # ear-clip via B.flat_roof logic on explicit pts: temporarily swap
    old=b.pts; ocx,ocy=b.cx,b.cy
    b.pts=[list(p) for p in pts]; b.cx=sum(p[0] for p in pts)/len(pts); b.cy=sum(p[1] for p in pts)/len(pts)
    b.flat_roof(h,mat=mat)
    b.pts=old; b.cx,b.cy=ocx,ocy
def openings_rect(b,cx,cy,sx,sy,yaw,face,count,h0,h1,w=0.95,door_at=None,arch=False):
    """Openings on one face ('S','N','E','W' local) of a rotated rectangle."""
    cs,sn=math.cos(yaw),math.sin(yaw)
    for k in range(count):
        t=(k+1)/(count+1)
        if face in "SN":
            lx=-sx/2+sx*t; ly=(-sy/2 if face=='S' else sy/2); n=(0,-1 if face=='S' else 1); wyaw=yaw
        else:
            ly=-sy/2+sy*t; lx=(-sx/2 if face=='W' else sx/2); n=(-1 if face=='W' else 1,0); wyaw=yaw+math.pi/2
        x=cx+lx*cs-ly*sn+n[0]*cs*0.08-n[1]*sn*0.08; y=cy+lx*sn+ly*cs+n[0]*sn*0.08+n[1]*cs*0.08
        m="door" if door_at is not None and k==door_at else "glass"
        hh0=0.05 if m=="door" else h0
        b.box("trim",x,y,hh0-0.09,h1+0.09,w+0.22,0.14,yaw=wyaw)
        b.box(m,x,y,hh0,h1,w,0.18,yaw=wyaw)
def porch_rect(b,cx,cy,sx,sy,yaw,face,width_frac=0.6,h=2.8,depth=1.9,ncols=4):
    cs,sn=math.cos(yaw),math.sin(yaw)
    # porch slab + columns along face, in local coords via boxes
    if face in "SN":
        s=-1 if face=='S' else 1; ly=s*(sy/2+depth/2); lx=0
        x=cx+lx*cs-ly*sn; y=cy+lx*sn+ly*cs
        b.box("roof",x,y,h-0.18,h,sx*width_frac,depth,yaw=yaw)
        for k in range(ncols):
            t=-width_frac/2+width_frac*(k/(ncols-1) if ncols>1 else 0.5)
            lx2=sx*t; ly2=s*(sy/2+depth-0.15)
            b.box("trim",cx+lx2*cs-ly2*sn,cy+lx2*sn+ly2*cs,0,h-0.18,0.18,0.18,yaw=yaw)
    else:
        s=-1 if face=='W' else 1; lx=s*(sx/2+depth/2); ly=0
        x=cx+lx*cs-ly*sn; y=cy+lx*sn+ly*cs
        b.box("roof",x,y,h-0.18,h,depth,sy*width_frac,yaw=yaw)
        for k in range(ncols):
            t=-width_frac/2+width_frac*(k/(ncols-1) if ncols>1 else 0.5)
            ly2=sy*t; lx2=s*(sx/2+depth-0.15)
            b.box("trim",cx+lx2*cs-ly2*sn,cy+lx2*sn+ly2*cs,0,h-0.18,0.18,0.18,yaw=yaw)
def dormer_rect(b,cx,cy,yaw,face,offset,eave,w=1.4,dist=3.4):
    cs,sn=math.cos(yaw),math.sin(yaw)
    if face in "SN":
        s=-1 if face=='S' else 1; lx,ly=offset,s*dist; wyaw=yaw
    else:
        s=-1 if face=='W' else 1; lx,ly=s*dist,offset; wyaw=yaw+math.pi/2
    x=cx+lx*cs-ly*sn; y=cy+lx*sn+ly*cs
    b.box("wall",x,y,eave-0.4,eave+1.9,w,1.5,yaw=wyaw)
    b.box("glass",x,y,eave-0.1,eave+1.55,w*0.6,1.7,yaw=wyaw)
    b.box("roof",x,y,eave+1.9,eave+2.25,w+0.3,1.8,yaw=wyaw)
