#!/usr/bin/env python3
"""MANUAL 96000122 Rose City Garage: Sec7+photos. 1910 1-story brick 100x100,
two 50ft bays, west facade central auto door per bay flanked by 2 segmental-arch
windows each side, stepped gables over bays, corbelled string course, flat roof."""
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
 {'gersId':'c5985a9e-9a7c-40cc-9b78-886fcae1543c','version':1,
  'outline':[[-122.6918591,45.5242229],[-122.692202,45.5242169],[-122.6921924,45.523941],[-122.6918249,45.5239483],[-122.691805,45.5239488],[-122.6918101,45.5240534],[-122.6918126,45.5241137],[-122.6918171,45.5242234],[-122.6918591,45.5242229]]},
]
footprints.use(FOOTPRINTS, name='Rose City Electric Automobile Garage')
from _oregon_helpers import T,panels,band
from _oregon_finish import finish
b=B('96000122',wall=(0.52,0.32,0.24),roof=(0.3,0.27,0.25),trim=(0.82,0.78,0.7),accent=(0.45,0.27,0.2))
b.walls(5.7);band(b,4.9,5.15,'accent');band(b,5.55,5.85,'trim')
# west facade edge1: windows + two wide auto doors (ts along edge)
panels(b,1,8,1.2,3.9,1.35,arch=True,ts=[0.07,0.15,0.35,0.43,0.57,0.65,0.85,0.93])
panels(b,1,2,0.05,3.7,3.6,doors=(0,1),ts=[0.25,0.75])
panels(b,0,5,1.4,3.8,1.2,arch=True);panels(b,2,5,1.4,3.8,1.2,arch=True)  # north/south sparse
# stepped gables over each bay on west parapet
for y in (-7.6,7.6):
 t=T(b,-22.4,y,0);t.box(0,0,5.7,6.7,0.7,9.0,'wall');t.box(0,0,6.7,7.35,0.7,5.2,'wall')
b.flat_roof(5.7)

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
_ir_roof(5.78);band(b,5.7,6.15,'accent',off=0.22)
finish(b,5.7,7.35,evidence='Sec7+photos: 1910 one-story brick 100x100ft, two 50ft bays; west facade wide auto doorway centre of each bay flanked by two segmental-arch windows/side, stuccoed keystoned lintels, stepped gables over bays, corbelled string course, built-up flat roof.',gaps='Openings modelled in historic (pre-infill) form per nomination rehabilitation intent; side/rear windows sparse in photos.',az=250)
