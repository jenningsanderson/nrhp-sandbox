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
 {'gersId':'147dc593-8fbb-4415-985f-4803c59c7271','version':2,
  'outline':[[-116.9945566,43.8755331],[-116.9945562,43.8756491],[-116.9945392,43.8756491],[-116.9945388,43.8757903],[-116.9946255,43.8757905],[-116.9946255,43.8757881],[-116.994819,43.8757884],[-116.99482,43.8754881],[-116.9945924,43.8754878],[-116.9945923,43.8755331],[-116.9945566,43.8755331]]},
]
footprints.use(FOOTPRINTS, name="Thompson, Al and Son's, Feed and Seed Company")
from _oregon_helpers import T,panels,band
from _oregon_finish import finish

"""MANUAL Thompson Feed: vernacular industrial 106x70, north 1.5st south 2st, elevators/bins 2-3st, checkerboard band, loading docks, concrete block south mill."""
b=B('96000982',wall=(0.84,0.82,0.78),roof=(0.5,0.48,0.46),trim=(0.62,0.2,0.16),accent=(0.45,0.46,0.48))
b.walls(6.4);band(b,5.55,6.05,'trim',off=0.1)
panels(b,0,3,0.4,3.4,2.2,doors=(1,));panels(b,2,4,0.4,3.4,2.2,doors=(2,))
panels(b,6,4,0.4,3.6,2.4,doors=(1,));panels(b,5,6,0.4,3.4,2.0,doors=(2,4))
panels(b,3,2,1.2,3.2,1.6);panels(b,4,4,1.2,3.2,1.6)
b.gable_roof(6.4,8.2,axis=[0,1])
t=T(b,-11.5,1.0,0);t.walls(0,0,7.5,7.5,10.4,0,'accent');t.pyramid(0,0,8.1,8.1,10.4,12.0)
t.row('+v',0,0,7.5,7.5,2,7.2,10.2,1.5);t.row('-v',0,0,7.5,7.5,2,7.2,10.2,1.5)
t=T(b,-4.0,-12.5,0);t.walls(0,0,12,7.5,7.6,0,'accent');t.slab(0,0,12.6,8.1,7.9,'roof')
for x,y in [(3.5,12.5),(3.5,5.5)]:
 t=T(b,x,y,0);t.walls(0,0,4.6,4.6,7.8,0,'accent');t.pyramid(0,0,5.2,5.2,7.8,9.4)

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
for _k in range(12):
 b.box('accent' if _k%2 else 'trim',-14.5+_k*1.55,16.85,5.55,6.3,1.35,0.18)
for _x in (10.5,14.5):
 t=T(b,_x,8,0);t.walls(0,0,3.4,3.4,7.6,0,'accent');t.pyramid(0,0,3.8,3.8,7.6,8.7)
finish(b,6.4,13.0,evidence='Sec7+photos: 1938 wood-frame feed/seed + east office, 1955 concrete-block south mill, 1968 batch mixer/bins; approx 106x70ft, north 1.5-story south 2-story elevators/equipment 2-3 stories, loading docks east/west, corrugated steel, Purina red/white checkerboard band upper walls, detached circular bins east.',gaps='Detached east bins outside footprint shown only as in-footprint bin volumes; equipment/catwalks simplified. Queue height 3.94m conflicts 2-3 story form, modelled to nomination.',az=120)
