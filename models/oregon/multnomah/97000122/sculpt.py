#!/usr/bin/env python3
"""MANUAL 97000122 San Farlando: Sec7+photos. 1929 L-shaped 2-story brick,
low tile hip roof, tripartite 1st windows/paired 2nd, corbelled diamond
spandrels, dentil cornice, east-end 2-story gabled bay w/ arched window."""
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
 {'gersId':'af895566-74e2-4a4e-a70f-14be5c2b02cb','version':1,
  'outline':[[-122.6359807,45.5124099],[-122.635962,45.5124099],[-122.6359622,45.5123518],[-122.6359825,45.5123519],[-122.6359827,45.5123056],[-122.6359961,45.5123056],[-122.6359963,45.5122656],[-122.6359815,45.5122656],[-122.6359816,45.5122522],[-122.6359949,45.5122522],[-122.6359952,45.5121884],[-122.6358918,45.5121882],[-122.6358917,45.512202],[-122.635847,45.5122019],[-122.6358471,45.5121866],[-122.6357393,45.5121864],[-122.6357392,45.5122049],[-122.635695,45.5122048],[-122.6356949,45.5122257],[-122.6355505,45.5122255],[-122.6355506,45.5121983],[-122.6354767,45.5121982],[-122.6354762,45.5123203],[-122.6357388,45.5123208],[-122.6357389,45.5122761],[-122.6357896,45.5122762],[-122.6357895,45.5122861],[-122.635839,45.5122862],[-122.6358392,45.5122528],[-122.6359123,45.512253],[-122.6359123,45.5122654],[-122.6358719,45.5122654],[-122.6358717,45.5123151],[-122.6358277,45.512315],[-122.6358272,45.5124547],[-122.6359805,45.512455],[-122.6359807,45.5124099]]},
]
footprints.use(FOOTPRINTS, name='San Farlando Apartments')
from _oregon_helpers import T,panels,band
from _oregon_finish import finish
b=B('97000122',wall=(0.48,0.3,0.23),roof=(0.5,0.3,0.2),trim=(0.84,0.8,0.72),accent=(0.42,0.26,0.2))
b.walls(6.3);band(b,0.0,0.55,'trim');band(b,5.95,6.3,'accent')
for e,c in [(10,3),(14,3),(18,4)]:  # south street facade
 panels(b,e,c,1.0,3.0,1.5);panels(b,e,c,3.9,5.7,1.15)
for e,c in [(1,2),(3,2),(5,1),(9,2)]:  # west street facade
 panels(b,e,c,1.0,3.0,1.5);panels(b,e,c,3.9,5.7,1.15)
for e,c in [(22,6),(33,5),(34,3)]:  # courtyard facades
 panels(b,e,c,1.0,2.9,1.1,doors=(0,));panels(b,e,c,3.9,5.7,1.1)
# east-end gabled bay
t=T(b,25.5,-7.4,0);t.walls(0,0,5.8,3.4,6.5,0,'wall');t.gable(0,0,5.8,3.4,6.5,7.8,axis='v')
t.row('-v',0,0,5.8,3.4,1,0.8,3.4,1.7,arch=True);t.row('-v',0,0,5.8,3.4,3,4.0,6.0,0.8)
b.gable_roof(6.3,8.0,axis=[1,0],hip=True)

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
t=T(b,25.5,-7.4,0);t.gable(0,0,6.2,3.8,6.5,8.15,axis='v');t.row('-v',0,0,5.8,3.4,1,0.8,3.4,1.85,arch=True);band(b,6.05,6.35,'accent',off=0.16)
finish(b,6.3,8.2,evidence='Sec7+photos: L-shaped 2-story brick, low tile-clad hip roof, tripartite ground/paired upper windows, corbelled diamond spandrels + dentil cornice, concrete watertable, east-end 2-story end-gabled bay with large arched ground window + 3 elongated upper windows.',gaps='Companion mirror building east excluded per nomination; footprint L accepted as nominated building.',az=215)
