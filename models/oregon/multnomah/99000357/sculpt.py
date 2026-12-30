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
 {'gersId':'946294d6-57b1-4e61-ace6-76b75f8373e9','version':1,
  'outline':[[-122.6751268,45.5407613],[-122.6749346,45.5407607],[-122.6749335,45.5409273],[-122.674982,45.5409275],[-122.67503,45.5409276],[-122.6750779,45.5409278],[-122.6751257,45.5409279],[-122.6751268,45.5407613]]},
]
footprints.use(FOOTPRINTS, name='Torgler, Frederick, Building')
from _oregon_helpers import T,panels,band
from _oregon_finish import finish

"""MANUAL Torgler: 2-story brick commercial/Chicago, north storefronts recessed entries, central stair bay, pilasters, banding, arched corbel cornice flat roof."""
b=B('99000357',wall=(0.62,0.4,0.32),roof=(0.4,0.38,0.36),trim=(0.85,0.78,0.68),accent=(0.5,0.32,0.26))
b.walls(8.7);band(b,4.15,4.55,'trim',off=0.14);band(b,8.05,8.85,'accent',off=0.22)
for e in (2,3,5):
 panels(b,e,1,0.25,3.9,2.7);panels(b,e,1,5.2,7.8,1.25)
panels(b,4,1,0.1,3.9,1.5,doors=(0,));panels(b,4,1,5.2,7.8,1.25)
for e,c in [(1,5),(6,5),(0,4)]:
 panels(b,e,c,0.8,3.6,1.15);panels(b,e,c,5.2,7.8,1.15)
b.flat_roof(8.65)
for x in (-6.5,-2.8,0.9,4.7,8.5): b.box('trim',x,7.0,0,8.7,0.55,0.35)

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
_ir_roof(8.82);band(b,8.35,8.9,'accent',off=0.3);b.face_openings(2,1,5.2,7.8,1.25);b.face_openings(3,1,5.2,7.8,1.25);b.face_openings(4,1,5.2,7.8,1.25);b.face_openings(5,1,5.2,7.8,1.25)
finish(b,8.7,8.85,evidence='Sec7: 1894 2-story brick two-part commercial block, north facade stairway entrance bay flanked by two primary storefront bays display windows bulkheads transoms recessed paired doors, symmetrically placed 2nd double-hung windows, east/south double-hung, horizontal banding between 2-story pilasters, flat roof round-arched corbelled brick cornice, drip/storefront cornices.',gaps='No nomination photo detail beyond text in sheet viewed; corbel arches simplified band.',az=180)
