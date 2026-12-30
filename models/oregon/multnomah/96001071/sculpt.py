#!/usr/bin/env python3
"""MANUAL 96001071 SP&S Warehouse: Sec7+photos. 3-story red brick Romanesque
100x175, stepped parapet, rusticated stone base, 5-bay south facade round-arch
central portal + tripartite arched windows, paired upper windows, loading dock north."""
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
 {'gersId':'be1284ea-a77f-493c-941c-78f5b917f820','version':1,
  'outline':[[-122.68819,45.5361569],[-122.6885872,45.5362172],[-122.6885749,45.5357707],[-122.6880614,45.5357876],[-122.6880694,45.5361164],[-122.6881898,45.5361164],[-122.68819,45.5361569]]},
]
footprints.use(FOOTPRINTS, name='Spokane, Portland and Seattle Railroad Warehouse')
from _oregon_helpers import T,panels,band
from _oregon_finish import finish
b=B('96001071',wall=(0.52,0.32,0.25),roof=(0.4,0.37,0.34),trim=(0.8,0.74,0.65),accent=(0.45,0.28,0.22))
b.walls(12.6);band(b,0,1.1,'stone');band(b,12.1,12.9,'accent')
# south edge2, west edge1, north edge0, east edge3
panels(b,2,7,0.8,4.2,1.7,arch=True,doors=(3,));panels(b,2,8,5.4,8.2,1.2);panels(b,2,8,9.2,12.0,1.2,arch=True)
panels(b,1,9,0.8,4.2,1.5,arch=True);panels(b,1,10,5.4,8.2,1.15);panels(b,1,10,9.2,12.0,1.15,arch=True)
panels(b,0,6,5.4,8.2,1.15);panels(b,0,6,9.2,12.0,1.15,arch=True);panels(b,0,2,0.8,4.0,1.9,doors=(0,1),ts=[0.3,0.7])
t=T(b,-4,-29.5,0);t.slab(0,0,34,2.2,1.0,'stone')  # loading dock approx south/north labelled in gaps
band(b,12.6,12.95,'trim',off=0.18)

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
_ir_roof(12.72);band(b,12.15,12.9,'accent',off=0.28)
finish(b,12.6,12.9,evidence='Sec7+photos: 3-story red brick Romanesque warehouse 100x175ft, stepped parapet, rusticated stone base, 5-bay symmetrical south facade with round-arch central portal/sidelights/fanlight + tripartite arched ground windows, paired upper windows with relieving arches, north loading-dock doors, east blind wall.',gaps='Angled north wall in footprint; dock placement approximated.',az=215)
