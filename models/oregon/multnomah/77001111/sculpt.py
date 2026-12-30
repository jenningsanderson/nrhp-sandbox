#!/usr/bin/env python3
"""MANUAL 77001111 Sherlock: Sec7+photos. 1893-94 6-story red brick Sullivanesque,
100x100 quarter block, brick piers, round-arch bays floors 3-5 w/ 3 windows/bay,
6th rectangular, storefronts+central east entry, bracketed metal cornice."""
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
 {'gersId':'79af348f-38ef-4c7c-97bb-2a175f277d98','version':1,
  'outline':[[-122.6746055,45.5209707],[-122.6746582,45.5209847],[-122.6747981,45.5207264],[-122.6744314,45.5206289],[-122.6742916,45.5208872],[-122.6746055,45.5209707]]},
]
footprints.use(FOOTPRINTS, name='Sherlock Building')
from _oregon_helpers import T,panels,band
from _oregon_finish import finish
b=B('77001111',wall=(0.55,0.34,0.26),roof=(0.36,0.33,0.3),trim=(0.78,0.72,0.64),accent=(0.48,0.3,0.23))
b.walls(26.5);band(b,7.6,8.3,'trim');band(b,21.8,22.2,'accent');band(b,25.9,26.9,'trim',off=0.4)
for e,c in [(4,5),(1,6),(2,6),(3,6)]:
 panels(b,e,c,0.2,4.6,2.0,doors=(c//2,) if e==4 else ())  # storefronts / east entry
 panels(b,e,c,5.4,7.4,1.5)
 for s in range(3): panels(b,e,c,9.0+s*4.25,12.3+s*4.25,1.65,arch=True)  # arched bays
 panels(b,e,c,22.7,25.5,1.5)  # sixth story
b.flat_roof(26.5)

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
band(b,25.85,26.95,'trim',off=0.45);_ir_roof(26.62)
finish(b,26.5,26.9,evidence='Sec7+photos: 6-story red brick, 100x100ft, brick piers with stone trim, round-arch bays with 3 windows/bay on typical floors, arched 5th, rectangular 6th between belt courses, storefronts flanking central east entry, stucco frieze+sheet-metal cornice at 2nd and bracketed crown cornice.',gaps='Footprint chamfered pentagon accepted; south/west solid walls given rhythm (light-well only in text).',az=40,height_note='Queue 34.2m/6fl conflicts with floor heights in text (~27m); modelled from text/photos')
