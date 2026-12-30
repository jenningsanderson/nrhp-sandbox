#!/usr/bin/env python3
"""MANUAL 96001068 Rogers: Sec7+photos. 1929 Arts&Crafts/Mediterranean, stone
ground/brick upper, clay tile, 2-story 26x35 main front-gable (ridge perp long
axis, extended east slope), 1-story cross-gable east living wing, west garage
via breezeway, massive stone east chimney, chapel, lancet stair window."""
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
 {'gersId':'a556f9d6-2901-47bd-a35c-1ced7757e655','version':2,
  'outline':[[-122.6628977,45.4131328],[-122.6628281,45.4131265],[-122.6628172,45.413187],[-122.6628868,45.4131934],[-122.6628832,45.4132121],[-122.6629313,45.4132164],[-122.6629338,45.4132019],[-122.6630327,45.413211],[-122.663034,45.4132041],[-122.6631306,45.413213],[-122.6631419,45.4131521],[-122.6630583,45.4131446],[-122.6630534,45.4131711],[-122.6630441,45.4131701],[-122.6630505,45.4131346],[-122.6629,45.413121],[-122.6628977,45.4131328]]},
]
footprints.use(FOOTPRINTS, name='Rogers, George, House')
from _oregon_helpers import T,panels,band
from _oregon_finish import finish
b=B('96001068',wall=(0.55,0.48,0.4),roof=(0.55,0.32,0.2),trim=(0.85,0.8,0.7),accent=(0.6,0.38,0.28))
b.walls(3.1,0,'stone')  # uncoursed stone ground story, footprint-rooted
# main volume (brick upper) + east wing + west garage, sited on footprint
m=T(b,0.5,-0.3,0);m.walls(0,0,11.5,10.0,5.9,3.1,'accent');m.gable(0,0,11.5,10.0,5.9,7.7,axis='v')
m.row('-v',0,0,11.5,10.0,4,1.0,2.7,1.15);m.row('-v',0,0,11.5,10.0,4,3.9,5.4,1.0,doors=())
m.panel(-1.5,-5.0,0,-1,0.05,2.6,1.15,'door')  # south entrance under hood gable
h=T(b,-1.0,-5.9,0);h.gable(0,0,2.6,1.6,3.0,3.9,axis='v')
e=T(b,9.0,-1.2,0);e.walls(0,0,6.8,7.6,3.7,0,'stone');e.gable(0,0,6.8,7.6,3.7,5.4,axis='u')
e.row('-v',0,0,6.8,7.6,3,0.9,2.9,1.3);e.row('+u',0,0,6.8,7.6,2,0.9,2.9,1.2)
g=T(b,-9.8,0.6,0);g.walls(0,0,7.2,7.0,3.5,0,'stone');g.gable(0,0,7.2,7.0,3.5,5.0,axis='v')
g.row('-v',0,0,7.2,7.0,2,0.05,2.5,2.0,'door')
br=T(b,-4.9,1.5,0);br.slab(0,0,3.2,4.5,3.3,'roof')  # breezeway/screened porch link
b.box('stone',12.4,-1.2,0,8.6,1.7,2.2)  # massive stone fireplace chimney, east end
c=T(b,7.5,3.6,0);c.walls(0,0,2.2,2.0,3.4,0,'stone');c.gable(0,0,2.2,2.0,3.4,4.6,axis='v');c.row('+v',0,0,2.2,2.0,2,1.1,2.7,0.55,arch=True)  # chapel, pointed-arch pair
panels(b,14,5,1.0,2.7,1.1)  # south streetfront rhythm on footprint edge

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
b.box('stone',12.1,-1.6,7.9,8.35,1.5,1.5)
for _dx in (-0.35,0.35): b.box('accent',12.1+_dx,-1.6,8.35,8.85,0.32,0.32)
finish(b,5.9,8.6,evidence='Sec7+photos: stone ground/brick upper, clay tile; main 26x35ft 2-story front-gable ridge perpendicular to long axis; 20x26ft 1-story cross-gable east wing; west garage+breezeway; massive stone east chimney; chapel pointed-arch pair; south hood-gable entrance.',gaps='Footprint merges house+garage+breezeway (accepted, volumes differentiated); extended east roof slope approximated.',az=320)
