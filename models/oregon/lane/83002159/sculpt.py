#!/usr/bin/env python3
"""MANUAL 83002159 Springfield Hospital: Sec7+photos. 1914 2-story shiplap
38x56, gable ridge long axis, cross gables sides, full-width 2-story front
(south) veranda solid railings, overhanging eaves brackets. HELD footprint."""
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
from _oregon_builder import B
from _oregon_helpers import T,panels,band
from _oregon_finish import finish
b=B('83002159',wall=(0.84,0.8,0.72),roof=(0.38,0.35,0.32),trim=(0.93,0.9,0.84),accent=(0.55,0.44,0.36))
b.walls(7.6);band(b,0,1.0,'stone')
for e,c in [(0,7),(4,7),(1,3),(5,3)]:
 panels(b,e,c,1.4,3.6,1.05,doors=(c//2,) if e==5 else ());panels(b,e,c,4.7,6.9,1.05)
# two-story south veranda (edge5 south)
b.porch(5,width_frac=0.98,h=3.8,depth=2.4);b.porch(5,width_frac=0.98,h=7.4,depth=2.4)
for e in (0,4):
 a,c=b.edges()[e];mx,my=(a[0]+c[0])/2,(a[1]+c[1])/2;n,L=b.outward(a,c)
 yaw=math.degrees(math.atan2(c[1]-a[1],c[0]-a[0]))
 t=T(b,mx-n[0]*1.0,my-n[1]*1.0,yaw);t.gable(0,0,5.0,3.2,7.6,9.3,axis='v')  # cross gables
b.gable_roof(7.6,10.2,axis=[0,1])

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
_ir_posts(5,7,3.55,off=1.9,size=0.2);_ir_posts(5,7,7.1,off=1.9,h0=3.55,size=0.2);_ir_rail(5,4.5,off=1.9);_ir_rail(5,8.0,off=1.9)
finish(b,7.6,10.2,evidence='Sec7+photos: 2-story shiplap 38x56ft, gable ridge follows long axis, small cross-axial gables centred in side elevations, full-width two-story south veranda solid railings on posts, overhanging eaves exposed rafters + triangular gable brackets.',gaps='HELD: footprint 318m2 13.8x24.5m vs nomination 38x56ft (~198m2); merged veranda/rear addition oversize.',held=True,held_reason='HELD footprint 318m2 vs 38x56ft nomination, merged/oversize',mismatch='footprint oversize',az=320)
