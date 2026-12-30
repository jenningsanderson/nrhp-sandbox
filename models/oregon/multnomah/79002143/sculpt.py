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
 {'gersId':'0f298d0a-3476-407f-98ad-73fd34b6ebf3','version':3,
  'outline':[[-122.6777744,45.5272413],[-122.6784929,45.5272275],[-122.6784816,45.5269379],[-122.6784718,45.5266871],[-122.6777533,45.5267009],[-122.6777631,45.5269517],[-122.6777661,45.5270275],[-122.6777744,45.5272413]]},
]
footprints.use(FOOTPRINTS, name='U.S. Post Office')
from _oregon_helpers import T,panels,band
from _oregon_finish import finish

"""MANUAL Post Office: full-block 195x192, 2 lower rusticated stone arched bays pilasters, upper 4 U-plan south, banded 3rd smooth upper, flat roof cornice."""
b=B('79002143',wall=(0.8,0.76,0.68),roof=(0.46,0.44,0.42),trim=(0.9,0.87,0.8),accent=(0.62,0.59,0.54))
b.walls(9.2);b.walls(1.1,0,'accent',b._offset(0.12));band(b,8.7,9.35,'trim',off=0.2)
for e,c in [(0,12),(3,12),(1,6),(2,5),(4,5),(6,4)]:
 panels(b,e,c,0.8,5.4,1.7,arch=True,doors=(2,) if e in (1,4) else ())
 panels(b,e,c,6.3,8.5,1.5)
t=T(b,-6.8,-20.0,0);t.box(0,0,9.2,22.4,56,27.5,'wall')
band(b,21.75,22.55,'trim',off=0.0)
for s in range(4):
 t.row('-v',0,0,56,27.5,12,10.3+s*3.1,12.5+s*3.1,1.45)
 t.row('+u',0,0,56,27.5,6,10.3+s*3.1,12.5+s*3.1,1.45)
 t.row('-u',0,0,56,27.5,6,10.3+s*3.1,12.5+s*3.1,1.45)
t.box(0,0,22.4,22.65,57,28.5,'trim')
panels(b,4,1,0.1,8.6,2.8,arch=True,doors=(0,),ts=[0.18])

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
_ir_roof(9.38)
t=T(b,-6.8,-20.0,0);t.slab(0,0,56.5,28.0,22.72,'roof')
def _ir_grid(x0,x1,y0,y1,h,mat='roof',step=4.0):
 x=x0
 while x<x1-0.01:
  y=y0
  while y<y1-0.01:
   b.quad(mat,[x,h,-y],[min(x+step,x1),h,-y],[min(x+step,x1),h,-min(y+step,y1)],[x,h,-min(y+step,y1)]); y+=step
  x+=step
_ir_grid(-34.8,21.2,-33.8,-6.2,22.74);_ir_grid(-34.8,21.2,-6.2,26.2,9.4)
finish(b,22.4,22.65,evidence='Sec7+photos: full block rectangular 195ft Broadway/8th x 192ft Glisan/Hoyt, two lower storeys granite base smooth rusticated stone 11 window bays east/west pilasters Doric capitals tall 7x14 semicircular-arch 1st + 5x7 rectangular 2nd steel sash, semicircular entrance arches Ionic engaged columns recessed bronze doors, 3rd banded rustication, three upper smooth masonry, four upper storeys U around north light court extending 86ft east/west, flat roof sawtooth skylights lower.',gaps='Footprint full block; upper U court approximated solid south block, skylights omitted. Queue height 17.2m vs 6 storeys modelled 22.4m.',az=130)
