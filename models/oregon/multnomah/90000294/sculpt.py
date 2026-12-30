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
 {'gersId':'36c7f93c-5b3c-419d-b50c-5f50d4c41313','version':1,
  'outline':[[-122.691719,45.5241157],[-122.6918126,45.5241137],[-122.6918101,45.5240534],[-122.6917604,45.5240545],[-122.6917599,45.5240447],[-122.6917794,45.5240443],[-122.6917726,45.5238807],[-122.6917547,45.523881],[-122.6917542,45.5238685],[-122.6918035,45.5238675],[-122.6918008,45.5238035],[-122.691707,45.5238054],[-122.6917064,45.5237917],[-122.6916446,45.5237929],[-122.691645,45.5238037],[-122.6914159,45.5238084],[-122.6914206,45.5239223],[-122.6915777,45.5239191],[-122.6915769,45.5238998],[-122.6916283,45.5238987],[-122.6916337,45.5240285],[-122.6915803,45.5240296],[-122.6915794,45.5240086],[-122.6914234,45.5240118],[-122.6914281,45.5241239],[-122.6916549,45.5241191],[-122.6916557,45.5241373],[-122.6917198,45.524136],[-122.691719,45.5241157]]},
]
footprints.use(FOOTPRINTS, name='Trinity Place Apartments')
from _oregon_helpers import T,panels,band
from _oregon_finish import finish

"""MANUAL Trinity Place: red Flemish brick stone quoins/bands, tripartite wings entrance court, 2-story bays/balconies, stepped parapet stone coping, Tudor arch entries."""
b=B('90000294',wall=(0.55,0.3,0.24),roof=(0.42,0.4,0.38),trim=(0.9,0.86,0.78),accent=(0.68,0.6,0.5))
b.walls(14.0);b.walls(3.4,0,'accent',b._offset(0.08))
for h in (3.4,6.9,10.4): band(b,h,h+0.32,'trim',off=0.12)
band(b,13.55,14.25,'trim',off=0.2)
for e,c in [(15,3),(23,3),(14,5),(24,5),(5,5),(1,2),(9,2),(19,4)]:
 for s in range(4): panels(b,e,c,0.9+s*3.5,3.0+s*3.5,1.05,arch=(s==0 and e in (15,23)),doors=(1,) if s==0 and e==19 else ())
for x,y in [(19.6,-11.4),(19.1,11.0),(10.4,-18.3),(9.5,17.3)]:
 t=T(b,x,y,0);t.walls(0,0,2.6,2.6,10.8,3.4,'wall');t.slab(0,0,3.0,3.0,7.15,'trim');t.slab(0,0,3.0,3.0,10.95,'trim')
for y in (-6.5,5.6):
 t=T(b,7.6,y,0);t.slab(0,0,2.2,3.4,7.1,'trim');t.box(1.05,0,7.1,7.85,0.1,3.4,'trim')
for x,y in [(18.8,-17.2),(18.4,16.7)]: b.box('wall',x,y,13.9,15.6,1.0,1.0)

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
_ir_roof(14.18);band(b,13.85,14.45,'accent',off=0.26)
finish(b,14.0,15.6,evidence='Sec7+photos: 4-story red Flemish-bond brick ~150x100ft tripartite massing two projecting wings recessed entrance court, twin entrances at wing junctures Tudor-arch arcades, stone quoins/lintels/sills/belt+sill courses warm white, proliferation projecting 2-story bay windows + wood balconies, flat roof stepped geometric parapets stone coping, Knighton logo medallions, brick chimney stacks.',gaps='Footprint traces wings/court; bays/balconies approximated, logo/fire escape omitted.',az=95)
