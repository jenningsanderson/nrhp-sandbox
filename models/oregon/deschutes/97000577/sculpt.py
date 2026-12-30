#!/usr/bin/env python3
"""MANUAL 97000577 Sather: Sec7+photos. 1911 2-story foursquare pyramidal
hip roof, N/S hip projections, north pavilion wrapped 3 sides by shed veranda
Tuscan colonnade + pedimented central gable, wide hip dormer, jettied string
course, drop siding, modillion eaves."""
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
 {'gersId':'a7fdfa8f-bded-4b84-9984-e97c11b9ce5f','version':2,
  'outline':[[-121.319097,44.056052],[-121.318946,44.056053],[-121.318949,44.056217],[-121.319099,44.056216],[-121.319097,44.056052]]},
]
footprints.use(FOOTPRINTS, name='Sather, Evan Andreas, House')
from _oregon_helpers import T,panels,band
from _oregon_finish import finish
b=B('97000577',wall=(0.85,0.82,0.75),roof=(0.32,0.29,0.26),trim=(0.93,0.9,0.84),accent=(0.5,0.36,0.28))
b.walls(6.5);band(b,3.25,3.6,'trim',off=0.16)  # flared jettied string course
panels(b,2,3,1.0,2.9,1.15,doors=(1,));panels(b,2,3,4.1,5.9,1.15)  # north main facade
panels(b,0,3,1.0,2.9,1.1);panels(b,0,3,4.1,5.9,1.1)
panels(b,1,4,1.0,2.9,1.1);panels(b,1,4,4.1,5.9,1.1)
panels(b,3,4,1.0,2.9,1.1);panels(b,3,4,4.1,5.9,1.1)
b.porch(2,width_frac=0.98,h=3.35,depth=2.4)  # north veranda
b.porch(1,width_frac=0.55,h=3.35,depth=1.2);b.porch(3,width_frac=0.55,h=3.35,depth=1.2)  # wrap sides approx
t=T(b,1.1,12.6,0);t.gable(0,0,3.4,2.2,3.35,4.5,axis='v')  # pedimented gable over central porch bay
d=T(b,1.1,8.6,0);d.walls(0,0,4.6,2.2,7.9,6.2,'wall');d.hip(0,0,4.6,2.2,7.9,8.8);d.row('+v',0,0,4.6,2.2,2,6.6,7.7,0.9)  # wide hip dormer
b.chimney(2.5,-2,9.8)
b.gable_roof(6.5,8.7,axis=[0,1],hip=True)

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
_ir_posts(2,7,3.35,off=2.35,size=0.24);_ir_posts(1,4,3.35,off=1.15,size=0.22,frac=0.5);_ir_posts(3,4,3.35,off=1.15,size=0.22,frac=0.5)
finish(b,6.5,8.7,evidence='Sec7+photos: 2-story foursquare pyramidal hip roof, north pavilion wrapped 3 sides by shed veranda Tuscan colonnade with pedimented central gable, wide hip dormer, flared jettied string course, drop siding, wide 1/1 windows singly+paired, modillion eaves.',gaps='Footprint rectangle includes veranda zone; porch wrap approximated on 3 sides.',az=170,materials=[{"kind":"nominationText","url":"https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/97000577.pdf","cache":"conflation/oregon/cache/97000577-Text.pdf"},{"kind":"nominationPhotos","url":"https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/97000577.pdf","cache":"conflation/oregon/cache/97000577-Photos.pdf"}],height_note='Queue 5.56m is eave-ish; ridge modelled 10m from photos')
