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
 {'gersId':'1bfe216f-7067-4dff-88dd-adca2498dbaa','version':1,
  'outline':[[-122.6979529,45.5328381],[-122.6979436,45.5328382],[-122.6979418,45.5327867],[-122.6978898,45.5327876],[-122.6978893,45.5327747],[-122.69785,45.5327753],[-122.6978504,45.5327883],[-122.6977989,45.5327892],[-122.6978007,45.5328409],[-122.6977921,45.532841],[-122.6977953,45.5329309],[-122.6979561,45.5329282],[-122.6979529,45.5328381]]},
]
footprints.use(FOOTPRINTS, name='Stokes, Francis Marion, Fourplex')
from _oregon_helpers import T,panels,band
from _oregon_finish import finish

"""MANUAL Stokes Fourplex: buff stucco Moorish/Mediterranean, flat parapet, tile hoods, Moorish entry arch, tripartite front, curved side porches, balconets."""
b=B('96000121',wall=(0.88,0.82,0.72),roof=(0.62,0.32,0.22),trim=(0.94,0.9,0.82),accent=(0.55,0.3,0.2))
b.walls(7.9);band(b,7.45,8.05,'trim',off=0.18)
panels(b,2,2,0.9,3.2,1.7);panels(b,6,2,0.9,3.2,1.7)
panels(b,2,2,4.6,7.0,1.0,arch=True);panels(b,6,2,4.6,7.0,1.0,arch=True)
panels(b,4,1,0.2,3.3,1.3,arch=True,doors=(0,));panels(b,4,2,4.8,7.0,0.75,arch=True)
t=T(b,0.65,-6.15,0);t.slab(0,0,3.6,1.1,3.65,'roof')
for e in (1,7,9,11):
 panels(b,e,3,0.9,3.1,1.0);panels(b,e,3,4.6,6.9,1.0,arch=(e in (1,7)))
panels(b,10,4,0.9,3.1,1.0);panels(b,10,4,4.6,6.9,1.0)
for x in (-5.6,6.7):
 t=T(b,x,-1.7,0);t.walls(0,0,1.2,3.4,6.8,0,'wall');t.slab(0,0,1.5,3.7,3.5,'roof');t.slab(0,0,1.5,3.7,6.95,'roof')
b.flat_roof(7.85)
b.box('accent',-5.2,3.5,7.9,9.4,0.8,0.8)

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
_ir_roof(8.02);band(b,7.8,8.25,'accent',off=0.24)
finish(b,7.9,9.4,evidence='Sec7+photos: 1926 2-story+basement buff stucco fourplex 40x48ft, Moorish entry arch porch, tile shed hoods, arched 2nd windows tile accents, twisted-column double lunette over entry, tripartite ground front windows, curved side porch enclosures + half-round balconets, flat parapet roof.',gaps='Curved porch enclosures/balconets approximated rectilinear; rear garage not in footprint.',az=185)
