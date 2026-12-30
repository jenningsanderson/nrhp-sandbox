#!/usr/bin/env python3
"""MANUAL 82003755 Sholes: Sec7+photos. 1909 Craftsman/Georgian 2.5-story,
gable roof shingle-clad ends, bold eave on outriggers, symmetrical north facade
segmental-arch portico, central 2-bay shed dormer, clinker chimneys E+W, pergola E."""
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
 {'gersId':'a40b730b-1989-4531-81b5-1fb10d439bb8','version':1,
  'outline':[[-123.0521929,45.5189585],[-123.052193,45.5190576],[-123.05238,45.5190575],[-123.0523799,45.5189584],[-123.0521929,45.5189585]]},
]
footprints.use(FOOTPRINTS, name='Sholes, Albert S., House')
from _oregon_helpers import T,panels,band
from _oregon_finish import finish
b=B('82003755',wall=(0.85,0.82,0.75),roof=(0.36,0.33,0.3),trim=(0.93,0.9,0.84),accent=(0.48,0.3,0.22))
b.walls(6.7);band(b,6.35,6.7,'trim')
panels(b,1,5,0.95,3.2,1.2,doors=(2,));panels(b,1,5,4.1,6.2,1.1)  # symmetrical north
panels(b,3,4,0.95,3.2,1.1);panels(b,3,4,4.1,6.2,1.05)
panels(b,0,3,0.95,3.2,1.05);panels(b,0,3,4.1,6.2,1.0);panels(b,2,3,0.95,3.2,1.05);panels(b,2,3,4.1,6.2,1.0)
b.porch(1,width_frac=0.24,h=3.6,depth=1.7)  # segmental-arch portico approx
panels(b,1,3,4.6,5.9,0.6,ts=[0.44,0.5,0.56])  # stairhall casements above portico
d=T(b,-1.5,5.4,0);d.walls(0,0,4.6,2.2,8.3,6.6,'wall');d.slab(0,0,5.2,2.8,8.55,'roof');d.row('+v',0,0,4.6,2.2,2,7.0,8.15,0.9)  # shed dormer
b.box('accent',6.3,1.0,0,10.4,1.15,1.15)  # east outside clinker chimney
b.box('accent',-5.5,1.0,6.5,10.2,0.95,0.95)  # west inside chimney
b.gable_roof(6.7,9.8,axis=[1,0])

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
_ir_posts(1,2,3.6,off=1.65,size=0.26,frac=0.2)
t=T(b,-1.5,7.9,0);t.gable(0,0,3.6,1.9,3.6,4.55,axis='v')
finish(b,6.7,10.4,evidence='Sec7+photos: 2.5-story Craftsman/Georgian, gable roof with shingle-clad eaveless ends + bold outrigger eave, strict symmetrical north facade, segmental-arched pedimented portico, 3 stairhall casements, central 2-bay shed dormer, clinker chimneys (east outside + west inside), east pergola.',gaps='SW maid/sunroom wing not distinct in rectangular footprint; pergola simplified.',az=150)
