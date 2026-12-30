#!/usr/bin/env python3
"""MANUAL 91000050 Schulmerich: Sec7+photos. 1915 aeroplane Craftsman bungalow
1.5-story, low multi-tier intersecting gables, L porch north+west on clinker
brick piers, 2 clinker chimneys, shingle/shiplap, grouped windows."""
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
 {'gersId':'4409205f-2a56-4882-b8f9-53b7b26467cd','version':1,
  'outline':[[-122.9803396,45.5222827],[-122.9803392,45.5223852],[-122.9804306,45.5223856],[-122.9804306,45.5223809],[-122.9805111,45.5223812],[-122.9805118,45.5223002],[-122.9804844,45.5223001],[-122.9804843,45.5222575],[-122.9804924,45.5222576],[-122.9804928,45.522204],[-122.9803348,45.5222033],[-122.9803347,45.5222827],[-122.9803396,45.5222827]]},
]
footprints.use(FOOTPRINTS, name='Schulmerich, Edward, House')
from _oregon_helpers import T,panels,band
from _oregon_finish import finish
b=B('91000050',wall=(0.8,0.75,0.66),roof=(0.34,0.3,0.26),trim=(0.9,0.87,0.8),accent=(0.45,0.28,0.2))
b.walls(3.7);band(b,0,0.8,'accent')
panels(b,1,3,1.0,2.9,1.15,doors=(1,));panels(b,4,3,1.0,2.9,1.15);panels(b,0,3,1.0,2.9,1.1);panels(b,9,4,1.0,2.9,1.1)
b.porch(1,width_frac=0.98,h=3.15,depth=1.9);b.porch(4,width_frac=0.95,h=3.15,depth=1.8)  # L porch N+W
for x,y in [(-6.2,9.0),(-6.2,0.4),(6.2,9.0)]: b.box('accent',x,y,0,3.15,0.85,0.85)  # clinker piers
# upper cockpit tier + intersecting low gables
t=T(b,0.5,1.5,0);t.walls(0,0,10.5,11.0,5.9,3.7,'wall');t.gable(0,0,10.5,11.0,5.9,7.6,axis='u')
t.row('+v',0,0,10.5,11.0,4,4.3,5.6,1.0);t.row('-v',0,0,10.5,11.0,4,4.3,5.6,1.0)
t2=T(b,-1,-6.5,0);t2.gable(0,0,11.5,7.5,3.7,5.6,axis='v')  # front/side wing gable tier
b.box('accent',-3.5,4.5,5.5,8.6,0.95,0.95);b.box('accent',4.0,-2.0,5.5,8.4,0.95,0.95)  # clinker chimneys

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
_ir_posts(1,5,3.15,off=1.85,size=0.42,mat='accent');_ir_posts(4,4,3.15,off=1.75,size=0.42,mat='accent')
finish(b,3.7,8.6,evidence='Sec7+photos: aeroplane Craftsman bungalow 1.5-story, low multi-tier intersecting gables with overhanging eaves/purlins, L-shaped porch north+west on massive clinker-brick piers, two clinker chimneys, shingle+shiplap, windows in groups of three.',gaps='Footprint includes porch zone; roof tiers approximated over footprint.',az=150)
