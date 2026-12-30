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
 {'gersId':'31457fc1-ccee-44b9-aaeb-3624c6324a39','version':2,
  'outline':[[-123.1314476,44.8809532],[-123.1314904,44.8809521],[-123.1314861,44.8808732],[-123.1314567,44.880874],[-123.1314523,44.8807943],[-123.1314202,44.8807952],[-123.1314217,44.8808228],[-123.1313681,44.8808243],[-123.1313713,44.8808831],[-123.1313446,44.8808838],[-123.1313478,44.8809427],[-123.1313719,44.880942],[-123.1313736,44.8809743],[-123.1314486,44.8809722],[-123.1314476,44.8809532]]},
]
footprints.use(FOOTPRINTS, name='Port-Manning House')
from _oregon_tranche1_helpers import *
from _t10_helpers import openings,porch_front,columns_front,pediment_front,tower_corner,chimneys,dormers_front,crests,crenellate,balconies_front,awning_front,bay_front,flat_roof2
from _oregon_finish import finish
REF='78002301'; AZ=55
# Port-Manning House, Salem — bespoke manual sculpt, tranche20
# Evidence read/viewed: Nomination: 2st 54x36ft tongue-and-groove cedar, hipped roof paired brackets/pendants paneled frieze, iron cresting 4ft at ridge, two 1st polygonal bays arcuated windows, front porch offset west on north facade; photo north elevation tall Italianate, bay + porch
b=B(REF,wall=(0.62, 0.58, 0.5),roof=(0.3, 0.28, 0.27),trim=(0.92, 0.9, 0.84),accent=(0.4, 0.3, 0.22))
EAVE=7.0; TOTAL=9.2; FRONT=12  # front edge outward azimuth ~0deg per nomination/photo
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)  # foundation/basement plinth
b.gable_roof(EAVE,TOTAL,hip=True,axis=[-0.999,-0.039])  # footprint-following hip (render1 bbox slab overhung irregular plan; fixed)
openings(b,FRONT,2,EAVE,spacing=3.2,w=0.95,arch=False,storefront=False,win_h=1.55)
porch_front(b,FRONT,width_frac=0.45,depth=1.9,h=2.75,cols=4)
bay_front(b,FRONT,2,EAVE,side=0.74,size=2.7)
# cresting moved to ridge in independent review
chimneys(b,1,TOTAL+0.55)
band(b,3.64,3.96,'trim',0.13)  # belt course between stories
# Independent review fix (separate reviewer, did not sculpt): iron ridge cresting was floating at front eave height; moved cresting to the hip ridge line per Sec7/photo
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
for _k in range(7):
 _t=-3.6+_k*1.2; b.box('trim',b.cx+_t,b.cy,TOTAL-0.1,TOTAL+0.45,0.6,0.1)
AZ=147  # render3 azimuth: principal front elevation (render2 azimuth showed rear/side)

finish(b,EAVE,TOTAL,['Nomination: 2st 54x36ft tongue-and-groove cedar, hipped roof paired brackets/pendants paneled frieze, iron cresting 4ft at ridge, two 1st polygonal bays arcuated windows, front porch offset west on north facade; photo north elevation tall Italianate, bay + porch', 'Queue footprint 153m2 height 6.662103176116943 score 73.2 front edge 12 (az 0)'],['Bracket/cresting ornament schematic', 'Render iteration in REVIEW'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form + Overture height check; see evidence')
