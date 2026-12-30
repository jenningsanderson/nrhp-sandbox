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
 {'gersId':'bfacfd3a-1b1a-4a41-932e-110a5a5edab3','version':1,
  'outline':[[-122.7648446,45.3842865],[-122.764845,45.384296],[-122.7651386,45.3842902],[-122.7651362,45.3842316],[-122.765006,45.3842342],[-122.7650057,45.384221],[-122.7649507,45.384222],[-122.7649474,45.3841389],[-122.7648079,45.3841416],[-122.7648137,45.3842871],[-122.7648446,45.3842865]]},
]
footprints.use(FOOTPRINTS, name='Sweek, John, House')
from _oregon_helpers import T,panels,band
from _oregon_finish import finish

"""MANUAL Sweek: 2-story gable main block pedimented ends, balcony verandah east+south, 2-story west piazza under unbroken roof, west wing, corbelled chimneys."""
b=B('74001724',wall=(0.86,0.83,0.76),roof=(0.3,0.28,0.26),trim=(0.94,0.92,0.86),accent=(0.58,0.36,0.28))
b.walls(6.9);band(b,3.35,3.55,'trim');band(b,6.55,6.9,'trim',off=0.18)
panels(b,8,5,0.8,3.0,0.95,doors=(2,));panels(b,8,5,4.0,6.4,0.95)
panels(b,7,4,0.8,3.0,0.95);panels(b,7,4,4.0,6.4,0.95)
panels(b,1,7,0.8,3.0,0.95);panels(b,1,7,4.0,6.4,0.95)
panels(b,2,2,0.8,3.0,0.95);panels(b,2,2,4.0,6.4,0.95)
panels(b,6,3,0.8,3.0,0.95);panels(b,6,3,4.0,6.4,0.95)
t=T(b,4.85,-2.85,0);t.gable(0,0,11.4,16.9,6.9,10.5,axis='v')
t=T(b,-10.35,2.35,0);t.gable(0,0,10.6,6.9,6.2,8.7,axis='u')
b.porch(8,width_frac=0.96,h=3.45,depth=1.9);b.porch(7,width_frac=0.92,h=3.45,depth=1.9)
t=T(b,11.9,-2.85,0);t.slab(0,0,1.9,15.8,3.62,'trim');t.box(0.9,0,3.62,4.25,0.1,15.8,'trim')
t=T(b,4.85,-12.6,0);t.slab(0,0,10.2,1.9,3.62,'trim');t.box(0,-0.9,3.62,4.25,10.2,0.1,'trim')
for y in (-9.5,3.8): b.box('accent',7.8,y,9.2,11.4,0.85,0.85)
b.box('accent',-12.5,2.35,7.8,9.6,0.8,0.8)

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
_ir_posts(8,7,3.45,off=1.85,size=0.24);_ir_posts(8,7,6.9,off=1.85,h0=3.45,size=0.24);_ir_posts(7,5,3.45,off=1.85,size=0.24)
finish(b,6.9,11.4,evidence='Sec7+photo: 2-story medium-steep gable main block pedimented north/south ends, balcony-roofed verandah east front + south end, 2-story piazza west under unbroken roof pitch, square columns, 6/6 sash irregular, two corbelled inside brick chimneys east slope at ridge, west wing similar detail + piazza + chimney.',gaps='Footprint incl verandah/wing zones; roofs differentiated main vs wing over footprint walls.',az=120)
