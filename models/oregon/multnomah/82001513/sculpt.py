#!/usr/bin/env python3
"""MANUAL 82001513 Spalding: Sec7+photos. 12-story (reads) 100x100 U-plan,
Doric limestone base 25ft, limestone 2nd, buff brick shaft 8 floors, terra-cotta
capital top2 pilasters, crowning entablature antefixes, balustrade parapet, 7 bays."""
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
 {'gersId':'d88e9535-d309-4da0-b104-df44c24b0d1e','version':1,
  'outline':[[-122.6749371,45.5197097],[-122.6747979,45.5199683],[-122.6751634,45.5200649],[-122.6752347,45.5199324],[-122.6753026,45.5198063],[-122.6752686,45.5197973],[-122.6751187,45.5197577],[-122.6749371,45.5197097]]},
]
footprints.use(FOOTPRINTS, name='Spalding Building')
from _oregon_helpers import T,panels,band
from _oregon_finish import finish
b=B('82001513',wall=(0.74,0.64,0.52),roof=(0.42,0.39,0.36),trim=(0.9,0.86,0.78),accent=(0.6,0.52,0.42))
b.walls(47.3);b.walls(7.6,0,'trim',b._offset(0.14));b.walls(11.2,7.6,'trim',b._offset(0.08))
band(b,7.6,8.2,'trim');band(b,11.2,11.7,'trim');band(b,38.6,39.2,'trim');band(b,46.3,47.6,'trim',off=0.4)
for e,c in [(0,7),(1,7),(2,5),(4,5),(6,6)]:
 panels(b,e,c,0.3,6.8,1.9,doors=(c//2,) if e==0 else ())
 panels(b,e,c,8.6,10.8,1.35)
 for s in range(8): panels(b,e,c,12.6+s*3.35,14.9+s*3.35,1.3)
 for s in range(2): panels(b,e,c,40.0+s*3.35,42.5+s*3.35,1.45)
b.flat_roof(47.3)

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
_ir_roof(47.55);band(b,46.7,47.6,'trim',off=0.4)
finish(b,47.3,47.6,evidence='Sec7+photos: reads 12 stories, 100x100ft U-plan, 7-bay facades, Doric limestone first floor ~25ft with tall windows, limestone 2nd, buff brick shaft 8 floors, terra-cotta capital top 2 with pilasters, crowning entablature with antefixes, balustrade parapet, fire escapes outer bays.',gaps='U light court north not in footprint polygon; ground remodel simplified to historic base.',az=40)
