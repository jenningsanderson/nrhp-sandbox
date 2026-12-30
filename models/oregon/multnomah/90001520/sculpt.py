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
 {'gersId':'517ed229-9597-4fd1-8581-1c23656a6bba','version':1,
  'outline':[[-122.7008941,45.5119101],[-122.7008761,45.5119477],[-122.7009098,45.5119559],[-122.700906,45.5119638],[-122.7009917,45.5119846],[-122.7010253,45.5119164],[-122.7010337,45.5119182],[-122.7010556,45.5118728],[-122.7010401,45.5118692],[-122.701066,45.5118178],[-122.7010702,45.5118187],[-122.7011076,45.5117426],[-122.701005,45.5117181],[-122.7009082,45.5119138],[-122.7008941,45.5119101]]},
]
footprints.use(FOOTPRINTS, name='Strong, Alice Henderson, House')
from _oregon_helpers import T,panels,band
from _oregon_finish import finish

"""MANUAL Strong: English Cottage shingle 3 bays each hipped-gable, intersecting hip north, eyebrow entry, shed dormers, stucco north chimney, garage bay south."""
b=B('90001520',wall=(0.66,0.6,0.52),roof=(0.34,0.3,0.27),trim=(0.92,0.89,0.82),accent=(0.78,0.74,0.68))
b.walls(5.4);band(b,2.75,2.95,'trim')
panels(b,11,7,0.8,2.6,1.05,doors=(5,));panels(b,11,7,3.5,5.1,0.95)
for e,c in [(4,3),(6,2),(8,2),(9,3),(10,3),(3,3)]:
 panels(b,e,c,0.8,2.6,0.95);panels(b,e,c,3.5,5.1,0.9)
b.gable_roof(5.4,8.6,axis=[0.33,0.94],hip=True)
for x,y in [(4.6,4.8),(1.2,-6.5),(-2.2,-14.5)]:
 t=T(b,x,y,71);t.walls(0,0,2.6,1.8,7.0,5.2,'wall');t.hip(0,0,2.6,1.8,7.0,7.9);t.row('-v',0,0,2.6,1.8,2,5.6,6.85,0.75)
b.porch(11,width_frac=0.16,h=3.1,depth=1.5)
t=T(b,6.2,8.2,0);t.box(0,0,0,8.4,0.85,0.85,'accent')
panels(b,11,2,0.1,2.5,2.0,ts=[0.1,0.22])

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
b.face_openings(11,2,0.1,2.5,2.0);_ir_dormer(11,0.62,5.45,6.9,w=2.4,depth=1.8)
finish(b,5.4,8.8,evidence='Sec7+photos: Arts&Crafts English Cottage wood shingle, complex hipped-gable roof 3 bays each own hipped gable (living north, service center, garage south projecting east), intersecting hip north bay, eyebrow arch entry/dormers, shed dormers, multi-pane sash/casements irregular, stucco north chimney, flared 1st floor rear.',gaps='Footprint long diagonal incl garage bay; eyebrow curves approximated hip dormers.',az=110)
