#!/usr/bin/env python3
"""MANUAL 91001554 Selling Bldg: Sec7+photos. 1910 12-story, cream terra-cotta
base (lower 3), buff brick shaft, Florentine paired round-arch windows in large
arch frames top 2 stories, modillion terra-cotta cornice, wide windows."""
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
 {'gersId':'f839a631-eef2-4454-bdae-fc5ecfeaaff7','version':1,
  'outline':[[-122.6788751,45.5194502],[-122.6785983,45.5193788],[-122.6784206,45.5197168],[-122.6786726,45.5197818],[-122.6786974,45.5197882],[-122.6788751,45.5194502]]},
]
footprints.use(FOOTPRINTS, name='Selling Building')
from _oregon_helpers import T,panels,band
from _oregon_finish import finish
b=B('91001554',wall=(0.82,0.74,0.6),roof=(0.4,0.37,0.34),trim=(0.92,0.88,0.79),accent=(0.55,0.47,0.38))
b.walls(45.0);b.walls(10.5,0,'trim',b._offset(0.12));band(b,10.5,11.1,'trim');band(b,37.2,37.8,'trim');band(b,44.2,45.4,'trim',off=0.35)
for e,c in [(0,5),(1,8),(2,5),(4,8)]:
 panels(b,e,c,0.2,4.2,1.7,doors=(c//2,) if e in (1,2) else ())
 for s in range(1,10): panels(b,e,c,1.2+s*3.55,3.3+s*3.55,1.25)
 for s in (10,11): panels(b,e,c,1.2+s*3.55,3.6+s*3.55,1.45,arch=True)  # Florentine arches
b.flat_roof(45.0)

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
_ir_roof(45.55);band(b,44.55,45.55,'trim',off=0.42)
finish(b,45.0,45.4,evidence='Sec7+photos: 12-story Doyle building, cream terra-cotta lower 3 floors, buff Normandy brick shaft, wide equally-spaced windows, Florentine paired round-headed windows within larger arches at top 2 stories, terra-cotta modillion cornice.',gaps='Light court west not in footprint; storefront simplified.',az=40)
