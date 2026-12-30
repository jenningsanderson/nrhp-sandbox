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
 {'gersId':'da4cc174-5bbb-4874-bab6-3084b5435c5b','version':1,
  'outline':[[-122.6893893,45.5239055],[-122.6897781,45.523896],[-122.6897753,45.52384],[-122.6897556,45.5238405],[-122.6897531,45.5237908],[-122.6897725,45.5237904],[-122.6897697,45.5237358],[-122.6897503,45.5237363],[-122.6897483,45.5236966],[-122.6897666,45.5236961],[-122.6897629,45.5236224],[-122.6896041,45.5236263],[-122.6896116,45.5237764],[-122.6895571,45.5237777],[-122.6895493,45.5236234],[-122.6893754,45.5236277],[-122.6893893,45.5239055]]},
]
footprints.use(FOOTPRINTS, name='Tudor Arms Apartments')
from _oregon_helpers import T,panels,band
from _oregon_finish import finish

"""MANUAL Tudor Arms: 5-story U light court Couch arch, rusticated ground, white terra cotta/brick stripes 2nd, brick upper quoins, paired balconies, parapet balustrade finials."""
b=B('93001562',wall=(0.58,0.38,0.3),roof=(0.44,0.42,0.4),trim=(0.92,0.9,0.84),accent=(0.72,0.66,0.58))
b.walls(15.2);b.walls(3.1,0,'accent',b._offset(0.1));b.walls(6.2,3.1,'trim',b._offset(0.07))
for h in (3.1,6.2,9.3,12.4): band(b,h,h+0.3,'trim',off=0.13)
band(b,14.65,15.45,'trim',off=0.22)
for e,c in [(10,3),(14,3),(15,8),(0,8),(11,4),(13,4),(9,2)]:
 for s in range(5): panels(b,e,c,0.75+s*3.05,2.75+s*3.05,1.05,arch=(s==0 and e in (11,13)),doors=(1,) if s==0 and e==10 else ())
t=T(b,5.55,-15.2,0);t.walls(0,0,5.2,1.2,5.6,0,'trim');t.row('-v',0,0,5.2,1.2,1,0.1,4.6,2.2,arch=True);t.slab(0,0,5.8,1.6,5.85,'trim')
for x,y in [(-2.3,-15.3),(14.9,-15.2),(21.8,-7),(21.8,7)]:
 for h in (6.35,9.4,12.45):
  t=T(b,x,y,0);t.slab(0,0,3.4,1.5,h,'accent');t.box(0,-0.7 if y<-14 else 0,h,h+0.75,3.4,0.1,'trim')
for x,y in [(-8.6,-14.9),(21.6,-14.4),(20.6,16.2),(-9.6,15.1)]:
 t=T(b,x,y,0);t.pyramid(0,0,0.9,0.9,15.4,16.9)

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
_ir_roof(15.38);band(b,14.85,15.55,'trim',off=0.3)
finish(b,15.2,16.9,evidence='Sec7+photos: 5-story U-plan 10x54ft light court opening Couch St, rusticated concrete ground 10/1 sash, terra-cotta water table, 2nd white terra cotta with brick panels horizontal stripes, brick 3rd-5th terra-cotta lintels/sills/quoins offsets, paired balconies wings Couch + 18th wrought iron, 5th terra-cotta bands cornice brick parapet open balustrades half-round projections finials quoined corners, elaborate terra-cotta court archway pilasters/entablature.',gaps='Court footprint kept; balconies/fire escape/arch ornament simplified.',az=200)
