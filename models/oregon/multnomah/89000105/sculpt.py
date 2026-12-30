#!/usr/bin/env python3
"""MANUAL 89000105 Santa Barbara: Sec7+photos. 3-story red brick Spanish
Colonial, flat roof half-parapet w/ piers/finials + Spanish tile hoods,
square corner towers 1 story above roof w/ twin arch openings + quoins,
diagonal entrance panel at wing intersection w/ cast-stone facade."""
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
 {'gersId':'0f4abec9-f067-4b39-a93c-1d5d6ded02f8','version':1,
  'outline':[[-122.644446,45.5118628],[-122.6444623,45.5118765],[-122.644462,45.5119966],[-122.6446217,45.5119968],[-122.6446223,45.5117512],[-122.6442575,45.5117508],[-122.6442573,45.5118626],[-122.644446,45.5118628]]},
]
footprints.use(FOOTPRINTS, name='Santa Barbara Apartments')
from _oregon_helpers import T,panels,band
from _oregon_finish import finish
b=B('89000105',wall=(0.52,0.3,0.23),roof=(0.55,0.32,0.2),trim=(0.85,0.8,0.7),accent=(0.62,0.4,0.26))
b.walls(9.7)
for e,c in [(2,4),(3,7),(4,7),(5,3),(6,4),(1,3)]:
 for s in range(3): panels(b,e,c,1.0+s*3.0,2.7+s*3.0,1.25)
band(b,9.35,9.7,'trim')
# parapet piers + tile hoods along street edges (approx boxes)
for e in (2,5):
 a,c=b.edges()[e]
 for k in range(6):
  t=(k+0.5)/6;x=a[0]+(c[0]-a[0])*t;y=a[1]+(c[1]-a[1])*t
  b.box('trim',x,y,9.7,10.7,0.55,0.55);b.box('roof',x,y,10.0,10.45,1.7,0.5)
# corner towers: NW end of west wing, E end of south wing
for x,y in [(-11.2,11.8),(12.4,-10.8)]:
 t=T(b,x,y,0);t.walls(0,0,4.8,4.8,13.0,0,'wall');t.slab(0,0,5.3,5.3,13.35,'trim')
 t.row('+v',0,0,4.8,4.8,2,10.6,12.5,0.8,arch=True);t.row('-v',0,0,4.8,4.8,2,10.6,12.5,0.8,arch=True)
 t.row('+u',0,0,4.8,4.8,2,10.6,12.5,0.8,arch=True)
# diagonal entrance
t=T(b,0.6,-0.4,-45);t.box(0,0,0,6.8,4.6,0.8,'trim');t.panel(0,-0.4,0,-1,0.05,3.4,1.7,'door',arch=True);t.panel(0,-0.4,0,-1,4.2,6.2,1.6)
b.flat_roof(9.7)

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
for _x,_y in [(-12.6,12.9),(13.7,-12.1)]:
 t=T(b,_x,_y,0);t.walls(0,0,3.4,3.4,13.0,9.6,'wall');t.slab(0,0,3.9,3.9,13.35,'trim');t.row('+v',0,0,3.4,3.4,2,10.4,12.5,0.85,arch=True);t.row('-v',0,0,3.4,3.4,2,10.4,12.5,0.85,arch=True)
finish(b,9.7,13.35,evidence='Sec7+photos: 3-story red brick Spanish Colonial, flat roof half-parapet with cast-stone piers/finials + Spanish tile hoods, square corner towers rising 1 story above roof with twin half-round arches + quoins, diagonal entrance at wing intersection with cast-concrete facade/pediment.',gaps='L footprint accepted; tower quoins/medallions simplified.',az=160)
