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
from footprint_builder import B,record,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'1e1fa8f6-194b-44c7-bd9b-3d8e2f7b6a37','version':1,
  'outline':[[-122.6733206,45.5149415],[-122.6735328,45.5149957],[-122.6736236,45.5148242],[-122.6735644,45.5148091],[-122.6735457,45.514845],[-122.673347,45.5147943],[-122.6733256,45.5148355],[-122.6733699,45.5148468],[-122.6733206,45.5149415]]},
]
footprints.use(FOOTPRINTS, name='Visitors Information Center')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
from _oregon_review_helpers import *
REF='10000801'; AZ=85
# Visitors Information Center, Portland — bespoke manual sculpt, tranche17
# Evidence read/viewed: Visitors Information Center 1947-48 John Yeon, International/Northwest Regional, low flat-roof painted plywood+glass, west front inset glass window-wall double doors between enclosed volumes diff heights one 2st rest 1st, wood verticals 3ft modules, south glass between pavilions, east 12ft pergola+garden shed, pinwheel pavilions around glass center. Photos PDF not digitized; embedded Text Photos 1-9 exterior viewed west/south/east/pergola
b=B(REF,wall=(0.78, 0.72, 0.62),roof=(0.35, 0.34, 0.32),trim=(0.28, 0.28, 0.27),accent=(0.25, 0.3, 0.28))
EAVE=4.6; TOTAL=7.0; FRONT=1  # front edge outward normal [-0.94, 0.35], L=20.2m
b.walls(EAVE,mat='wall')
b.flat_roof(EAVE)
panels(b,0,12,0.35,3.95,w=1.15,arch=False,door_at=None)  # edge 0 L=17.6m floor0
panels(b,1,13,0.35,3.95,w=1.15,arch=False,door_at=6)  # edge 1 L=20.2m floor0
panels(b,2,3,0.35,3.95,w=1.15,arch=False,door_at=None)  # edge 2 L=4.9m floor0
panels(b,3,3,0.35,3.95,w=1.15,arch=False,door_at=None)  # edge 3 L=4.2m floor0
panels(b,4,11,0.35,3.95,w=1.15,arch=False,door_at=None)  # edge 4 L=16.5m floor0
panels(b,5,3,0.35,3.95,w=1.15,arch=False,door_at=None)  # edge 5 L=4.9m floor0
panels(b,6,2,0.35,3.95,w=1.15,arch=False,door_at=None)  # edge 6 L=3.7m floor0
panels(b,7,7,0.35,3.95,w=1.15,arch=False,door_at=None)  # edge 7 L=11.2m floor0
b.box('wall',min(p[0] for p in b.pts)+3.4,b.cy+2.0,4.6,7.0,5.6,6.2,yaw=-0.35)  # two-story west pavilion upper volume, aligned to street grid
b.porch(7,width_frac=0.9,h=3.6,depth=2.6)  # east pergola approx
# Independent review fix (tranche17): east pergola (embedded Photos 8-9) was a porch slab and west glass window-wall read weakly; added pergola posts/beams and full-height glass band.
a,c=b.edges()[7]; n,L=b.outward(a,c)
for _t in (0.08,0.3,0.52,0.74,0.95): b.box('trim',a[0]+(c[0]-a[0])*_t+n[0]*2.4,a[1]+(c[1]-a[1])*_t+n[1]*2.4,0,3.6,0.18,0.18)
b.box('trim',(a[0]+c[0])/2+n[0]*1.2,(a[1]+c[1])/2+n[1]*1.2,3.6,3.8,L*0.95,2.8,yaw=math.atan2(c[1]-a[1],c[0]-a[0])); band2(b,0.4,4.3,'glass',0.06)
finish(b,EAVE,TOTAL,['Visitors Information Center 1947-48 John Yeon, International/Northwest Regional, low flat-roof painted plywood+glass, west front inset glass window-wall double doors between enclosed volumes diff heights one 2st rest 1st, wood verticals 3ft modules, south glass between pavilions, east 12ft pergola+garden shed, pinwheel pavilions around glass center. Photos PDF not digitized; embedded Text Photos 1-9 exterior viewed west/south/east/pergola', 'Queue footprint Nonem2 height None floors 1 score 76.5 front edge 1 extents 20.4x21.4m'],['Photos PDF not digitized; embedded exterior photos in Text PDF viewed (embedded-photo, not substitute)', 'Pergola/garden shed approximated; pavilion heights from text/photos', 'Render iteration in REVIEW'],materials=[{'kind': 'nominationTextEmbeddedPhotos', 'url': 'https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/10000801.pdf', 'cache': 'conflation/oregon/cache/10000801-Text.pdf', 'note': 'Photos PDF not digitized (placeholder); exterior photos embedded in Text PDF viewed'}, {'kind': 'nrhpAsset', 'url': 'https://npgallery.nps.gov/AssetDetail/NRIS/10000801'}],held=False,held_reason=None,mismatch=None,az=AZ,height_note='Nomination stories/form checked vs Overture height; see evidence')
