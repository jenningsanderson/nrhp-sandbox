#!/usr/bin/env python3
"""MANUAL 93001563 Salerno: Sec7+photos. Italian/Mediterranean stucco courtyard
apartments: 18 2-story townhouses round enclosed court, tile roofs, corner
porches w/ battlement projections, 3-story central north bell tower, arched
openings, iron balconies, garages in basement frontages S+E."""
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
 {'gersId':'62ae5b4a-1ca9-414b-9796-a596ca0a1990','version':2,
  'outline':[[-122.6418786,45.5258071],[-122.6418783,45.5258976],[-122.6420296,45.5258978],[-122.6420292,45.5260078],[-122.6418512,45.5260075],[-122.6418513,45.5259925],[-122.6417948,45.5259923],[-122.6417947,45.5260075],[-122.6416169,45.5260071],[-122.6416173,45.5258971],[-122.6417709,45.5258974],[-122.6417713,45.5258069],[-122.6415392,45.5258065],[-122.6415381,45.5260978],[-122.6421065,45.5260988],[-122.6421076,45.5258076],[-122.6418786,45.5258071]]},
]
footprints.use(FOOTPRINTS, name='Salerno Apartments')
from _oregon_helpers import T,panels,band
from _oregon_finish import finish
b=B('93001563',wall=(0.88,0.83,0.72),roof=(0.58,0.33,0.2),trim=(0.94,0.9,0.82),accent=(0.5,0.3,0.2))
b.walls(7.6);band(b,3.7,3.95,'trim');band(b,7.3,7.6,'trim')
# street facades: south edge11? use long outer edges 12(south outer via pts) - panels on outer ring edges 11,12,13,14,15
panels(b,12,10,1.1,3.1,1.05,arch=True);panels(b,12,10,4.4,6.6,1.05)
panels(b,13,10,1.1,3.1,1.05,arch=True);panels(b,13,10,4.4,6.6,1.05)
panels(b,14,6,1.1,3.1,1.05,arch=True);panels(b,14,6,4.4,6.6,1.05)
panels(b,15,3,0.05,2.6,2.6,doors=(0,1,2))  # west basement garages approx
panels(b,11,5,1.1,3.1,1.05,arch=True);panels(b,11,5,4.4,6.6,1.05);panels(b,15,5,1.1,3.1,1.05,arch=True);panels(b,15,5,4.4,6.6,1.05)
# courtyard facades (inner ring edges 1..10)
for e,c in [(1,4),(2,2),(3,4),(7,2),(8,4),(9,2),(10,3)]:
 panels(b,e,c,1.2,3.2,1.0,arch=True);panels(b,e,c,4.5,6.7,1.0)
# tile hip roofs per wing (not over courtyard)
for (x,y,su,sv) in [(0,-8.8,43,10),(0,13.4,43,10),(-18.8,2.3,6.5,22),(19.4,2.3,6.5,22)]:
 t=T(b,x,y,0);t.hip(0,0,su,sv,7.6,9.4)
# corner towers/porch projections + central north bell tower
for x,y in [(-19.5,-11),(19.8,-11),(-19.5,15.8),(19.8,15.8)]:
 t=T(b,x,y,0);t.walls(0,0,4.6,4.6,9.0,0,'wall');t.hip(0,0,4.6,4.6,9.0,10.2)
t=T(b,0.3,13.2,0);t.walls(0,0,5.6,6.0,11.4,0,'wall');t.hip(0,0,5.6,6.0,11.4,12.6)
t.row('-v',0,0,5.6,6.0,2,8.6,10.8,0.85,arch=True);t.row('-v',0,0,5.6,6.0,1,0.1,3.4,1.9,arch=True)  # louvered arches + court arch
# south courtyard entrance arch between wings
t=T(b,0.2,-9.0,0);t.box(0,0,0,4.6,7.6,1.0,'wall');t.panel(0,-0.5,0,-1,0.05,3.8,3.0,'door',arch=True)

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
t=T(b,0.3,13.2,0);t.walls(0,0,4.2,4.6,13.1,11.2,'wall');t.hip(0,0,4.2,4.6,13.1,14.3);t.row('-v',0,0,4.2,4.6,2,11.6,12.8,0.9,arch=True);t.row('+v',0,0,4.2,4.6,2,11.6,12.8,0.9,arch=True)
finish(b,7.6,12.6,evidence='Sec7+photos: stucco Italian courtyard apts, 18 two-story townhouses round enclosed court, tile roofs, projecting corner towers/porches with battlement projections, 3-story central north bell tower with louvered arched attic + court arch, arched openings, iron balconies, basement garages.',gaps='Footprint traces outer+inner courtyard ring (accepted); wing roofs segmented to keep court open; balconies simplified to bands.',az=205)
