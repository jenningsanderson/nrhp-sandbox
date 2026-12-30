#!/usr/bin/env python3
"""MANUAL 96001048 Stange: Sec7+photos. Colonial Revival 2-story side-gable
37x59 axis N-S, pedimented gable ends roundels, east bowed Doric portico +
pedimented bay above, west porte-cochere coupled Doric + 2 tall outside
chimneys, arched dormers east, north 2-story sunroom."""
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
 {'gersId':'46695797-63aa-4529-9c2b-c26d8cf551ab','version':4,
  'outline':[[-118.1048504,45.3264644],[-118.1048516,45.3262935],[-118.104696,45.326293],[-118.1046949,45.3264658],[-118.104719,45.3264658],[-118.1047187,45.3265062],[-118.1048233,45.3265065],[-118.1048236,45.3264643],[-118.1048504,45.3264644]]},
]
footprints.use(FOOTPRINTS, name='Stange, August J., House')
from _oregon_helpers import T,panels,band
from _oregon_finish import finish
def dormer(b,x,y,yaw):
 t=T(b,x,y,yaw);t.walls(0,0,1.7,1.5,8.3,6.6,'wall');t.gable(0,0,1.7,1.5,8.3,9.2,axis='v');t.row('+v',0,0,1.7,1.5,1,7.0,8.15,0.8,arch=True)
b=B('96001048',wall=(0.89,0.86,0.79),roof=(0.34,0.31,0.28),trim=(0.95,0.93,0.88),accent=(0.52,0.33,0.25))
b.walls(6.8);band(b,6.45,6.8,'trim')
panels(b,2,6,0.9,3.4,1.15,doors=(2,3));panels(b,2,6,4.2,6.3,1.1)  # east front
panels(b,0,6,0.9,3.4,1.15,doors=(2,3));panels(b,0,6,4.2,6.3,1.1)  # west
panels(b,1,3,0.9,3.4,1.1);panels(b,1,3,4.2,6.3,1.05);panels(b,5,3,0.9,3.4,1.1);panels(b,5,3,4.2,6.3,1.05)
b.porch(2,width_frac=0.34,h=3.7,depth=2.6)  # east bowed portico approx
t=T(b,7.6,-6.2,0);t.slab(0,0,2.6,6.4,3.95,'trim');t.box(1.25,0,3.95,4.75,0.12,6.4,'trim')  # deck above
b.porch(0,width_frac=0.42,h=3.9,depth=3.4)  # west porte-cochere
for y in (-11.5,-1.0): b.box('accent',-6.1,y,0,10.8,1.25,1.25)  # tall outside chimneys flanking
dormer(b,4.6,-12.5,0);dormer(b,4.6,0.5,0)
t=T(b,0.8,5.6,0);t.walls(0,0,7.6,4.4,6.2,0,'wall');t.hip(0,0,7.6,4.4,6.2,7.6)  # north sunroom
t.row('+v',0,0,7.6,4.4,5,0.9,2.9,1.1);t.row('+v',0,0,7.6,4.4,5,3.9,5.8,1.1)
b.gable_roof(6.8,9.9,axis=[0,1])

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
_ir_posts(0,4,3.9,off=2.5,size=0.26,frac=0.55)
t=T(b,8.9,-6.2,0);t.box(0,0,3.95,4.7,0.14,6.4,'trim')
finish(b,6.8,10.8,evidence='Sec7+photos: Colonial Revival 2-story side-gabled 37x59ft axis N-S, pedimented gable ends with roundels, east bowed Doric portico with pedimented bay/deck above, west rectangular porte-cochere coupled Doric columns flanked by two tall outside brick chimneys, arched dormers east, north 2-story sunroom step-down roof.',gaps='Footprint includes sunroom/porte-cochere zone; bowed portico approximated straight.',az=35)
