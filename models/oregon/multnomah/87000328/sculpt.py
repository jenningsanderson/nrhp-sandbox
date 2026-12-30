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
 {'gersId':'be50734e-e307-4e7d-b6fe-4145ddb62c0d','version':1,
  'outline':[[-122.69485,45.5210189],[-122.6945127,45.5209297],[-122.6944637,45.5210222],[-122.6944778,45.5210259],[-122.6943845,45.5212024],[-122.6944269,45.5212134],[-122.6943922,45.5212788],[-122.6945701,45.521325],[-122.6946143,45.521242],[-122.6945831,45.5212339],[-122.6946468,45.5211145],[-122.6946566,45.5211171],[-122.6946735,45.5210855],[-122.6947971,45.5211179],[-122.69485,45.5210189]]},
]
footprints.use(FOOTPRINTS, name='Town Club, The')
from _oregon_helpers import T,panels,band
from _oregon_finish import finish

"""MANUAL Town Club: Mediterranean brick U-plan terrace, low hipped red tile, Salmon 87ft facade, paired casements blind arches ground/shuttered upper, diamond frieze."""
b=B('87000328',wall=(0.6,0.42,0.34),roof=(0.62,0.3,0.2),trim=(0.88,0.82,0.72),accent=(0.42,0.3,0.24))
b.walls(9.2);band(b,3.0,3.3,'trim');band(b,6.1,6.4,'trim');band(b,8.75,9.2,'accent',off=0.18)
for e,c in [(0,7),(3,6),(5,2),(6,4),(9,4),(12,3),(13,3)]:
 panels(b,e,c,0.8,2.85,1.15,arch=True,doors=(c//2,) if e==0 else ())
 panels(b,e,c,3.7,5.9,1.1);panels(b,e,c,6.7,8.6,1.05)
for ox,oy,su,sv in [(-7,-16,20,8),(11,0,7.5,22),(4,15,12,7)]:
 t=T(b,ox,oy,-20);t.hip(0,0,su,sv,9.2,10.85)
t=T(b,-9.0,1.5,-20);t.slab(0,0,13,9,0.35,'trim')
t=T(b,-2.0,-13.5,-20);t.slab(0,0,7,2.2,3.3,'trim')
b.box('accent',12.5,12.5,10.2,12.6,0.9,0.9)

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
band(b,8.8,9.35,'accent',off=0.22)
finish(b,9.2,12.6,evidence='Sec7+photos: 1931 Mediterranean 3-story split-level brick U-shaped arms enclosing west terrace, Salmon facade 87ft east elevation ~120ft, low hipped red clay tile roof copper gutters, paired 4-pane casements ground with raised rounded blind arches fan brick tympanum, shuttered upper windows plain heads stretcher course, diamond-pattern brick frieze, garden terrace.',gaps='Split levels/terrace levels simplified; footprint U notch kept, detached garage not modelled.',az=160)
