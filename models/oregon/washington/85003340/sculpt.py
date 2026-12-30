#!/usr/bin/env python3
"""MANUAL 85003340 Schanen-Zolling: Sec7+photos. 1922 Dutch Colonial 1.5-story,
gambrel roof, shed dormers full front/rear, lapped boards ground/shingle upper,
2-story gable east wing, massive tapered stone west chimney, curved-pediment
entry, shutters, 6/1 sash."""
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
 {'gersId':'e3d15f19-7dfe-42f5-bd44-0e52b0c37363','version':1,
  'outline':[[-122.7492121,45.4708124],[-122.7490828,45.4707959],[-122.7490794,45.4708085],[-122.7490323,45.4708027],[-122.7490189,45.4708587],[-122.749064,45.4708643],[-122.7490624,45.4708724],[-122.7491937,45.4708889],[-122.7491971,45.4708773],[-122.749205,45.4708784],[-122.7492184,45.4708241],[-122.7492106,45.4708232],[-122.7492121,45.4708124]]},
]
footprints.use(FOOTPRINTS, name='Schanen-Zolling House')
from _oregon_helpers import T,panels,band
from _oregon_finish import finish
b=B('85003340',wall=(0.84,0.81,0.74),roof=(0.34,0.31,0.28),trim=(0.92,0.89,0.82),accent=(0.3,0.34,0.3))
b.walls(3.3);band(b,3.05,3.3,'trim')
panels(b,6,3,0.95,2.85,1.05,doors=(1,))  # north principal, tripartite
panels(b,0,3,0.95,2.85,1.05);panels(b,2,2,0.95,2.85,1.05)  # south
# gambrel lower slopes + shed dormers front/rear
b.walls(5.7,3.3,'roof',b._offset(-1.05))
for e in (6,0):
 a,c=b.edges()[e];n,L=b.outward(a,c);mx,my=(a[0]+c[0])/2,(a[1]+c[1])/2
 yaw=__import__('math').degrees(__import__('math').atan2(c[1]-a[1],c[0]-a[0]))
 t=T(b,mx+n[0]*-0.35,my+n[1]*-0.35,yaw);t.walls(0,0,L*0.82,1.5,5.75,3.5,'wall');t.slab(0,0,L*0.9,2.0,5.95,'roof')
 t.row('+v',0,0,L*0.82,1.5,3,4.0,5.45,0.95)
# east 2-story gable wing
t=T(b,7.6,-0.6,-8);t.walls(0,0,3.6,6.4,5.9,0,'wall');t.gable(0,0,3.6,6.4,5.9,7.7,axis='v')
t.row('+v',0,0,3.6,6.4,1,1.0,2.8,1.0);t.row('+v',0,0,3.6,6.4,1,4.0,5.5,1.0)
# tapered stone west chimney + centre cookstove chimney
b.box('stone',-6.2,0.6,0,3.4,1.9,1.9);b.box('stone',-6.2,0.6,3.4,8.4,0.95,0.95);b.box('stone',-6.2,0.6,8.4,8.75,1.25,1.25)
b.chimney(0.5,0.5,8.2)
b.porch(6,width_frac=0.24,h=3.15,depth=1.3)  # curved-pediment entry stoop approx
b.gable_roof(5.7,7.9,axis=[1,-0.16])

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
_ir_dormer(6,0.35,4.35,5.75,w=3.4,depth=1.9);_ir_dormer(6,0.68,4.35,5.75,w=3.4,depth=1.9)
finish(b,5.7,8.75,evidence='Sec7+photos: Dutch Colonial 1.5-story gambrel, shed dormers sweeping full front/rear, lapped boards ground + shingle upper, 2-story gable east wing, 6ft-base tapered stone west chimney with hooded head, curved-pediment entry, shutters, 6/1 sash.',gaps='Gambrel approximated by tapered offset + gable cap; dormer sweep on footprint edges.',az=160)
