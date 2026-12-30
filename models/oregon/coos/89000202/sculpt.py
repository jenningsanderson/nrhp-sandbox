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
 {'gersId':'6cce6b60-053c-4a49-a46a-2bf8f19a45e9','version':4,
  'outline':[[-124.2658043,43.3888169],[-124.2658809,43.3888705],[-124.2660623,43.3887334],[-124.2659732,43.3886711],[-124.2659901,43.3886583],[-124.2659065,43.3885999],[-124.2657242,43.3887376],[-124.2658204,43.3888047],[-124.2658043,43.3888169]]},
]
footprints.use(FOOTPRINTS, name='Tribal Hall of the Confederated Tribes of Coos, Lower Umpqua and Siuslaw Indians')
from _oregon_helpers import T,panels,band
from _oregon_finish import finish

"""MANUAL Tribal Hall: steep high-ridge main volume board-batten gables, full-length eaveless shed extensions, cedar shingle white, 16/16 end windows, porches."""
b=B('89000202',wall=(0.9,0.88,0.84),roof=(0.42,0.38,0.34),trim=(0.94,0.92,0.88),accent=(0.6,0.42,0.34))
b.walls(3.1)
for e,c in [(1,6),(5,6),(0,2),(2,3),(4,3),(6,3)]:
 panels(b,e,c,0.8,2.7,1.05,doors=(c//2,) if e in (5,6) else ())
t=T(b,-0.8,-1.0,45);t.walls(0,0,21,11.5,4.4,0,'wall');t.gable(0,0,21,11.5,4.4,8.8,axis='u',gable_mat='wall')
t.row('+u',0,0,21,11.5,3,1.0,3.9,1.15);t.row('-u',0,0,21,11.5,3,1.0,3.9,1.15)
t.slab(0,7.9,20,4.4,3.45,'roof');t.slab(0,-7.9,20,4.4,3.45,'roof')
for du in (-7,0,7):
 t.box(du,10.6,0,3.35,0.18,0.18,'trim');t.box(du,-10.6,0,3.35,0.18,0.18,'trim')
b.box('accent',2.5,2.5,7.6,9.8,0.85,0.85)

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
b.face_openings(0,3,1.0,3.6,1.15);b.face_openings(4,3,1.0,3.6,1.15)
finish(b,4.4,9.8,evidence='Sec7+photos: Cape Cod Colonial/English Cottage simplified, steep roof high ridge main meeting volume, gables vertical board-and-batten, roof slope broken full-length eaveless shed extensions symmetrical, cedar shingle walls/roof painted white, three large 16/16 windows end elevations, paired 6/6 elsewhere, front/rear porches under shed continuation, brick chimney.',gaps='Diagonal footprint incl extensions; shed slopes approximated slabs, porch locations simplified.',az=130)
