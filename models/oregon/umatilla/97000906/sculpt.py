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
 {'gersId':'44734e2e-c98c-4d68-95d3-4e50f9973882','version':5,
  'outline':[[-119.1963543,45.7417732],[-119.1965924,45.7417694],[-119.1965895,45.7416816],[-119.1963515,45.7416854],[-119.1963543,45.7417732]]},
]
footprints.use(FOOTPRINTS, name='Umatilla Masonic Lodge Hall')
from _oregon_helpers import T,panels,band
from _oregon_finish import finish

"""MANUAL Umatilla Masonic: 2-story shiplap false-front east Italianate brackets cornice, paired upper windows sign, storefront bulkhead transom, gable metal roof chimney, north stair, rear addition."""
b=B('97000906',wall=(0.9,0.88,0.84),roof=(0.62,0.62,0.6),trim=(0.94,0.92,0.88),accent=(0.58,0.4,0.32))
b.walls(6.5);band(b,3.25,3.5,'trim')
panels(b,3,3,0.35,3.0,2.0,doors=(1,));panels(b,3,4,4.15,6.15,1.15)
panels(b,0,5,0.8,2.9,1.0,doors=(4,));panels(b,0,3,4.15,6.0,1.0)
panels(b,2,5,0.8,2.9,1.0,doors=(0,));panels(b,2,3,4.15,6.0,1.0)
panels(b,1,3,0.8,2.9,1.0,doors=(1,));panels(b,1,2,4.15,6.0,1.0)
b.gable_roof(6.5,8.9,axis=[1,0])
t=T(b,7.65,-0.8,0);t.walls(0,0,0.55,9.9,7.85,6.5,'wall');t.slab(0,0,0.95,10.5,8.05,'trim')
t=T(b,2.0,4.65,0);t.slab(0,0,6.5,1.4,3.45,'trim')
for x in (-1.2,2.0,5.2): b.box('trim',x,5.35,0,3.35,0.16,0.16)
t=T(b,-11.9,-1.2,0);t.walls(0,0,1.9,3.4,3.1,0,'wall');t.gable(0,0,1.9,3.4,3.1,3.9,axis='u')
b.box('accent',-3.5,-1.0,8.1,9.6,0.7,0.7)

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
t=T(b,7.9,-0.8,0);t.box(0,0,4.35,6.05,0.16,3.4,'accent')
for _y in (-4.6,-3.4,-2.2,2.2,3.4,4.6): b.box('trim',7.85,_y,7.15,7.8,0.22,0.22)
finish(b,6.5,9.6,evidence='Sec7+photos: 2-story 24x60ft rectangular + 8x10 rear addition, shiplap siding cornerboards concrete foundation, gable corrugated metal roof brick chimney metal cap, east false-front parapet Italianate brackets projecting cornice, paired 2nd windows Masonic Temple sign between, storefront paneled bulkhead recessed doors transom large display windows, north exterior open stair to hall door, south shed-roof door, west boarded openings + 1-story gable restroom addition.',gaps='Footprint 18.5x9.7m wider than 24ft nomination width, shape/front correct; boarded windows shown glazed, queue height 4.98m conflicts 2-story false front.',az=100)
