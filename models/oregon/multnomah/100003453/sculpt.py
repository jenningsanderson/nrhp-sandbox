#!/usr/bin/env python3
"""MANUAL 100003453 Sigglin Flats: Sec7 read (Photos not digitized, labelled).
1908 fourplex 2.5-story Craftsman/Shingle/Colonial, hip roof double front
(east) gables shingle-clad, lap siding, deep front porch + 2nd balcony,
east bay windows, decorative window groupings under gables."""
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
 {'gersId':'a73f8ca6-b57c-4f71-ad3c-95ab3ec85ffb','version':1,
  'outline':[[-122.6497326,45.5176967],[-122.649733,45.5178311],[-122.6499857,45.517831],[-122.6499875,45.5176963],[-122.6497326,45.5176967]]},
]
footprints.use(FOOTPRINTS, name='Sigglin, Charles O., Flats')
from _oregon_helpers import T,panels,band
from _oregon_finish import finish
b=B('100003453',wall=(0.78,0.72,0.62),roof=(0.36,0.32,0.28),trim=(0.92,0.89,0.82),accent=(0.55,0.42,0.32))
b.walls(7.0);band(b,3.4,3.65,'trim')
panels(b,0,4,1.0,3.0,1.15,doors=(1,2));panels(b,0,4,4.2,6.4,1.1)  # east primary
for e,c in [(1,5),(2,4),(3,5)]:
 panels(b,e,c,1.0,3.0,1.1);panels(b,e,c,4.2,6.4,1.05)
b.porch(0,width_frac=0.9,h=3.45,depth=1.8)  # deep front porch
t=T(b,9.6,1.5,0);t.slab(0,0,1.8,12.5,3.7,'trim');t.box(0.85,0,3.7,4.55,0.12,12.5,'trim')  # balcony
for y in (-2.8,5.8):  # double front gables
 t=T(b,6.8,y,0);t.walls(0,0,3.4,5.6,8.6,6.8,'accent');t.gable(0,0,3.4,5.6,8.6,10.2,axis='u')
 t.row('+u',0,0,3.4,5.6,3,7.2,8.4,0.8)
for y in (-2.8,5.8):
 t=T(b,8.3,y,0);t.walls(0,0,1.4,4.2,3.4,0,'wall');t.row('+u',0,0,1.4,4.2,3,1.0,3.0,0.95)  # east bays
b.gable_roof(7.0,10.0,axis=[1,0],hip=True)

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
_ir_posts(0,5,3.45,off=1.95,size=0.24);_ir_rail(0,4.55,off=1.95)
finish(b,7.0,10.2,evidence='Sec7 (Photos not digitized): 2.5-story fourplex Craftsman/Shingle/Colonial, hip roof with double front-facing shingle gables, lap siding, deep front porch + second-story balcony, east shallow bay windows with 3 sash each, decorative groupings under gables.',gaps='SUBSTITUTE text-only: Photos PDF PNG placeholder; east primary facade from Sec7.',az=35,materials=[{"kind":"nominationText","url":"https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100003453.pdf","cache":"conflation/oregon/cache/100003453-Text.pdf"},{"kind":"nominationPhotosNotDigitized","url":"https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100003453.pdf","note":"PNG placeholder"}])
