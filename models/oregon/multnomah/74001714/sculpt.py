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
 {'gersId':'06d73dc0-ddfe-4493-8ada-28931e081a00','version':4,
  'outline':[[-122.6781951,45.5250421],[-122.6784212,45.5250382],[-122.6784172,45.5249243],[-122.6783972,45.5249246],[-122.678191,45.5249282],[-122.6781906,45.5249154],[-122.6781693,45.5249158],[-122.6781628,45.5247337],[-122.678184,45.5247334],[-122.6781836,45.5247211],[-122.6783873,45.5247175],[-122.6784084,45.5247171],[-122.6784043,45.5246024],[-122.6781795,45.5246064],[-122.6781782,45.5245707],[-122.6779439,45.5245748],[-122.6779452,45.5246095],[-122.6776778,45.5246142],[-122.677682,45.5247317],[-122.6777479,45.5247305],[-122.6777551,45.52493],[-122.6776907,45.5249311],[-122.677695,45.5250521],[-122.6779607,45.5250475],[-122.677962,45.5250834],[-122.6781964,45.5250792],[-122.6781951,45.5250421]]},
]
footprints.use(FOOTPRINTS, name='U.S. Customhouse')
from _oregon_helpers import T,panels,band
from _oregon_finish import finish

"""MANUAL Customhouse: H-plan 3-story, rusticated granite ground round arches, buff brick upper quoins terra cotta panels, entablature attic shallow hip, 4-story pyramidal tower blocks N/S, west loggia."""
b=B('74001714',wall=(0.78,0.68,0.54),roof=(0.4,0.38,0.36),trim=(0.9,0.86,0.78),accent=(0.58,0.56,0.52))
b.walls(13.2);b.walls(4.4,0,'accent',b._offset(0.12))
band(b,4.4,4.85,'trim',off=0.16);band(b,12.55,13.45,'trim',off=0.24)
for e,c in [(0,5),(12,5),(14,5),(16,6),(22,6),(24,5),(19,6),(6,5),(1,3),(11,3),(17,3),(21,3)]:
 panels(b,e,c,0.7,3.9,1.35,arch=True,doors=(c//2,) if e==6 else ())
 panels(b,e,c,5.6,8.6,1.25);panels(b,e,c,9.5,12.3,1.25)
for x,y in [(1.0,18.5),(2.5,-20.5)]:
 t=T(b,x,y,0);t.walls(0,0,19,15,16.8,13.2,'wall');t.pyramid(0,0,20,16,16.8,19.6)
 t.row('-v',0,0,19,15,5,13.9,16.1,1.2);t.row('+v',0,0,19,15,5,13.9,16.1,1.2)
t=T(b,-7.5,-1.0,0);t.slab(0,0,2.4,17,4.7,'trim')
for y in (-8,-4,0,4,8): b.box('trim',-8.6,y,0,4.55,0.45,0.45)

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
for _y in (-8,-4,0,4,8): b.box('trim',-8.6,_y,4.55,9.2,0.45,0.45)
band(b,12.85,13.55,'trim',off=0.3)
finish(b,13.2,19.6,evidence='Sec7+photos: H-shaped plan 3-story with 4-story blocks pyramidal roofs center north/south wings, west loggia formal entry 8th Ave, rusticated granite ground round-arched openings radiating voussoirs, buff pressed brick 2nd/3rd quoining, molded terra-cotta window panels flat/pedimented arch heads hooded 2nd lintels, classical entablature + attic screening shallow hipped roof.',gaps='H footprint kept; tower blocks inset, loggia columns simplified.',az=250)
