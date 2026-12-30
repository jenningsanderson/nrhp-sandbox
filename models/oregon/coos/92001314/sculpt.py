#!/usr/bin/env python3
"""MANUAL 92001314 Sherwood: Sec7+photos. Queen Anne 2.5-story shiplap, hip w/
multiple gables, large 3-story corner tower conical cap, encircling facade
porch turned posts, polygonal bays/oriels, 3 corbelled brick chimneys."""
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
 {'gersId':'fabab77a-be78-4738-b570-4cb1dfa03d36','version':5,
  'outline':[[-124.1862741,43.1735843],[-124.1864323,43.1735889],[-124.1864391,43.1734659],[-124.1862786,43.1734613],[-124.1862775,43.1734814],[-124.1862498,43.1734806],[-124.186248,43.1735141],[-124.1862779,43.173515],[-124.1862741,43.1735843]]},
]
footprints.use(FOOTPRINTS, name='Sherwood, A. J., House')
from _oregon_helpers import T,panels,band
from _oregon_finish import finish
b=B('92001314',wall=(0.82,0.78,0.69),roof=(0.36,0.32,0.29),trim=(0.92,0.89,0.82),accent=(0.52,0.33,0.25))
b.walls(7.2);band(b,3.55,3.8,'trim')
for e,c in [(0,4),(1,4),(2,4),(7,3)]:
 panels(b,e,c,1.0,3.2,1.05,doors=(1,) if e==0 else ());panels(b,e,c,4.2,6.5,1.0)
b.porch(0,width_frac=0.96,h=3.5,depth=2.2);b.porch(7,width_frac=0.9,h=3.5,depth=2.0)  # encircling porch N+E
t=T(b,-8.2,5.0,0);t.walls(0,0,4.4,4.4,10.4,0,'wall');t.pyramid(0,0,5.0,5.0,10.4,13.6)  # corner tower
for s in range(3): t.row('+v',0,0,4.4,4.4,2,1.1+s*3.1,3.1+s*3.1,0.9)
for x,y,yaw in [(-8,-3,90),(3.8,-2.5,0)]:
 t=T(b,x,y,yaw);t.walls(0,0,3.2,1.6,6.4,0,'wall');t.hip(0,0,3.2,1.6,6.4,7.4);t.row('+v',0,0,3.2,1.6,3,1.0,3.0,0.85);t.row('+v',0,0,3.2,1.6,3,4.1,6.1,0.85)
for x,y in [(-5,3),( -1,-3),(2,0)]: b.box('accent',x,y,7.0,10.8,0.9,0.9)
b.gable_roof(7.2,10.4,axis=[1,0],hip=True)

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
_ir_posts(0,7,3.5,off=2.15,size=0.2);_ir_rail(0,1.05,off=2.15);_ir_posts(7,5,3.5,off=1.95,size=0.2)
finish(b,7.2,13.6,evidence='Sec7+photos: Queen Anne 2.5-story shiplap, hip roof with multiple gables, large 3-story corner tower with conical cap, encircling facade porch with turned posts/balustrade, polygonal bays and oriels, three corbelled brick chimneys, dentil window heads.',gaps='Tower corner placed from photos relative to facade; spindlework simplified.',az=320)
