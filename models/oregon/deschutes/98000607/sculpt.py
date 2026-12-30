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
 {'gersId':'72ad8ba0-2184-4ad7-a30b-a88b8b25664b','version':2,
  'outline':[[-121.318548,44.057831],[-121.318429,44.057746],[-121.318289,44.057846],[-121.318409,44.057932],[-121.318548,44.057831]]},
]
footprints.use(FOOTPRINTS, name='Putnam, George Palmer and Dorothy Binney House')
from _oregon_tranche1_helpers import *
from _t10_helpers import openings,porch_front,columns_front,pediment_front,tower_corner,chimneys,dormers_front,crests,crenellate,balconies_front,awning_front,bay_front,flat_roof2
from _oregon_finish import finish
REF='98000607'; AZ=325
# Putnam, George Palmer and Dorothy Binney House, Bend — bespoke manual sculpt, tranche20
# Evidence read/viewed: Nomination: 1.5st Craftsman end-gabled bungalow 36x43ft, coursed shingles painted cream, overhanging eaves exposed rafter tails/gallows brackets, lean-to front porch tapered square columns on shingle railing, shed dormer front+rear, window bays; photo west main facade porch+dormer+gable
b=B(REF,wall=(0.88, 0.84, 0.72),roof=(0.36, 0.32, 0.28),trim=(0.94, 0.92, 0.86),accent=(0.45, 0.36, 0.26))
EAVE=3.6; TOTAL=6.4; FRONT=3  # front edge outward azimuth ~270deg per nomination/photo
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)  # foundation/basement plinth
b.gable_roof(EAVE,TOTAL,hip=False,axis=[-0.706,-0.709])  # footprint-following gable, ridge parallel front
openings(b,FRONT,1,EAVE,spacing=3.2,w=0.95,arch=False,storefront=False,win_h=1.55)
porch_front(b,FRONT,width_frac=0.66,depth=1.9,h=2.6,cols=4)
dormers_front(b,FRONT,1,EAVE,TOTAL)
chimneys(b,3,TOTAL+0.55)
bay_front(b,FRONT,1,EAVE,side=0.74,size=2.7)
# Independent review fix (separate reviewer, did not sculpt): held confirmed (oversize footprint); three brick chimneys per Sec7 (was one) and larger shed dormer; held flag retained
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
_x,_y=_front_pt(0.5,-1.4); dormer(b,_x,_y,EAVE+0.5,w=3.2,d=1.6,h=1.3,yaw=math.atan2(-_n[0],-_n[1]))
AZ=190  # render3 azimuth: principal front elevation (render2 azimuth showed rear/side)

finish(b,EAVE,TOTAL,['Nomination: 1.5st Craftsman end-gabled bungalow 36x43ft, coursed shingles painted cream, overhanging eaves exposed rafter tails/gallows brackets, lean-to front porch tapered square columns on shingle railing, shed dormer front+rear, window bays; photo west main facade porch+dormer+gable', 'Queue footprint 213m2 height 5.621133327484131 score 73.2 front edge 3 (az 270)'],['Garage 18x20ft separate contributing not modelled as separate volume', 'Render iteration in REVIEW'],materials=None,held=True,held_reason='Footprint 213m2 rectangle 13.4x15.7m vs nomination 36x43ft (11x13.1m,144m2) bungalow; oversize/merges porch-garage mass, needs rematch',mismatch='footprint-oversize',az=AZ,height_note='Eave/total from nomination stories/form + Overture height check; see evidence')
