"""Helpers copied/adapted from Montana pattern pipeline/manual/90001204.py
(tranche-1 copy; _oregon_helpers.py is another tranche's module).
Geometry decisions live in each bespoke <ref>.py; these are only primitives."""
import math
__all__ = ["rect","setpts","prism","cone","band","shed","panels","gable_prism","hip_prism","dormer"]
def rect(cx,cy,sx,sy,yaw=0):
 cs,sn=math.cos(yaw),math.sin(yaw); pts=[]
 for xs,ys in [(-1,-1),(1,-1),(1,1),(-1,1)]:
  x,y=xs*sx/2,ys*sy/2; pts.append([cx+x*cs-y*sn,cy+x*sn+y*cs])
 return pts
def setpts(b,pts):
 b.pts=pts; b.cx=sum(p[0] for p in pts)/len(pts); b.cy=sum(p[1] for p in pts)/len(pts)
def prism(b,cx,cy,r,h0,h,mat="wall",n=14,phase=0):
 pts=[[cx+r*math.cos(phase+2*math.pi*i/n),cy+r*math.sin(phase+2*math.pi*i/n)] for i in range(n)]
 b.walls(h,h0,mat,pts); c=[cx,h,-cy]
 for i in range(n): b.tri(mat,c,b.P(pts[(i+1)%n],h),b.P(pts[i],h))
 return pts
def cone(b,cx,cy,r,h0,h,mat="roof",n=14,phase=0):
 pts=[[cx+r*math.cos(phase+2*math.pi*i/n),cy+r*math.sin(phase+2*math.pi*i/n)] for i in range(n)]
 apex=[cx,h,-cy]
 for i in range(n): b.tri(mat,b.P(pts[i],h0),b.P(pts[(i+1)%n],h0),apex)
 return pts
def band(b,h0,h,mat,off=0.09):
 b.walls(h,h0,mat,b._offset(off))
def shed(b,cx,cy,sx,sy,h_hi,h_lo,dirx,diry,mat="roof",yaw=0):
 pts=rect(cx,cy,sx,sy,yaw)
 hs=[h_hi if (p[0]-cx)*dirx+(p[1]-cy)*diry>0 else h_lo for p in pts]
 b.quad(mat,b.P(pts[0],hs[0]),b.P(pts[1],hs[1]),b.P(pts[2],hs[2]),b.P(pts[3],hs[3]))
 for i in range(4):
  a,c=pts[i],pts[(i+1)%4]; b.quad(mat,b.P(a,hs[i]-0.18),b.P(c,hs[(i+1)%4]-0.18),b.P(c,hs[(i+1)%4]),b.P(a,hs[i]))
def panels(b,edge_idx,count,h0,h1,w=0.9,mat="glass",arch=False,door_at=None,doors=None,door_h0=0.05):
 a,c=b.edges()[edge_idx]; n,L=b.outward(a,c); yaw=math.atan2(c[1]-a[1],c[0]-a[0])
 dset=set(doors) if doors is not None else ({door_at} if door_at is not None else set())
 for k in range(count):
  t=(k+1)/(count+1); x=a[0]+(c[0]-a[0])*t; y=a[1]+(c[1]-a[1])*t
  m="door" if k in dset else mat; hh0=door_h0 if m=="door" else h0
  b.box("trim",x+n[0]*0.05,y+n[1]*0.05,hh0-0.09,h1+0.09,w+0.22,0.14,yaw=yaw)
  b.box(m,x+n[0]*0.10,y+n[1]*0.10,hh0,h1,w,0.14,yaw=yaw)
  if arch:
   b.box("trim",x+n[0]*0.08,y+n[1]*0.08,h1,h1+0.30,w*0.74,0.16,yaw=yaw)
   b.box(m,x+n[0]*0.11,y+n[1]*0.11,h1,h1+0.21,w*0.56,0.16,yaw=yaw)
def _T(cx,cy,yaw):
 def T(x,y,h):
  cs,sn=math.cos(yaw),math.sin(yaw); dx,dy=x-cx,y-cy
  return [cx+dx*cs-dy*sn,h,-(cy+dx*sn+dy*cs)]
 return T
