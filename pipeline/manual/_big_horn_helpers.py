"""Shared primitives for Big Horn churn bespoke scripts (decisions in each <ref>.py)."""
import math
def band(b,h0,h,mat,off=0.09): b.walls(h,h0,mat,b._offset(off))
def panels(b,edge_idx,count,h0,h1,w=0.9,mat="glass",door_at=None,doors=None):
    a,c=b.edges()[edge_idx]; n,L=b.outward(a,c); yaw=math.atan2(c[1]-a[1],c[0]-a[0])
    dset=set(doors) if doors is not None else ({door_at} if door_at is not None else set())
    for k in range(count):
        t=(k+1)/(count+1); x=a[0]+(c[0]-a[0])*t; y=a[1]+(c[1]-a[1])*t
        m="door" if k in dset else mat; hh0=0.05 if m=="door" else h0
        b.box("trim",x+n[0]*0.05,y+n[1]*0.05,hh0-0.09,h1+0.09,w+0.22,0.14,yaw=yaw)
        b.box(m,x+n[0]*0.10,y+n[1]*0.10,hh0,h1,w,0.14,yaw=yaw)
def win(b,x,y,h0,h1,w=0.85,yaw=0,mat="glass"):
    # window on a facade whose outward normal is rotated yaw from +y? box sx along local x rotated yaw
    b.box("trim",x,y,h0-0.08,h1+0.08,w+0.2,0.16,yaw=yaw)
    b.box(mat,x,y,h0,h1,w,0.2,yaw=yaw)
def shed_dormer(b,cx,cy,face,width,z0,z1,depth=1.6,mat="accent",nwin=4):
    """face: 'S','N','E','W' outward. Box + shed roof slab sloping down outward + windows."""
    if face in "SN":
        s=-1 if face=='S' else 1
        b.box(mat,cx,cy,z0,z1,width,depth)
        # roof slab
        y0,y1=cy-s*depth/2-0.25,cy+s*(depth/2+0.35)
        b.quad("roof",[cx-width/2-0.3,z1+0.55,-y0],[cx+width/2+0.3,z1+0.55,-y0],
               [cx+width/2+0.3,z1+0.05,-y1],[cx-width/2-0.3,z1+0.05,-y1])
        for k in range(nwin):
            x=cx-width/2+width*(k+0.5)/nwin
            win(b,x,cy+s*(depth/2+0.06),z0+0.25,z1-0.15,w=min(0.8,width/nwin-0.35),yaw=0)
    else:
        s=-1 if face=='W' else 1
        b.box(mat,cx,cy,z0,z1,depth,width)
        x0,x1=cx-s*depth/2-0.25,cx+s*(depth/2+0.35)
        b.quad("roof",[x0,z1+0.55,-(cy-width/2-0.3)],[x0,z1+0.55,-(cy+width/2+0.3)],
               [x1,z1+0.05,-(cy+width/2+0.3)],[x1,z1+0.05,-(cy-width/2-0.3)])
        for k in range(nwin):
            y=cy-width/2+width*(k+0.5)/nwin
            win(b,cx+s*(depth/2+0.06),y,z0+0.25,z1-0.15,w=min(0.8,width/nwin-0.35),yaw=math.pi/2)
def gable_dormer(b,cx,cy,face,width,z0,z1,depth=1.8,mat="wall",nwin=2):
    if face in "SN":
        s=-1 if face=='S' else 1
        b.box(mat,cx,cy,z0,z1,width,depth)
        yf=cy+s*depth/2; yb=cy-s*depth/2
        # gable roof ridge along y
        for sgn in (-1,1):
            b.quad("roof",[cx+sgn*(width/2+0.3),z1,-(yf+s*0.3)],[cx,z1+0.9,-(yf+s*0.3)],
                   [cx,z1+0.9,-yb],[cx+sgn*(width/2+0.3),z1,-yb])
        b.tri(mat,[cx-width/2,z1,-yf],[cx+width/2,z1,-yf],[cx,z1+0.9,-yf])
        for k in range(nwin):
            x=cx-width/2+width*(k+0.5)/nwin
            win(b,x,yf+s*0.06,z0+0.25,z1-0.15,w=min(0.85,width/nwin-0.4))
    else:
        s=-1 if face=='W' else 1
        b.box(mat,cx,cy,z0,z1,depth,width)
        xf=cx+s*depth/2; xb=cx-s*depth/2
        for sgn in (-1,1):
            b.quad("roof",[xf+s*0.3,z1,-(cy+sgn*(width/2+0.3))],[xf+s*0.3,z1+0.9,-cy],
                   [xb,z1+0.9,-cy],[xb,z1,-(cy+sgn*(width/2+0.3))])
        b.tri(mat,[xf,z1,-(cy-width/2)],[xf,z1,-(cy+width/2)],[xf,z1+0.9,-cy])
        for k in range(nwin):
            y=cy-width/2+width*(k+0.5)/nwin
            win(b,xf+s*0.06,y,z0+0.25,z1-0.15,w=min(0.85,width/nwin-0.4),yaw=math.pi/2)
def screen_porch(b,cx,cy,sx,sy,h=2.7,face='S',door_frac=0.85):
    """Screened porch volume: dark screen band + pale base + posts + door."""
    b.box("wall",cx,cy,0,0.85,sx,sy)                 # base
    b.box("glass",cx,cy,0.85,h,sx,sy)                # screen band (dark)
    b.box("trim",cx,cy,h,h+0.22,sx+0.25,sy+0.25)     # fascia
    # posts along face
    if face in "SN":
        s=-1 if face=='S' else 1; y=cy+s*sy/2
        n=max(3,int(sx//1.8))
        for k in range(n+1):
            x=cx-sx/2+sx*k/n; b.box("trim",x,y,0,h,0.18,0.18)
        dx=cx-sx/2+sx*door_frac; b.box("door",dx,y+s*0.06,0.05,h-0.15,0.95,0.16)
        b.box("stone",dx,y+s*0.75,0,0.28,1.6,0.9)    # steps
    else:
        s=-1 if face=='W' else 1; x=cx+s*sx/2
        n=max(3,int(sy//1.8))
        for k in range(n+1):
            y=cy-sy/2+sy*k/n; b.box("trim",x,y,0,h,0.18,0.18)
        dy=cy-sy/2+sy*door_frac; b.box("door",x+s*0.06,dy,0.05,h-0.15,0.16,0.95)
        b.box("stone",x+s*0.75,dy,0,0.28,0.9,1.6)
