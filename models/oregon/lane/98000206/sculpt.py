#!/usr/bin/env python3
"""MANUAL 98000206 Shinn Cottage: Sec7+photos. 1904 Queen Anne 1.5-story hip,
octagonal SE turret conical bellcast cap+finial, cutaway wrap veranda S+E
Tuscan columns, cant bays E, steep south gable dormer, patterned shingle frieze."""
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
b=B('98000206',wall=(0.84,0.8,0.71),roof=(0.33,0.3,0.27),trim=(0.93,0.9,0.84),accent=(0.55,0.42,0.32))
b.walls(3.9);band(b,3.45,3.9,'accent')  # patterned shingle frieze
panels(b,1,4,0.95,3.1,1.1,doors=(1,));panels(b,2,3,0.95,3.1,1.1);panels(b,5,3,0.95,3.1,1.05);panels(b,7,3,0.95,3.1,1.05)
b.porch(1,width_frac=0.85,h=3.35,depth=1.9);b.porch(2,width_frac=0.8,h=3.35,depth=1.9)  # wrap veranda S+E approx
t=T(b,8.6,-12.2,0);t.walls(0,0,4.6,4.6,6.2,0,'wall');t.pyramid(0,0,5.6,5.6,6.2,9.8);t.box(0,0,9.8,10.7,0.18,0.18,'trim')  # turret+finial
t.row('-v',0,0,4.6,4.6,2,4.3,5.8,0.85);t.row('+u',0,0,4.6,4.6,2,4.3,5.8,0.85)
for y in (-8.5,0.0):
 t=T(b,10.8,y,0);t.walls(0,0,1.5,3.4,3.6,0,'wall');t.hip(0,0,1.5,3.4,3.6,4.5);t.row('+u',0,0,1.5,3.4,3,1.0,3.0,0.8)  # cant bays E
d=T(b,1.5,-12.6,0);d.walls(0,0,2.0,1.8,6.0,3.8,'wall');d.gable(0,0,2.0,1.8,6.0,7.2,axis='v');d.row('-v',0,0,2.0,1.8,1,4.3,5.8,0.7)  # steep south dormer
b.gable_roof(3.9,7.4,axis=[1,0],hip=True)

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
t=T(b,7.2,-10.5,0);t.pyramid(0,0,4.6,4.6,6.9,9.6)
finish(b,3.9,10.7,evidence='Sec7+photos: Queen Anne 1.5-story hip-roof cottage, octagonal SE turret with conical bellcast tent roof+finial, cutaway wrap-around veranda S+E on Tuscan columns, cant bays east, steep south gable dormer, patterned-shingle frieze, rustic siding.',gaps='HELD: L footprint 308m2/19.6x25m merges cottage with rear/north volume (new garage zone in text), oversize vs 1.5-story cottage; veranda cutaway approximated.',held=True,held_reason='HELD footprint 308m2 L-shape merged cottage+rear/garage volume oversize',mismatch='footprint merged/oversize vs nomination cottage',az=320,height_note='Queue 4.51m below turret/ridge in photos')
