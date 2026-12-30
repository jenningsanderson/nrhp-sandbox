#!/usr/bin/env python3
"""MANUAL 91000800 Schuler Apts: Sec7+photos. Mission stucco 3-story+raised
basement, elongated U 135x45, courtyard entrance, curvilinear bell-arch parapet
gables + tile coping/pent roofs, hip elevator tower, 4 rear sleeping-porch towers."""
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
 {'gersId':'593cd5f8-71df-4d99-b40b-b4530d3a15df','version':3,
  'outline':[[-122.8780805,42.32454],[-122.8781168,42.3245787],[-122.8780858,42.3245947],[-122.8781135,42.3246242],[-122.8782817,42.3245374],[-122.8781694,42.3244176],[-122.8781219,42.3244422],[-122.8780684,42.3243851],[-122.8781143,42.3243615],[-122.8780032,42.3242429],[-122.8778341,42.3243302],[-122.8778606,42.3243585],[-122.8778931,42.3243417],[-122.8779289,42.3243798],[-122.8778972,42.3243962],[-122.8779221,42.3244228],[-122.8779558,42.3244054],[-122.8780571,42.3245135],[-122.8780244,42.3245303],[-122.8780488,42.3245564],[-122.8780805,42.32454]]},
]
footprints.use(FOOTPRINTS, name='Schuler Apartment Building')
from _oregon_helpers import T,panels,band
from _oregon_finish import finish
b=B('91000800',wall=(0.87,0.82,0.72),roof=(0.45,0.4,0.36),trim=(0.93,0.9,0.83),accent=(0.55,0.36,0.26))
b.walls(11.2);band(b,1.5,1.75,'trim');band(b,10.85,11.2,'roof')
for e,c in [(3,5),(4,4),(8,5),(9,4),(16,6)]:
 for s in range(3): panels(b,e,c,2.2+s*3.0,4.1+s*3.0,1.15)
panels(b,16,1,0.1,2.6,1.8,doors=(0,),ts=[0.5])  # courtyard entrance approx
# bell-arch parapet crests (stepped approx) on front + elevator tower
for x,y in [(-16,11),(-2,9),(12,-11)]:
 t=T(b,x,y,35);t.box(0,0,11.2,12.5,3.2,0.7,'wall');t.box(0,0,12.5,13.2,1.7,0.7,'wall');t.panel(0,-0.35,0,-1,11.5,12.9,0.8,'glass',arch=True)
t=T(b,-6,2,35);t.walls(0,0,4.2,4.2,13.6,11.0,'wall');t.hip(0,0,4.2,4.2,13.6,15.0)  # elevator tower
for x,y in [(13,-9),(8,-3),(3,3),(-2,8)]:  # rear sleeping-porch towers, ribbon windows
 t=T(b,x,y,35);t.walls(0,0,3.2,3.2,10.6,0,'wall');t.slab(0,0,3.7,3.7,11.0,'roof')
 for s in range(3): t.row('+v',0,0,3.2,3.2,2,2.2+s*3.0,4.0+s*3.0,1.0)
b.flat_roof(11.2)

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
band(b,11.15,11.55,'accent',off=0.22)  # tile coping band on bell-arch parapets
finish(b,11.2,15.0,evidence='Sec7+photos: Mission stucco 3-story + raised basement (35-40ft), elongated U 135x45ft, courtyard entrance, curvilinear bell-arch parapet gables with tile coping + pent roofs, square hip elevator tower, four 10x10 rear sleeping-porch towers with ribbon windows.',gaps='Diagonal U footprint accepted; bell arches stepped approximation.',az=320)
