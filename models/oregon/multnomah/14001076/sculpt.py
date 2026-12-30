#!/usr/bin/env python3
"""MANUAL 14001076 Rutherford: Sec7 read (Photos PDF not digitized, labelled).
c1905 1.5-story bungalow 24x56ft, steep hip roof, hip dormers S/E/N, tapered
SE chimney, canted bays S+E, gabled entry stoop S, asbestos shingle siding."""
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
 {'gersId':'cf10312e-be9a-403a-ab34-655c485140a6','version':1,
  'outline':[[-122.6569318,45.5523119],[-122.6569326,45.5521719],[-122.6568187,45.5521715],[-122.6568179,45.5523116],[-122.6569318,45.5523119]]},
]
footprints.use(FOOTPRINTS, name='Rutherford House')
from _oregon_helpers import T,panels,band
from _oregon_finish import finish
def dormer(b,x,y,yaw):
 t=T(b,x,y,yaw);t.walls(0,0,2.2,1.6,5.9,4.1,'wall');t.hip(0,0,2.2,1.6,5.9,6.8);t.row('+v',0,0,2.2,1.6,2,4.5,5.7,0.7)
def bay(b,x,y,yaw):
 t=T(b,x,y,yaw);t.walls(0,0,3.2,1.3,3.6,0,'wall');t.hip(0,0,3.2,1.3,3.6,4.3);t.row('+v',0,0,3.2,1.3,3,1.0,2.9,0.85)
b=B('14001076',wall=(0.72,0.68,0.6),roof=(0.32,0.29,0.26),trim=(0.9,0.87,0.8),accent=(0.52,0.34,0.26))
b.walls(4.1);band(b,3.55,3.8,'trim')
panels(b,1,3,0.9,3.0,1.05,doors=(1,))  # south facade centre entry
panels(b,2,4,0.9,3.0,1.0);panels(b,0,4,0.9,3.0,1.0);panels(b,3,2,0.9,3.0,1.0)
bay(b,-2.2,-7.6,-90);bay(b,4.9,-1.5,0)  # canted bays S (west of entry) + E, approx
b.porch(1,width_frac=0.3,h=3.4,depth=1.7)  # gabled entry stoop approx
dormer(b,0.9,-6.9,-90);dormer(b,4.2,1.0,0);dormer(b,0.9,7.0,90)
b.box('accent',4.6,-6.8,0,7.6,1.25,1.25);b.box('accent',4.6,-6.8,7.6,8.3,0.85,0.85)  # tapered SE chimney
b.chimney(0,3.5,8.0)
b.gable_roof(4.1,7.9,axis=[0,1],hip=True)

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
_ir_posts(1,2,3.3,off=1.5,size=0.24,frac=0.14);_ir_dormer(1,0.5,4.15,5.85,w=2.4)
b.box('trim',1.0,-9.75,0,3.1,3.4,0.55)
finish(b,4.1,8.3,evidence='Sec7 (Photos not digitized): 1.5-story bungalow 24x56ft rectangular, steep hip roof, hip dormers S/E/N, tapered exterior SE chimney + interior chimney, canted bays S+E, central south entry with gabled stoop, frieze, asbestos shingle over beveled siding.',gaps='SUBSTITUTE text-only: nomination Photos PDF is not-digitized notice; form from detailed Sec7 only.',az=320,materials=[{"kind":"nominationText","url":"https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/14001076.pdf","cache":"conflation/oregon/cache/14001076-Text.pdf"},{"kind":"nominationPhotosNotDigitized","url":"https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/14001076.pdf","note":"PDF states not yet digitized"}],height_note='Queue 8.2m/2fl approx matches ridge+chimney')
