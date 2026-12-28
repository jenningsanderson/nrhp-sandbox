"""Primitives for tranche-10 bespoke scripts; form decisions in each <ref>.py."""
import math
from _oregon_tranche1_helpers import panels, band, prism, cone, rect, gable_prism, hip_prism, dormer, shed
__all__=["flat_roof2","panels","band","prism","cone","dormer","front_edge","openings","porch_front","columns_front","pediment_front","tower_corner","chimneys","dormers_front","crests","crenellate","dome","barrel","balconies_front","awning_front","bay_front"]
def front_edge(b,az):
 best=None
 for i,(a,c) in enumerate(b.edges()):
  L=math.hypot(c[0]-a[0],c[1]-a[1])
  if L<3: continue
  n,_=b.outward(a,c); eaz=math.degrees(math.atan2(n[0],n[1]))%360
  d=min(abs(eaz-az),360-abs(eaz-az)); score=d- min(L,30)*0.7
  if best is None or score<best[0]: best=(score,i)
 return best[1]
def openings(b,front,floors,eave,spacing=3.4,w=1.0,arch=False,storefront=False,skip=(),door=True,win_h=1.5):
 fh=eave/max(floors,1)
 for idx,(a,c) in enumerate(b.edges()):
  L=math.hypot(c[0]-a[0],c[1]-a[1])
  if L<2.4 or idx in skip: continue
  cnt=max(1,int(round(L/spacing)))
  for s in range(floors):
   base=s*fh
   if s==0 and storefront and idx==front:
    panels(b,idx,cnt,0.35,min(base+fh-0.35,3.4),w=min(2.6,L/cnt*0.72),arch=arch,door_at=cnt//2 if door else None)
   else:
    h0=base+fh*0.28; h1=min(base+fh*0.28+win_h,eave-0.25)
    if h1-h0<0.5: continue
    panels(b,idx,cnt,h0,h1,w=w,arch=arch,door_at=(cnt//2 if door and s==0 and idx==front else None))
def _front_geom(b,front):
 a,c=b.edges()[front]; n,L=b.outward(a,c); yaw=math.atan2(c[1]-a[1],c[0]-a[0]); return a,c,n,L,yaw
def porch_front(b,front,width_frac=0.7,depth=2.0,h=2.7,cols=4,roof_mat="roof"):
 a,c,n,L,yaw=_front_geom(b,front); t0,t1=(1-width_frac)/2,(1+width_frac)/2
 p=lambda t,off:[a[0]+(c[0]-a[0])*t+n[0]*off,a[1]+(c[1]-a[1])*t+n[1]*off]
 cs=[p(t0,0),p(t1,0),p(t1,depth),p(t0,depth)]
 b.quad(roof_mat,b.P(cs[0],h),b.P(cs[1],h),b.P(cs[2],h-0.22),b.P(cs[3],h-0.22))
 b.quad("stone",b.P(cs[0],0.14),b.P(cs[1],0.14),b.P(cs[2],0.14),b.P(cs[3],0.14))
 for k in range(cols):
  t=t0+(t1-t0)*(k/(cols-1) if cols>1 else 0.5); pt=p(t,depth-0.18)
  b.box("trim",pt[0],pt[1],0,h-0.22,0.2,0.2)
 # railing
 mid=p(0.5,depth-0.1); b.box("trim",mid[0],mid[1],0.55,0.72,L*width_frac,0.08,yaw=yaw)
def columns_front(b,front,count,h,depth=1.6,width_frac=0.6,r=0.32):
 a,c,n,L,yaw=_front_geom(b,front)
 for k in range(count):
  t=(1-width_frac)/2+width_frac*(k/(count-1) if count>1 else 0.5)
  x=a[0]+(c[0]-a[0])*t+n[0]*depth; y=a[1]+(c[1]-a[1])*t+n[1]*depth
  b.box("trim",x,y,0,h,r*1.7,r*1.7,yaw=yaw)
  b.box("trim",x,y,h-0.25,h,r*2.5,r*2.5,yaw=yaw)
 # entablature slab
 mid=[(a[0]+c[0])/2+n[0]*depth/2,(a[1]+c[1])/2+n[1]*depth/2]
 b.box("trim",mid[0],mid[1],h,h+0.55,L*width_frac+1.2,depth+0.7,yaw=yaw)
def pediment_front(b,front,eave,peak,width_frac=0.55,depth=0.5):
 a,c,n,L,yaw=_front_geom(b,front); t0,t1=(1-width_frac)/2,(1+width_frac)/2
 p=lambda t,off:[a[0]+(c[0]-a[0])*t+n[0]*off,a[1]+(c[1]-a[1])*t+n[1]*off]
 for off in (0.12,depth):
  b.tri("trim",b.P(p(t0,off),eave),b.P(p(t1,off),eave),b.P(p(0.5,off),peak))
 b.quad("roof",b.P(p(t0,0),eave),b.P(p(0.5,0),peak),b.P(p(0.5,depth+0.3),peak),b.P(p(t0,depth+0.3),eave))
 b.quad("roof",b.P(p(0.5,0),peak),b.P(p(t1,0),eave),b.P(p(t1,depth+0.3),eave),b.P(p(0.5,depth+0.3),peak))
 # round window
 pt=p(0.5,depth+0.05); b.box("glass",pt[0],pt[1],eave+0.35,eave+1.05,0.75,0.12,yaw=yaw)
def tower_corner(b,front,side=1,size=3.2,h=9.0,roof_h=2.6,mat="wall",octagon=False):
 a,c,n,L,yaw=_front_geom(b,front); pt=a if side<0 else c
 x,y=pt[0]-n[0]*size*0.18,pt[1]-n[1]*size*0.18
 if octagon:
  prism(b,x,y,size/2,0,h,mat,n=8); cone(b,x,y,size/2+0.25,h,h+roof_h,"roof",n=8)
 else:
  b.box(mat,x,y,0,h,size,size,yaw=yaw)
  cs=rect(x,y,size+0.4,size+0.4,yaw); apex=[x,h+roof_h,-y]
  for i in range(4): b.tri("roof",b.P(cs[i],h),b.P(cs[(i+1)%4],h),apex)
 # tower windows front
 for hh in (1.2,h*0.55):
  if hh+1.4<h: b.box("glass",x+n[0]*(size/2+0.06),y+n[1]*(size/2+0.06),hh,hh+1.4,0.8,0.12,yaw=yaw)
 return x,y
def chimneys(b,n,h,mat="brick"):
 ax=b._axis(); perp=[-ax[1],ax[0]]
 for k in range(n):
  t=(k+1)/(n+1)-0.5; x=b.cx+ax[0]*t*max(4,(max(p[0] for p in b.pts)-min(p[0] for p in b.pts))*0.55)
  y=b.cy+ax[1]*t*max(4,(max(p[1] for p in b.pts)-min(p[1] for p in b.pts))*0.55)
  b.box(mat,x,y,h-1.8,h,0.75,0.75)
def dormers_front(b,front,count,eave,ridge):
 a,c,n,L,yaw=_front_geom(b,front)
 for k in range(count):
  t=(k+1)/(count+1); x=a[0]+(c[0]-a[0])*t-n[0]*1.15; y=a[1]+(c[1]-a[1])*t-n[1]*1.15
  dormer(b,x,y,eave+ (ridge-eave)*0.18,w=1.15,d=1.25,h=1.15,yaw=math.atan2(-n[0],-n[1]))
def crests(b,front,eave,count=5):
 a,c,n,L,yaw=_front_geom(b,front)
 for k in range(count):
  t=(k+1)/(count+1); x=a[0]+(c[0]-a[0])*t+n[0]*0.15; y=a[1]+(c[1]-a[1])*t+n[1]*0.15
  b.box("trim",x,y,eave,eave+0.65,1.5,0.35,yaw=yaw)
def crenellate(b,front,eave,count=14):
 a,c,n,L,yaw=_front_geom(b,front)
 for k in range(count):
  t=(k+0.5)/count; x=a[0]+(c[0]-a[0])*t+n[0]*0.12; y=a[1]+(c[1]-a[1])*t+n[1]*0.12
  b.box("trim",x,y,eave,eave+0.55,L/count*0.5,0.4,yaw=yaw)
def dome(b,cx,cy,r,h0,h,mat="roof",n=18):
 for ring in range(5):
  a0=ring/5*math.pi/2; a1=(ring+1)/5*math.pi/2
  r0,r1=r*math.cos(a0),r*math.cos(a1); z0,z1=h0+(h-h0)*math.sin(a0),h0+(h-h0)*math.sin(a1)
  for i in range(n):
   t0,t1=2*math.pi*i/n,2*math.pi*(i+1)/n
   p=lambda rr,tt,zz:[cx+rr*math.cos(tt),zz,-(cy+rr*math.sin(tt))]
   if ring<4: b.quad(mat,p(r0,t0,z0),p(r0,t1,z0),p(r1,t1,z1),p(r1,t0,z1))
   else: b.tri(mat,p(r0,t0,z0),p(r0,t1,z0),[cx,h,-cy])
def barrel(b,eave,peak,mat="roof"):
 ax=b._axis(); perp=[-ax[1],ax[0]]
 proj=[(p[0]-b.cx)*ax[0]+(p[1]-b.cy)*ax[1] for p in b.pts]
 perp_p=[(p[0]-b.cx)*perp[0]+(p[1]-b.cy)*perp[1] for p in b.pts]
 lo,hi=min(proj),max(proj); plo,phi=min(perp_p),max(perp_p)
 for i in range(9):
  t0,t1=i/9,(i+1)/9; v0=plo+(phi-plo)*t0; v1=plo+(phi-plo)*t1
  z0=eave+(peak-eave)*math.sin(math.pi*t0)**0.8; z1=eave+(peak-eave)*math.sin(math.pi*t1)**0.8
  P=lambda u,v,z:[b.cx+ax[0]*u+perp[0]*v,z,-(b.cy+ax[1]*u+perp[1]*v)]
  b.quad(mat,P(lo,v0,z0),P(hi,v0,z0),P(hi,v1,z1),P(lo,v1,z1))
def balconies_front(b,front,floors,eave,count=3):
 a,c,n,L,yaw=_front_geom(b,front); fh=eave/floors
 for s in range(1,floors):
  for k in range(count):
   t=(k+1)/(count+1); x=a[0]+(c[0]-a[0])*t+n[0]*0.55; y=a[1]+(c[1]-a[1])*t+n[1]*0.55
   b.box("accent",x,y,s*fh+0.05,s*fh+0.18,1.9,1.0,yaw=yaw)
   b.box("accent",x+n[0]*0.45,y+n[1]*0.45,s*fh+0.18,s*fh+1.0,1.9,0.07,yaw=yaw)
def awning_front(b,front,h=3.1,width_frac=0.92,depth=1.5):
 a,c,n,L,yaw=_front_geom(b,front); t0,t1=(1-width_frac)/2,(1+width_frac)/2
 p=lambda t,off:[a[0]+(c[0]-a[0])*t+n[0]*off,a[1]+(c[1]-a[1])*t+n[1]*off]
 b.quad("accent",b.P(p(t0,0.1),h),b.P(p(t1,0.1),h),b.P(p(t1,depth),h-0.55),b.P(p(t0,depth),h-0.55))
def bay_front(b,front,floors,eave,side=0.72,size=2.6):
 a,c,n,L,yaw=_front_geom(b,front)
 x=a[0]+(c[0]-a[0])*side+n[0]*0.55; y=a[1]+(c[1]-a[1])*side+n[1]*0.55
 b.box("wall",x,y,0,eave,size,1.15,yaw=yaw)
 for s in range(floors):
  fh=eave/floors; b.box("glass",x+n[0]*0.62,y+n[1]*0.62,s*fh+0.9,s*fh+2.3,size*0.62,0.12,yaw=yaw)
def flat_roof2(b,h,mat="roof"):
 pts=[list(q) for q in b.pts]
 # drop near-duplicate/collinear points
 clean=[]
 for q in pts:
  if not clean or (q[0]-clean[-1][0])**2+(q[1]-clean[-1][1])**2>1e-6: clean.append(q)
 pts=clean
 area=sum(pts[i][0]*pts[(i+1)%len(pts)][1]-pts[(i+1)%len(pts)][0]*pts[i][1] for i in range(len(pts)))
 idx=list(range(len(pts)))
 if area<0: idx.reverse()
 def cross(a,c,d): return (c[0]-a[0])*(d[1]-a[1])-(c[1]-a[1])*(d[0]-a[0])
 def strict_inside(p,a,c,d):
  return cross(a,c,p)>1e-7 and cross(c,d,p)>1e-7 and cross(d,a,p)>1e-7
 guard=0
 while len(idx)>3 and guard<20000:
  guard+=1; done=False
  for k in range(len(idx)):
   i0,i1,i2=idx[k-1],idx[k],idx[(k+1)%len(idx)]; a,c,d=pts[i0],pts[i1],pts[i2]
   cr=cross(a,c,d)
   if cr<-1e-9: continue
   if cr>1e-9 and any(strict_inside(pts[j],a,c,d) for j in idx if j not in (i0,i1,i2)): continue
   if cr>1e-9: b.tri(mat,b.P(a,h),b.P(c,h),b.P(d,h))
   idx.pop(k); done=True; break
  if not done: break
 if len(idx)==3:
  a,c,d=[pts[i] for i in idx]; b.tri(mat,b.P(a,h),b.P(c,h),b.P(d,h))
 b.walls(h+0.35,h,mat,b._offset(0.22))
