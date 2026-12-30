#!/usr/bin/env python3
"""MANUAL 94001219 Shipley: Sec7+photos. 1926 English Arts&Crafts 2.5-story
rectangular 35x38, stucco lower/wood-shingle upper, steep multi-gabled wood
shingle roof, north balcony+small brick porch, east chimney, multi-pane sash."""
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
 {'gersId':'f15b96c0-2b91-41b3-9551-2f016e27815e','version':2,
  'outline':[[-123.0468174,44.9240294],[-123.0468159,44.9241419],[-123.0469654,44.9241429],[-123.0469663,44.9240727],[-123.0469735,44.9240727],[-123.046974,44.9240376],[-123.0469668,44.9240375],[-123.046967,44.9240209],[-123.0469316,44.9240207],[-123.0469314,44.9240301],[-123.0468174,44.9240294]]},
]
footprints.use(FOOTPRINTS, name='Shipley, U. G., House and Garden')
from _oregon_helpers import T,panels,band
from _oregon_finish import finish
b=B('94001219',wall=(0.86,0.82,0.74),roof=(0.42,0.36,0.3),trim=(0.92,0.89,0.82),accent=(0.58,0.44,0.34))
b.walls(6.4);b.walls(6.4,3.4,'accent',b._offset(0.05))  # shingle upper
panels(b,1,4,1.0,3.0,1.1,doors=(1,));panels(b,1,4,4.1,6.0,1.05)  # north front
panels(b,0,3,1.0,3.0,1.05);panels(b,0,3,4.1,6.0,1.0);panels(b,9,3,1.0,3.0,1.05);panels(b,9,3,4.1,6.0,1.0)
b.porch(1,width_frac=0.26,h=3.2,depth=1.4)
t=T(b,2.4,9.9,0);t.slab(0,0,3.4,1.4,3.65,'trim');t.box(0,0.65,3.65,4.45,3.4,0.1,'trim')  # north balcony
t=T(b,-1.5,4.0,0);t.gable(0,0,6.0,8.0,6.4,8.6,axis='v')  # cross gable tier
b.box('accent',8.5,3.0,0,10.6,1.15,1.15)  # prominent east chimney
b.gable_roof(6.4,10.0,axis=[0,1])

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
_ir_dormer(0,0.5,6.45,8.0,w=2.6,depth=2.0)
finish(b,6.4,10.6,evidence='Sec7+photos: English Arts&Crafts 2.5-story rectangular 35x38ft, stucco with wood-shingle upper, steep pitched multi-gabled wood-shingle roof, north small balcony + brick front porch, prominent east chimney, multi-paned windows, garage under home.',gaps='Multi-gable roof approximated with cross-gable tier over footprint gable.',az=160)
