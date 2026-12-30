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
 {'gersId':'6916bfe9-e684-4a9a-946c-ad90d8d3a221','version':3,
  'outline':[[-122.6547667,45.5211346],[-122.6555476,45.5211365],[-122.655549,45.5208616],[-122.6547682,45.5208597],[-122.6547667,45.5211346]]},
]
footprints.use(FOOTPRINTS, name='Troy Laundry Building')
from _oregon_helpers import T,panels,band
from _oregon_finish import finish

"""MANUAL Troy Laundry: 2-story red brick south block 7 bays pilasters recessed bays, cast concrete ornaments/frieze, stepped parapets, 1-story north additions."""
b=B('89000102',wall=(0.6,0.36,0.28),roof=(0.44,0.42,0.4),trim=(0.86,0.82,0.74),accent=(0.5,0.32,0.26))
b.walls(4.3);band(b,4.05,4.4,'trim',off=0.14)
t=T(b,-6.1,-9.2,0);t.walls(0,0,60.9,18.2,8.6,0,'wall')
band(b,8.15,8.75,'trim',off=0.18)
panels(b,2,7,0.7,3.7,3.4,doors=(3,));panels(b,2,7,5.0,7.7,2.6)
panels(b,3,3,0.7,3.7,2.4);panels(b,3,3,5.0,7.7,2.0)
panels(b,1,3,0.7,3.7,2.4);panels(b,1,3,5.0,7.7,2.0)
panels(b,0,10,0.8,3.6,2.2,doors=(2,7))
for x in (-33,-23,-13,-3,7,17,22): b.box('accent',x,-18.45,0,8.6,0.7,0.4)
for x,y in [(-36.6,-9),(24.4,-9),(-30,-18.3),(18,-18.3)]:
 t=T(b,x,y,0);t.walls(0,0,5.5,1.0,9.9,8.6,'wall');t.slab(0,0,6.0,1.3,10.05,'trim')
t=T(b,-6.1,6.0,0);t.slab(0,0,60.9,12.4,4.45,'roof')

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
_ir_roof(8.78,pts=[[-36.6,-18.3],[24.4,-18.3],[24.4,-2.0],[-36.6,-2.0]])
_ir_roof(4.65,pts=[[-36.6,-2.0],[24.4,-2.0],[24.4,12.3],[-36.6,12.3]])
band(b,8.35,8.9,'accent',off=0.28)
def _ir_grid(x0,x1,y0,y1,h,mat='roof',step=4.0):
 x=x0
 while x<x1-0.01:
  y=y0
  while y<y1-0.01:
   b.quad(mat,[x,h,-y],[min(x+step,x1),h,-y],[min(x+step,x1),h,-min(y+step,y1)],[x,h,-min(y+step,y1)]); y+=step
  x+=step
_ir_grid(-36.6,24.4,-18.3,0.1,8.8);_ir_grid(-36.6,24.4,0.1,12.3,4.68)
finish(b,8.6,10.05,evidence='Sec7+photos: 2-story red common-bond brick Colonial Revival industrial, flat roof full parapet cast-concrete cap, stepped parapets east/west + smaller south corners cast concrete/brick panels, south 7 bays recessed between brick pilasters triangle/diamond ornaments, paired/triple 2/2+transom 1st 4/4 2nd cast sills/lintels, relief brick frieze below cornice, 1-story concrete north additions 1953-54 parking/office/loading.',gaps='Footprint rectangle merges original + north additions; differentiated 1-story north vs 2-story south block.',az=200)
