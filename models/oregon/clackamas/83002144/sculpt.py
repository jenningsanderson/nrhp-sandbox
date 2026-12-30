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
 {'gersId':'59ca8471-313f-4b5f-aeda-1e10410abeee','version':1,
  'outline':[[-122.5934973,45.3533938],[-122.593525,45.3534067],[-122.5935437,45.3533868],[-122.5935615,45.3533947],[-122.5935915,45.3533626],[-122.5934502,45.3532936],[-122.5934478,45.3532959],[-122.593428,45.353287],[-122.5933701,45.3533415],[-122.5933932,45.3533523],[-122.5933831,45.3533626],[-122.5934798,45.3534108],[-122.5934973,45.3533938]]},
]
footprints.use(FOOTPRINTS, name='Storey, George Lincoln, House')
from _oregon_helpers import T,panels,band
from _oregon_finish import finish

"""MANUAL Storey: Queen Anne 2-story, weatherboard ground/shingle upper flared, steep front gable loggia, temple portico, dentils, bays, rear lateral gable+lean-tos."""
b=B('83002144',wall=(0.72,0.62,0.5),roof=(0.36,0.3,0.26),trim=(0.9,0.85,0.76),accent=(0.55,0.42,0.32))
b.walls(5.9);band(b,2.95,3.2,'accent',off=0.16);band(b,5.55,5.9,'trim',off=0.2)
for e,c in [(3,2),(4,5),(6,3),(9,4)]:
 panels(b,e,c,0.8,2.7,0.85);panels(b,e,c,3.6,5.5,0.85)
b.gable_roof(5.9,8.6,axis=[0.9,-0.44])
t=T(b,-6.4,2.6,-26);t.walls(0,0,4.6,6.4,8.6,5.2,'accent');t.gable(0,0,4.6,6.4,8.6,10.6,axis='u')
t.row('-u',0,0,4.6,6.4,3,5.7,8.2,1.05,arch=True)
t=T(b,-4.6,-0.6,-26);t.slab(0,0,3.4,4.6,3.35,'roof');t.gable(0,0,3.4,4.6,3.35,4.55,axis='u')
for du,dv in [(-1.5,-2.1),(-1.5,2.1)]: t.box(du,dv,0,3.2,0.18,0.18,'trim')
t=T(b,3.8,3.4,-26);t.walls(0,0,3.2,2.2,2.9,0,'wall');t.slab(0,0,3.6,2.6,3.15,'roof')
b.box('accent',5.6,-4.6,7.5,10.0,0.75,0.75)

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
t=T(b,-6.4,2.6,-26);t.box(-2.35,0,5.25,6.05,0.14,6.2,'trim');t.box(-1.6,-2.1,0,3.2,0.24,0.24,'trim');t.box(-1.6,2.1,0,3.2,0.24,0.24,'trim')
finish(b,5.9,10.6,evidence='Sec7+photos: Queen Anne 2-story balloon frame faces west, weatherboard ground/shingle upper flared base, steep offset front gable sheltering 2nd loggia round-arch outer bays, temple-front portico, dentil frieze/pilasters, polygonal north bay + rectilinear south bay, rear lateral gable + lean-tos, corbeled kitchen chimney.',gaps='Diagonal footprint incl lean-tos; loggia/portico placed on NW front, ornament simplified.',az=300)
