#!/usr/bin/env python3
"""MANUAL 100006126 Rice House. NPS Text/Photos NOT digitized (PNG placeholder);
substitute: 1915 side-gabled Colonial Revival, Palladian window, c.1930 south photo
viewed (realestateagentpdx summary of nomination). South pedimented gable, full
porch+balcony, east dormers/chimney/side porch. Overture footprint roots it."""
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
 {'gersId':'cb9773c7-30f8-4a38-b242-1bf272cbb86f','version':4,
  'outline':[[-118.7895116,45.6768354],[-118.7895181,45.6769683],[-118.7896751,45.6769645],[-118.7896677,45.6768129],[-118.7895579,45.6768155],[-118.7895588,45.6768342],[-118.7895116,45.6768354]]},
]
footprints.use(FOOTPRINTS, name='Rice, Gonzalez M. and Maude R., House')
from _oregon_helpers import T,panels,band
from _oregon_finish import finish
def dormer(b,x,y,yaw):
 t=T(b,x,y,yaw);t.walls(0,0,1.6,1.4,7.6,5.9,'wall');t.gable(0,0,1.6,1.4,7.6,8.5,axis='v');t.row('+v',0,0,1.6,1.4,1,6.2,7.4,0.8)
b=B('100006126',wall=(0.86,0.83,0.76),roof=(0.28,0.25,0.23),trim=(0.94,0.92,0.86),accent=(0.52,0.3,0.22))
b.walls(6.3);band(b,3.15,3.35,'trim');band(b,6.05,6.3,'trim')
panels(b,0,4,1.0,2.8,1.0);panels(b,0,4,4.0,5.8,1.0)  # east
panels(b,2,4,1.0,2.8,1.0);panels(b,2,4,4.0,5.8,1.0)  # west
panels(b,3,3,0.9,2.9,1.1,doors=(1,));panels(b,3,3,4.0,5.8,1.0)  # south behind porch
panels(b,3,3,6.7,8.1,0.75,arch=True)  # Palladian in pediment (approx)
b.porch(3,width_frac=0.96,h=3.25,depth=1.8)  # south porch
t=T(b,-3.2,-7.6,0);t.slab(0,0,8.6,2.3,3.45,'trim');t.box(0,-1.05,3.45,4.25,8.6,0.12,'trim')  # balcony rail
b.porch(0,width_frac=0.22,h=3.1,depth=1.6)  # east side entrance porch in photo
dormer(b,3.2,2.0,-90);dormer(b,3.2,6.5,-90);dormer(b,-6.6,4.0,90)
b.box('accent',2.6,-3.2,0,10.6,1.0,1.0)  # tall brick chimney SE of pediment
b.gable_roof(6.3,9.5,axis=[0,1])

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
_ir_posts(3,6,3.25,off=1.75,size=0.24);_ir_rail(3,4.25,off=1.75)
_ir_posts(0,2,3.1,off=1.55,size=0.2,frac=0.2)
finish(b,6.3,10.6,evidence='SUBSTITUTE (NPS not digitized): 1915 side-gabled Colonial Revival; c1930 south photo viewed: pedimented south gable with Palladian window, 2.5-story white siding, full south porch with balcony above, east-slope dormers, tall brick chimney, east side porch.',gaps='Nomination Text/Photos return PNG placeholder; substitute summary+photo only, north/rear undocumented.',az=320,materials=[{"kind":"substituteSummaryPhoto","url":"https://realestateagentpdx.com/10-new-oregon-homes-and-places-added-to-the-national-historic-registry/20864","note":"NPS PDFs not digitized (PNG placeholder in cache .bad)"},{"kind":"nrhpAsset","url":"https://npgallery.nps.gov/AssetDetail/NRIS/100006126"}],height_note='Queue 4.56m conflicts with 2.5-story photo; modelled ~9.5m ridge')
