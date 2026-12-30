#!/usr/bin/env python3
"""MANUAL 97000585 Henry Clay Smith: Sec7+photos. 1.5-story stucco 40x44,
side-gable main + south ell, jerkin-head roofs, long shed dormers front/rear,
central north pedimented portico, gable-end verandas balustraded decks, west chimney."""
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
 {'gersId':'8360ea86-b892-44e8-b6fe-ac4a790a4ab8','version':4,
  'outline':[[-123.3982808,43.1313662],[-123.3982395,43.1313678],[-123.3982366,43.1313248],[-123.3980825,43.1313305],[-123.3980856,43.1313754],[-123.398047,43.1313768],[-123.3980527,43.1314588],[-123.3982571,43.1314513],[-123.398255,43.13142],[-123.3982844,43.131419],[-123.3982808,43.1313662]]},
]
footprints.use(FOOTPRINTS, name='Smith, Henry Clay, House')
from _oregon_helpers import T,panels,band
from _oregon_finish import finish
b=B('97000585',wall=(0.88,0.84,0.75),roof=(0.38,0.34,0.3),trim=(0.94,0.91,0.85),accent=(0.52,0.34,0.26))
b.walls(4.0)
panels(b,6,5,1.0,3.3,1.25,doors=(2,));panels(b,2,4,1.0,3.3,1.15);panels(b,8,2,1.0,3.3,1.1);panels(b,4,2,1.0,3.3,1.1)
b.porch(6,width_frac=0.24,h=3.6,depth=1.8)  # north portico
b.porch(8,width_frac=0.8,h=3.4,depth=1.9);b.porch(4,width_frac=0.8,h=3.4,depth=1.9)  # gable-end verandas approx
for e in (6,2):
 a,c=b.edges()[e];n,L=b.outward(a,c);mx,my=(a[0]+c[0])/2,(a[1]+c[1])/2
 yaw=math.degrees(math.atan2(c[1]-a[1],c[0]-a[0]))
 t=T(b,mx-n[0]*0.4,my-n[1]*0.4,yaw);t.walls(0,0,L*0.78,1.6,6.1,4.1,'wall');t.slab(0,0,L*0.86,2.1,6.35,'roof')
 t.row('-v',0,0,L*0.78,1.6,6,4.6,5.9,0.85)  # continuous shed dormer, paired sash
b.box('accent',-7.9,0.5,0,8.6,1.05,1.05)  # west outside chimney through eave
b.gable_roof(4.0,7.8,axis=[1,0],hip=True)  # jerkin-head approx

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
_ir_posts(6,2,3.6,off=1.75,size=0.24,frac=0.2);_ir_rail(8,4.35,off=1.85,frac=0.78);_ir_rail(4,4.35,off=1.85,frac=0.78)
finish(b,4.0,8.6,evidence='Sec7+photos: 1.5-story stucco 40x44ft, side-gabled main + south ell lean-tos, jerkin-head gable roofs, long continuous shed dormers front/rear with paired sash, central north pedimented portico, gable-end verandas with balustraded decks, west outside brick chimney.',gaps='Footprint includes ell/lean-tos; jerkin heads approximated by hip ends.',az=150)
