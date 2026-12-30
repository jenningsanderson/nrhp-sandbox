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
 {'gersId':'07f576fa-0699-4f07-9cd9-1a9c0230afd2','version':1,
  'outline':[[-122.7831889,45.4144008],[-122.7831887,45.4144637],[-122.7833239,45.414464],[-122.7833242,45.4144011],[-122.7831889,45.4144008]]},
]
footprints.use(FOOTPRINTS, name='Tigard, John W., House')
from _oregon_helpers import T,panels,band
from _oregon_finish import finish

"""MANUAL Tigard: Eastlake frame 25x41, 45deg front gable shingle bullseye, white/red, east bay+porch hip roof, south bay, central corbelled chimney."""
b=B('79003739',wall=(0.9,0.88,0.84),roof=(0.36,0.32,0.3),trim=(0.55,0.18,0.14),accent=(0.62,0.55,0.48))
b.walls(3.7);band(b,3.35,3.7,'trim',off=0.16)
panels(b,0,3,0.7,3.1,0.95,doors=(2,));panels(b,3,4,0.7,3.1,0.95)
panels(b,1,4,0.7,3.1,0.95);panels(b,2,2,0.7,3.1,0.95)
b.gable_roof(3.7,7.7,axis=[1,0])
t=T(b,4.55,1.9,0);t.walls(0,0,1.5,3.2,3.3,0,'wall');t.hip(0,0,1.5,3.2,3.3,4.2);t.row('+u',0,0,1.5,3.2,2,0.8,3.0,0.8)
b.porch(0,width_frac=0.42,h=3.35,depth=1.6)
t=T(b,-1.0,-3.35,0);t.walls(0,0,3.4,1.3,3.3,0,'wall');t.slab(0,0,3.8,1.7,3.55,'roof');t.row('-v',0,0,3.4,1.3,3,0.8,3.0,0.8)
t=T(b,4.25,0.7,0);t.box(0,0,5.6,6.25,0.14,0.65,'trim')
b.box('accent',-1.1,0.7,6.4,8.5,0.8,0.8)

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
_ir_posts(0,3,3.25,off=1.7,size=0.18,frac=0.55);b.face_openings(1,1,5.2,6.35,0.85,arch=True)
finish(b,3.7,8.5,evidence='Sec7+photos: Eastlake frame house 25x41ft incl rear lean-to, 45-degree shingled front gable variegated shingles bulls-eye window acroterion, drop siding white body dark red trim, rectangular window bays south+east 4 sash each, east hip roof over bay extending to raised NE porch turned posts, central brick stove chimney corbelled cap.',gaps='Footprint 74m2 smaller than 25x41ft plan, lean-to/bays approximated at edges.',az=95)
