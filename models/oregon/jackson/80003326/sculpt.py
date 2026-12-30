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
 {'gersId':'08e1e0f7-41bc-48ea-9b96-9173e7efb819','version':3,
  'outline':[[-122.9455724,42.3560276],[-122.9455834,42.3560412],[-122.9457105,42.3559847],[-122.9456031,42.3558518],[-122.9455543,42.3558735],[-122.9455918,42.35592],[-122.9454945,42.3559632],[-122.9455533,42.3560361],[-122.9455724,42.3560276]]},
]
footprints.use(FOOTPRINTS, name='McCredie, William, House')
from _oregon_tranche1_helpers import *
from _t10_helpers import openings,porch_front,columns_front,pediment_front,tower_corner,chimneys,dormers_front,crests,crenellate,balconies_front,awning_front,bay_front,flat_roof2
from _oregon_finish import finish
REF='80003326'; AZ=325
# McCredie, William, House, Central Point — bespoke manual sculpt, tranche20
# Evidence read/viewed: Nomination: frame 5in channel siding ~32ft front, central attic dormer front, hipped porch roof small decorative pediment, porch across north+front four columns square bases pilaster posts balcony railing, cornice-moulded windows, two interior brick chimneys corbelled; photos front 2st hip dormer full porch pediment
b=B(REF,wall=(0.87, 0.84, 0.75),roof=(0.36, 0.33, 0.3),trim=(0.94, 0.92, 0.86),accent=(0.5, 0.43, 0.35))
EAVE=6.6; TOTAL=9.0; FRONT=2  # front edge outward azimuth ~270deg per nomination/photo
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)  # foundation/basement plinth
b.gable_roof(EAVE,TOTAL,hip=True,axis=[0.515,-0.857])  # footprint-following hip (render1 bbox slab overhung irregular plan; fixed)
openings(b,FRONT,2,EAVE,spacing=3.2,w=0.95,arch=False,storefront=False,win_h=1.55)
porch_front(b,FRONT,width_frac=0.92,depth=1.9,h=2.75,cols=4)
# porch-roof pediment in independent review
dormers_front(b,FRONT,1,EAVE,TOTAL)
chimneys(b,2,TOTAL+0.55)
# Independent review fix (separate reviewer, did not sculpt): small decorative pediment emerges from porch roof, not main eave (Sec7/photo); eave pediment removed, porch pediment and balcony railing added
from _oregon_review_helpers import gablet as _gablet, arch_front as _arch, bay as _bay2
def _edge_az(_target):
 _best=None
 for _i,(_a,_c) in enumerate(b.edges()):
  _nn,_L=b.outward(_a,_c); _eaz=math.degrees(math.atan2(_nn[0],_nn[1]))%360
  _d=min(abs(_eaz-_target),360-abs(_eaz-_target))
  if _best is None or _d<_best[0]: _best=(_d,_i)
 return _best[1]
_a,_c=b.edges()[FRONT]; _n,_L=b.outward(_a,_c); _yaw=math.atan2(_c[1]-_a[1],_c[0]-_a[0])
def _front_pt(_t,_off=0):
 return (_a[0]+(_c[0]-_a[0])*_t+_n[0]*_off,_a[1]+(_c[1]-_a[1])*_t+_n[1]*_off)
_x,_y=_front_pt(0.5,1.85); b.box('trim',_x,_y,2.75,3.7,1.7,0.35,yaw=_yaw); b.box('trim',_x,_y,0.75,0.92,9.0,0.09,yaw=_yaw)
AZ=266  # render3 azimuth: principal front elevation (render2 azimuth showed rear/side)

finish(b,EAVE,TOTAL,['Nomination: frame 5in channel siding ~32ft front, central attic dormer front, hipped porch roof small decorative pediment, porch across north+front four columns square bases pilaster posts balcony railing, cornice-moulded windows, two interior brick chimneys corbelled; photos front 2st hip dormer full porch pediment', 'Queue footprint 182m2 height 7.069701671600342 score 72.2 front edge 2 (az 270)'],['Porch wrap simplified front only', 'Render iteration in REVIEW'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form + Overture height check; see evidence')
