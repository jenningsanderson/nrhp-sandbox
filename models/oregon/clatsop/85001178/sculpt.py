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
 {'gersId':'50177a8f-61dc-4b04-92e9-5fcafb772d3f','version':2,
  'outline':[[-123.8287014,46.1872044],[-123.8287782,46.1872019],[-123.8287703,46.1870852],[-123.8286241,46.1870899],[-123.8286302,46.1871797],[-123.8286996,46.1871774],[-123.8287014,46.1872044]]},
]
footprints.use(FOOTPRINTS, name='Stevens, Charles, House')
from _oregon_helpers import T,panels,band
from _oregon_finish import finish

"""MANUAL Stevens Charles: Italianate shallow hip bracketed eaves, gray clapboard white trim green roof, south enclosed porch+balcony, west/north additions."""
b=B('85001178',wall=(0.62,0.64,0.62),roof=(0.25,0.38,0.3),trim=(0.94,0.94,0.9),accent=(0.5,0.36,0.28))
b.walls(6.7);band(b,6.25,6.7,'trim',off=0.22);band(b,3.25,3.45,'trim')
panels(b,2,4,0.8,2.9,1.0,doors=(1,));panels(b,2,4,4.0,6.1,1.0)
panels(b,1,4,0.8,2.9,0.95);panels(b,1,4,4.0,6.1,0.95)
panels(b,3,3,0.8,2.9,0.95);panels(b,3,3,4.0,6.1,0.95)
panels(b,0,2,4.0,6.1,0.95);panels(b,4,2,4.0,6.1,0.95)
b.porch(2,width_frac=0.82,h=3.15,depth=1.7)
t=T(b,0.3,-9.6,0);t.slab(0,0,8.6,1.7,3.55,'trim');t.box(0,-0.8,3.55,4.15,8.6,0.1,'trim')
b.gable_roof(6.7,8.3,axis=[1,0],hip=True);b.chimney(-2,0,9.0)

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
_ir_posts(0,4,3.35,off=1.8,size=0.2);_ir_rail(0,4.4,off=1.8);b.face_openings(0,3,0.75,3.0,1.15)
finish(b,6.7,9.0,evidence='Sec7+photos: Italianate 2-story narrow clapboard gray/white trim, shallow hipped green composition roof bracketed eaves, main 24x32ft enlarged west 1885 + north 1942, south front porch enclosed with second-hand sashes on stone piers, balcony above, 2/2 sash asymmetrical front.',gaps='Footprint includes additions; enclosed porch glazing simplified to porch+balcony rail.',az=320)
