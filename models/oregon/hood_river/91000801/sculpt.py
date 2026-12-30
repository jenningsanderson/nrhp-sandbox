#!/usr/bin/env python3
"""MANUAL 91000801 E.L. Smith: Sec7+photos. 2-story brick 50x100, brown brick,
arched windows, corbel courses + dramatic bracketed cornice, corner pilasters,
oriel windows west, storefronts north, flat roof."""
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
 {'gersId':'2a4723e8-799d-4745-9761-05d2987df29c','version':1,
  'outline':[[-121.5130267,45.7085167],[-121.5130222,45.7087953],[-121.5132233,45.7087961],[-121.5132234,45.7087914],[-121.5132284,45.7085189],[-121.5130267,45.7085167]]},
]
footprints.use(FOOTPRINTS, name='Smith, E. L., Building')
from _oregon_helpers import T,panels,band
from _oregon_finish import finish
b=B('91000801',wall=(0.5,0.33,0.25),roof=(0.38,0.35,0.32),trim=(0.82,0.76,0.66),accent=(0.44,0.28,0.21))
b.walls(9.8);band(b,4.6,5.0,'accent');band(b,9.0,9.8,'trim',off=0.3)
panels(b,1,4,0.2,4.2,1.9,doors=(1,2));panels(b,1,5,5.8,8.7,1.15,arch=True)  # north Oak front
panels(b,4,8,0.2,4.2,1.6);panels(b,4,8,5.8,8.7,1.15,arch=True)  # west Third St
panels(b,0,8,5.8,8.7,1.1,arch=True);panels(b,3,4,5.8,8.7,1.1,arch=True)
for y in (-9,0,9):  # west oriels
 t=T(b,-8.6,y,0);t.walls(0,0,1.5,3.4,9.0,5.4,'wall');t.hip(0,0,1.5,3.4,9.0,9.8);t.row('-u',0,0,1.5,3.4,3,6.0,8.6,0.85)
band(b,9.8,10.15,'trim',off=0.18)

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
_ir_roof(9.92);band(b,9.35,10.05,'accent',off=0.3)
def _ir_grid(x0,x1,y0,y1,h,mat='roof',step=4.0):
 x=x0
 while x<x1-0.01:
  y=y0
  while y<y1-0.01:
   b.quad(mat,[x,h,-y],[min(x+step,x1),h,-y],[min(x+step,x1),h,-min(y+step,y1)],[x,h,-min(y+step,y1)]); y+=step
  x+=step
_ir_grid(-8.0,8.0,-15.4,15.5,9.94)
finish(b,9.8,10.15,evidence='Sec7+photos: 2-story brick 50x100ft, brown brick with arched windows, decorative corbel courses, dramatic bracketed cornice, full-height corner pilasters, oriel windows west elevation, storefronts north, flat roof, 14ft to 2nd +16ft to roof deck.',gaps='South historic addition not distinct in footprint.',az=140)
