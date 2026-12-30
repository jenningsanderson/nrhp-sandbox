#!/usr/bin/env python3
"""MANUAL 98000213 Stevens Bldg: Sec7+photos. 12-story retail base, rusticated
2nd Chicago windows, 8-story grey-tan brick shaft paired windows, terra-cotta
top2 pilasters/spandrels, modillioned entablature cornice."""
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
 {'gersId':'a5e166bd-2b3c-4b17-b273-f53f72f3526b','version':1,
  'outline':[[-122.6803771,45.5209914],[-122.6805202,45.5207292],[-122.6803308,45.5206784],[-122.6801876,45.5209406],[-122.6802094,45.5209464],[-122.6803771,45.5209914]]},
]
footprints.use(FOOTPRINTS, name='Stevens Building')
from _oregon_helpers import T,panels,band
from _oregon_finish import finish
b=B('98000213',wall=(0.72,0.64,0.54),roof=(0.42,0.39,0.36),trim=(0.91,0.87,0.79),accent=(0.6,0.52,0.43))
b.walls(45.6);b.walls(7.2,0,'trim',b._offset(0.1));b.walls(45.6,38.0,'trim',b._offset(0.08))
band(b,7.2,7.8,'trim');band(b,38.0,38.6,'trim');band(b,44.7,45.9,'trim',off=0.4)
for e,c in [(0,6),(1,3),(2,6),(4,3)]:
 panels(b,e,c,0.2,5.8,1.9,doors=(c//2,) if e in (0,4) else ())
 panels(b,e,c,8.4,10.6,1.5)
 for s in range(8): panels(b,e,c,12.2+s*3.3,14.4+s*3.3,1.25)
 for s in range(2): panels(b,e,c,39.4+s*3.3,41.9+s*3.3,1.35)
b.flat_roof(45.6)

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
_ir_roof(45.75);band(b,44.6,45.75,'trim',off=0.42)
finish(b,45.6,45.9,evidence='Sec7+photos: 12-story, retail base storefronts, rusticated superposed 2nd with Chicago windows, 8-story grey-tan brick shaft paired double-hung windows in bays, belt course + off-white terra-cotta top 2 stories with pilasters/decorated spandrels, bold modillioned entablature cornice.',gaps='1954 base remodel simplified; fire escape not modelled.',az=140)
