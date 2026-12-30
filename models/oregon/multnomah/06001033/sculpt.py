#!/usr/bin/env python3
"""MANUAL 06001033 Sellwood YMCA: Sec7+photos. 2.5-story wood weatherboard
60x100, low pitched hip roof wide eaves, large dormers, 5-bay north front
paired tall sash + recessed entry, belt courses, 4-bay sides."""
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
 {'gersId':'dbacabf5-e757-4800-8cc6-fbc1d5d66c76','version':2,
  'outline':[[-122.651145,45.4646823],[-122.6511287,45.4646831],[-122.6511311,45.4649675],[-122.6513572,45.4649666],[-122.6513557,45.4647988],[-122.6513903,45.4647987],[-122.6513893,45.464682],[-122.651145,45.4646823]]},
]
footprints.use(FOOTPRINTS, name='Sellwood Branch YMCA')
from _oregon_helpers import T,panels,band
from _oregon_finish import finish
def dormer(b,x,y,yaw):
 t=T(b,x,y,yaw);t.walls(0,0,3.4,2.0,9.3,7.4,'wall');t.gable(0,0,3.4,2.0,9.3,10.3,axis='v');t.row('+v',0,0,3.4,2.0,2,7.9,9.1,0.85)
b=B('06001033',wall=(0.78,0.74,0.66),roof=(0.34,0.31,0.28),trim=(0.9,0.87,0.8),accent=(0.5,0.38,0.3))
b.walls(7.7);band(b,0.9,1.15,'trim');band(b,4.55,4.8,'trim');band(b,7.4,7.7,'trim')
panels(b,2,5,1.3,4.3,1.35,doors=(2,));panels(b,2,5,5.1,7.2,1.25)  # 5-bay north front
for e,c in [(1,5),(3,4),(6,5)]:
 panels(b,e,c,1.3,4.3,1.25);panels(b,e,c,5.1,7.2,1.15)
b.porch(2,width_frac=0.22,h=4.5,depth=1.6)  # recessed entry approx
dormer(b,0.8,18.6,0);dormer(b,8.2,8.0,-90);dormer(b,-8.6,8.0,90);dormer(b,0.8,-9.4,180)
b.chimney(-5,16,11.0)
b.gable_roof(7.7,9.9,axis=[0,1],hip=True)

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
_ir_dormer(2,0.32,7.75,9.15,w=3.0,depth=2.1);_ir_dormer(2,0.68,7.75,9.15,w=3.0,depth=2.1)
finish(b,7.7,10.3,evidence='Sec7+photos: 2.5-story weatherboard 60x100ft, low pitched roof wide eaves, large dormers, 5-bay north front with paired tall 6/1 sash flanking recessed entry, paired 2nd windows, belt courses, 4-bay east/west sides.',gaps='Rear gym/pool section fenestration simplified; queue height 6.5m below ridge.',az=150,height_note='Queue 6.50m vs 2.5-story+hip roof in photos')
