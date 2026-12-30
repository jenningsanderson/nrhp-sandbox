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
 {'gersId':'e07c79e5-8b7d-46fe-a9a0-7da5b117f779','version':1,
  'outline':[[-122.6995647,45.5256512],[-122.6994027,45.5256544],[-122.6994093,45.5258204],[-122.6995067,45.5258185],[-122.6995046,45.5257644],[-122.6995692,45.5257631],[-122.6995647,45.5256512]]},
]
footprints.use(FOOTPRINTS, name='Trevett-Nunn House')
from _oregon_helpers import T,panels,band
from _oregon_finish import finish

"""MANUAL Trevett-Nunn: symmetrical south slant bays to roof, full porch+balcony paired posts, truncated hip, pedimented dormers, west studio dormer balustrade."""
b=B('80003376',wall=(0.88,0.85,0.78),roof=(0.36,0.32,0.3),trim=(0.95,0.93,0.88),accent=(0.58,0.4,0.32))
b.walls(7.0);band(b,6.55,7.05,'trim',off=0.22);band(b,3.35,3.55,'trim')
panels(b,0,3,0.8,3.1,1.05,doors=(1,));panels(b,0,3,4.1,6.4,1.05)
for e,c in [(1,5),(5,3),(2,2),(3,2)]:
 panels(b,e,c,0.8,3.1,0.95);panels(b,e,c,4.1,6.4,0.95)
for x in (-3.4,5.2):
 t=T(b,x,-9.15,0);t.walls(0,0,3.4,1.1,7.0,0,'wall');t.row('-v',0,0,3.4,1.1,2,0.9,3.0,0.85);t.row('-v',0,0,3.4,1.1,2,4.2,6.3,0.85)
b.porch(0,width_frac=0.96,h=3.5,depth=2.0)
t=T(b,1.5,-10.6,0);t.slab(0,0,11.8,1.9,3.72,'trim');t.box(0,-0.9,3.72,4.35,11.8,0.1,'trim')
b.gable_roof(7.0,9.6,axis=[0,1],hip=True)
def dormer(x,y,yaw,s=1.0):
 t=T(b,x,y,yaw);t.walls(0,0,1.7*s,1.5,8.9,7.2,'wall');t.gable(0,0,1.7*s,1.5,8.9,9.7,axis='v');t.row('+v',0,0,1.7*s,1.5,1,7.6,8.7,0.75)
dormer(-2.6,-6.9,180);dormer(5.4,-6.9,180);dormer(5.6,4.0,90)
t=T(b,-3.4,1.0,90);t.walls(0,0,6.4,2.2,9.3,7.0,'accent');t.gable(0,0,6.4,2.2,9.3,10.2,axis='u');t.row('+v',0,0,6.4,2.2,3,7.5,9.0,1.1)
b.box('accent',-1.5,4.5,8.6,10.6,0.8,0.8)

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
_ir_posts(0,8,3.5,off=1.95,size=0.22);_ir_rail(0,4.4,off=1.95)
finish(b,7.0,10.6,evidence='Sec7+photos: symmetrical south facade central entry flanked slant bays extending to roof both stories, full-width porch 3 steps + balcony on four sets paired 6x6 posts lattice, architrave/frieze/dentil cornice continuous, truncated hip roof pedimented dormers front/north/east cedar shingle, large west attic-studio gabled dormer balustrade oval windows flanking brick chimney, shutters 2nd front.',gaps='Slant bay faces approximated rectilinear projections; lattice/balustrade simplified rails.',az=190)