def gable_prism(b,cx,cy,sx,sy,eave,ridge,axis="x",over=0.35,gable_mat="wall",yaw=0):
 T=_T(cx,cy,yaw); x0,x1,y0,y1=cx-sx/2,cx+sx/2,cy-sy/2,cy+sy/2
 if axis=="x":
  b.quad("roof",T(x0-over,y0-over,eave),T(x1+over,y0-over,eave),T(x1+over,cy,ridge),T(x0-over,cy,ridge))
  b.quad("roof",T(x1+over,y1+over,eave),T(x0-over,y1+over,eave),T(x0-over,cy,ridge),T(x1+over,cy,ridge))
  for sgn in (-1,1):
   x=cx+sgn*sx/2; b.tri(gable_mat,T(x,y0,eave),T(x,y1,eave),T(x,cy,ridge))
 else:
  b.quad("roof",T(x1+over,y0-over,eave),T(x1+over,y1+over,eave),T(cx,y1+over,ridge),T(cx,y0-over,ridge))
  b.quad("roof",T(x0-over,y1+over,eave),T(x0-over,y0-over,eave),T(cx,y0-over,ridge),T(cx,y1+over,ridge))
  for sgn in (-1,1):
   y=cy+sgn*sy/2; b.tri(gable_mat,T(x0,y,eave),T(x1,y,eave),T(cx,y,ridge))
def hip_prism(b,cx,cy,sx,sy,eave,ridge,over=0.35,yaw=0,ridge_frac=0.45):
 T=_T(cx,cy,yaw); x0,x1,y0,y1=cx-sx/2-over,cx+sx/2+over,cy-sy/2-over,cy+sy/2+over
 if sx>=sy:
  rl=sx*ridge_frac/2
  b.quad("roof",T(x0,y0,eave),T(x1,y0,eave),T(cx+rl,cy,ridge),T(cx-rl,cy,ridge))
  b.quad("roof",T(x1,y1,eave),T(x0,y1,eave),T(cx-rl,cy,ridge),T(cx+rl,cy,ridge))
  b.tri("roof",T(x0,y1,eave),T(x0,y0,eave),T(cx-rl,cy,ridge))
  b.tri("roof",T(x1,y0,eave),T(x1,y1,eave),T(cx+rl,cy,ridge))
 else:
  rl=sy*ridge_frac/2
  b.quad("roof",T(x1,y0,eave),T(x1,y1,eave),T(cx,cy+rl,ridge),T(cx,cy-rl,ridge))
  b.quad("roof",T(x0,y1,eave),T(x0,y0,eave),T(cx,cy-rl,ridge),T(cx,cy+rl,ridge))
  b.tri("roof",T(x0,y0,eave),T(x1,y0,eave),T(cx,cy-rl,ridge))
  b.tri("roof",T(x1,y1,eave),T(x0,y1,eave),T(cx,cy+rl,ridge))
def dormer(b,x,y,z,w=1.1,d=1.2,h=1.1,yaw=0,mat="wall"):
 b.box(mat,x,y,z,z+h,w,d,yaw=yaw)
 b.box("glass",x-math.sin(yaw)*(d/2+0.03),y-math.cos(yaw)*(d/2+0.03),z+0.15,z+h-0.15,w*0.6,0.08,yaw=yaw)
 cs,sn=math.cos(yaw),math.sin(yaw)
 def T(dx,dy,hh): return [x+dx*cs-dy*sn,hh,-(y+dx*sn+dy*cs)]
 b.tri("roof",T(-w/2-0.12,-d/2,z+h),T(w/2+0.12,-d/2,z+h),T(0,-d/2,z+h+0.45))
 b.quad("roof",T(-w/2-0.12,-d/2,z+h),T(0,-d/2,z+h+0.45),T(0,d/2,z+h+0.45),T(-w/2-0.12,d/2,z+h))
 b.quad("roof",T(w/2+0.12,-d/2,z+h),T(w/2+0.12,d/2,z+h),T(0,d/2,z+h+0.45),T(0,-d/2,z+h+0.45))
