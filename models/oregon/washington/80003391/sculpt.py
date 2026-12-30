#!/usr/bin/env python3
"""MANUAL 80003391 Rice-Gates: Sec7+photos read/viewed. 1890 Second Empire,
L-plan, high brick basement, shiplap, straight mansard w/ arched dormers
(2N/2W/2E/3S), 3 porches, paired round-arch windows, 2 brick chimneys."""
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
import sys,math
from pathlib import Path
sys.path.insert(0,str((_REPO / 'pipeline/manual')))
from footprint_builder import B
import footprints
FOOTPRINTS=[
 {'gersId':'7916793d-6f23-48a3-b385-ee80ee8986b6','version':1,
  'outline':[[-122.9859939,45.5173936],[-122.9859941,45.5174171],[-122.9860599,45.5174176],[-122.98606,45.5174135],[-122.9860834,45.5174137],[-122.9860846,45.5173342],[-122.9860587,45.5173341],[-122.9860588,45.5173296],[-122.9860023,45.5173292],[-122.986002,45.5173155],[-122.9859414,45.5173151],[-122.9859412,45.5173301],[-122.9859156,45.5173299],[-122.9859151,45.517393],[-122.9859939,45.5173936]]},
]
footprints.use(FOOTPRINTS, name='Rice-Gates House')
from _oregon_helpers import T,panels,band
from _oregon_finish import finish
b=B('80003391',wall=(0.76,0.7,0.6),roof=(0.3,0.27,0.24),trim=(0.9,0.86,0.78),accent=(0.5,0.3,0.22))
b.walls(1.5,0,'accent',b._offset(0.05))  # brick basement
b.walls(4.7);band(b,4.45,4.7,'trim')
panels(b,13,2,1.9,3.9,1.0,arch=True);panels(b,1,1,1.9,3.9,1.0,arch=True,doors=(0,))  # north paired + entry
panels(b,4,3,1.9,3.9,0.95,arch=True)  # west singles
panels(b,12,2,1.9,3.9,1.0,arch=True);panels(b,9,2,1.9,3.9,1.0,arch=True)  # east/south paired
# mansard: steep tapered roof walls + flat top
b.walls(7.7,4.7,'roof',b._offset(-1.1));b.flat_roof(7.7)
for e,c in [(13,2),(4,2),(12,2),(9,3)]: panels(b,e,c,5.15,6.85,0.85,arch=True)  # dormers on mansard face
b.porch(13,width_frac=0.9,h=3.3,depth=1.9)  # north porch in L inner angle approx
b.porch(4,width_frac=0.92,h=3.3,depth=1.8)  # west full-length porch
b.porch(9,width_frac=0.85,h=3.2,depth=1.5)  # south glassed sun porch
b.chimney(-2.5,1.5,9.0);b.chimney(3.5,-2.0,9.0)

# --- Independent review (separate reviewer agent, tranche 8): largest-discrepancy fix ---
def _ir_roof(h,mat='roof',pts=None):
 pts=[list(p) for p in (pts or b.pts)]
 def _cr(o,a,c): return (a[0]-o[0])*(c[1]-o[1])-(a[1]-o[1])*(c[0]-o[0])
 if sum(pts[i][0]*pts[(i+1)%len(pts)][1]-pts[(i+1)%len(pts)][0]*pts[i][1] for i in range(len(pts)))<0: pts=pts[::-1]
 idx=list(range(len(pts))); guard=0
 def _in(p,a,c,d):
  return _cr(a,c,p)>=-1e-9 and _cr(c,d,p)>=-1e-9 and _cr(d,a,p)>=-1e-9
 while len(idx)>3 and guard<5000:
  guard+=1; done=False
  for k in range(len(idx)):
   i0,i1,i2=idx[k-1],idx[k],idx[(k+1)%len(idx)]; a,c,d=pts[i0],pts[i1],pts[i2]
   if _cr(a,c,d)<=1e-9: continue
   if any(_in(pts[j],a,c,d) for j in idx if j not in (i0,i1,i2)): continue
   b.tri(mat,b.P(a,h),b.P(c,h),b.P(d,h)); idx.pop(k); done=True; break
  if not done: break
 if len(idx)==3:
  a,c,d=[pts[j] for j in idx]; b.tri(mat,b.P(a,h),b.P(c,h),b.P(d,h))
def _ir_posts(e,count,h,off=1.8,h0=0.0,mat='trim',size=0.2,frac=0.92):
 a,c=b.edges()[e]; n,L=b.outward(a,c)
 for k in range(count):
  t=(0.5 if count==1 else (1-frac)/2+frac*k/(count-1))
  b.box(mat,a[0]+(c[0]-a[0])*t+n[0]*off,a[1]+(c[1]-a[1])*t+n[1]*off,h0,h,size,size)
def _ir_rail(e,h,off=1.8,frac=0.92,mat='trim'):
 a,c=b.edges()[e]; n,L=b.outward(a,c); t0,t1=(1-frac)/2,(1+frac)/2
 p=lambda t,hh:[a[0]+(c[0]-a[0])*t+n[0]*off,hh,-(a[1]+(c[1]-a[1])*t+n[1]*off)]
 b.quad(mat,p(t0,h-0.08),p(t1,h-0.08),p(t1,h),p(t0,h))
 b.quad(mat,p(t0,h-0.55),p(t1,h-0.55),p(t1,h-0.47),p(t0,h-0.47))
 _ir_posts(e,9,h,off=off,h0=h-0.85,mat=mat,size=0.09,frac=frac)
def _ir_dormer(e,along,h0,h1,w=1.9,depth=1.7):
 a,c=b.edges()[e]; n,L=b.outward(a,c)
 cx=a[0]+(c[0]-a[0])*along-n[0]*depth*0.35; cy=a[1]+(c[1]-a[1])*along-n[1]*depth*0.35
 yaw=math.degrees(math.atan2(c[1]-a[1],c[0]-a[0])); t=T(b,cx,cy,yaw)
 t.walls(0,0,w,depth,h1,h0,'wall'); t.gable(0,0,w,depth,h1,h1+0.85,axis='v')
 face='+v' if n[0]*t.V[0]+n[1]*t.V[1]>0 else '-v'; t.row(face,0,0,w,depth,1,h0+0.25,h1-0.2,0.85)
_lo=b._offset(0.02);_hi=b._offset(-1.15)
for _i in range(len(_lo)):
 _a,_c=_lo[_i],_lo[(_i+1)%len(_lo)];_d,_e=_hi[(_i+1)%len(_hi)],_hi[_i]
 b.quad('roof',b.P(_a,4.7),b.P(_c,4.7),b.P(_d,7.7),b.P(_e,7.7))
_ir_posts(13,4,3.3,off=1.85,size=0.18)
finish(b,4.7,9.0,evidence='Sec7+photos: 1890 Second Empire L-plan, high brick basement, shiplap, straight mansard encompassing 3/4 of 2nd floor, arched dormers 2N/2W/2E/3S, north+west+south porches, round-arch paired windows, 2 interior brick chimneys, lozenge shingles.',gaps='Porch bases/balustrades simplified; mansard taper approximated from footprint offset.',az=140)
