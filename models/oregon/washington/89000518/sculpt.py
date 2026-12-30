#!/usr/bin/env python3
"""MANUAL 89000518 Shorey: Sec7+photos. 2-story cross-gabled, gambrel front
volume, steep side/back gables, Eastlake wrap porch S+E spindle brackets,
patterned diamond/fishscale shingles in front gable, shiplap, corbelled chimney."""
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
 {'gersId':'e0fd52b7-3b90-43c0-a987-9eb376ac4dd3','version':1,
  'outline':[[-122.9752569,45.522464],[-122.9752507,45.5225416],[-122.9753018,45.5225436],[-122.9753003,45.5225631],[-122.9753975,45.522567],[-122.9754008,45.5225261],[-122.9753438,45.5225239],[-122.9753441,45.5225197],[-122.9753575,45.5225202],[-122.9753677,45.5223926],[-122.9752515,45.522388],[-122.9752454,45.5224635],[-122.9752569,45.522464]]},
]
footprints.use(FOOTPRINTS, name='Shorey, Charles, House')
from _oregon_helpers import T,panels,band
from _oregon_finish import finish
b=B('89000518',wall=(0.85,0.82,0.74),roof=(0.35,0.32,0.29),trim=(0.93,0.9,0.84),accent=(0.55,0.42,0.32))
b.walls(6.2);band(b,5.85,6.2,'trim')
panels(b,9,3,0.95,3.1,1.05,doors=(2,));panels(b,9,2,4.1,5.9,1.0)  # south front, paired upper offset
panels(b,10,4,0.95,3.1,1.05);panels(b,10,4,4.1,5.9,1.0)
panels(b,4,3,0.95,3.1,1.0);panels(b,4,3,4.1,5.9,0.95);panels(b,0,2,0.95,3.1,1.0)
b.porch(9,width_frac=0.96,h=3.35,depth=2.0);b.porch(10,width_frac=0.55,h=3.35,depth=1.8)  # wrap porch
# gambrel front (south volume): tapered roof band + patterned gable panel
t=T(b,0.3,-8.0,0);t.walls(0,0,8.6,8.2,8.0,6.2,'roof');t.gable(0,0,8.6,8.2,8.0,9.6,axis='v')
t.panel(0,-4.1,0,-1,6.6,8.6,2.2,'accent')
t2=T(b,-1.0,3.5,0);t2.gable(0,0,11.0,8.0,6.2,9.3,axis='u')  # cross gable
b.box('accent',0.2,-1.0,7.5,10.6,0.95,0.95)  # remaining corbelled chimney
b.gable_roof(6.2,9.4,axis=[0,1])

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
_ir_posts(9,5,3.35,off=1.95,size=0.18);_ir_posts(10,3,3.35,off=1.75,size=0.18,frac=0.5);b.face_openings(9,2,4.1,5.9,1.0)
finish(b,6.2,10.6,evidence='Sec7+photos: 2-story cross-gabled (stem 20x40, cross 26x13), gambrel-roofed facade volume + steep side/back gables, Eastlake wrap-around porch with spindle brackets, patterned diamond/fishscale shingles above front 2nd windows, shiplap, deep frieze, one remaining corbelled brick chimney.',gaps='Gambrel approximated by tapered south volume + gable cap.',az=320)
