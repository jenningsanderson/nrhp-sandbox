#!/usr/bin/env python3
"""MANUAL 92001329 Sparta: Sec7+photos. 1911 2-story white glazed brick
American Renaissance, flat roof parapet heavy cornice, curved corner entry
Ionic pilasters/columns, storefronts, regularly spaced upper windows."""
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
 {'gersId':'2b064cbc-e9e5-4ea3-ad9e-714341d8ac83','version':2,
  'outline':[[-122.8704935,42.32754],[-122.8703381,42.327622],[-122.8705478,42.3278519],[-122.8707475,42.3277875],[-122.8705844,42.3275571],[-122.8705474,42.3275356],[-122.8705073,42.3275364],[-122.8704935,42.32754]]},
]
footprints.use(FOOTPRINTS, name='Sparta Building')
from _oregon_helpers import T,panels,band
from _oregon_finish import finish
b=B('92001329',wall=(0.9,0.87,0.8),roof=(0.42,0.39,0.36),trim=(0.95,0.92,0.86),accent=(0.62,0.56,0.48))
b.walls(9.6);band(b,5.2,5.7,'trim');band(b,9.0,9.9,'trim',off=0.35)
for e,c in [(0,5),(1,9),(3,6)]:
 panels(b,e,c,0.2,4.7,2.0,doors=(0,) if e==0 else ())
 panels(b,e,c,6.3,8.7,1.25)
# curved corner entry approx at SW corner of footprint
t=T(b,-3.4,-8.6,35);t.walls(0,0,5.2,2.2,9.6,0,'trim');t.row('-v',0,0,5.2,2.2,1,0.1,4.8,2.2,'door');t.row('-v',0,0,5.2,2.2,3,6.3,8.7,1.1)
for x,y in [(-5.6,-9.6),(-1.2,-9.6)]: b.box('trim',x,y,0,5.2,0.55,0.55)  # Ionic columns approx
band(b,9.6,9.95,'trim',off=0.18)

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
_ir_roof(9.72);band(b,9.55,10.0,'trim',off=0.32)
finish(b,9.6,9.9,evidence='Sec7+photos: 2-story white-glazed brick American Renaissance, flat roof parapet + heavy cornice, curved corner entry recessed with Ionic pilasters/twin columns, storefronts with transom band, regularly spaced upper windows, south 63ft/4 bays, west longer facade.',gaps='Curved corner approximated with angled entry volume on footprint corner; radio towers (later) not modelled.',az=215)
