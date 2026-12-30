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
 {'gersId':'7271ba75-c529-4214-b61c-5411decc859b','version':2,
  'outline':[[-121.519269,45.708625],[-121.519427,45.708631],[-121.519435,45.70853],[-121.519403,45.708528],[-121.519411,45.70843],[-121.519323,45.708427],[-121.519321,45.708446],[-121.519284,45.708445],[-121.519269,45.708625]]},
]
footprints.use(FOOTPRINTS, name='Duckwall, John C., House')
from _oregon_tranche1_helpers import *
from _t10_helpers import openings,porch_front,columns_front,pediment_front,tower_corner,chimneys,dormers_front,crests,crenellate,balconies_front,awning_front,bay_front,flat_roof2
from _oregon_finish import finish
REF='89000512'; AZ=55
# Duckwall, John C., House, Hood River — bespoke manual sculpt, tranche20
# Evidence read/viewed: Nomination: Vernacular/Colonial Revival 1.5st rectangular beveled siding full daylight basement south side Oak St hillside, intersecting gable composition roof boxed eaves, 2 brick chimneys corbelled caps, 1-over-1 sash cornice moldings black shutters upper, shallow bays north/west, curvilinear 1st porch north(front)/east eight large Tuscan posts; photos north/east bay porch gable
b=B(REF,wall=(0.86, 0.83, 0.74),roof=(0.36, 0.33, 0.3),trim=(0.94, 0.92, 0.86),accent=(0.3, 0.32, 0.3))
EAVE=4.8; TOTAL=7.6; FRONT=0  # front edge outward azimuth ~0deg per nomination/photo
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)  # foundation/basement plinth
b.gable_roof(EAVE,TOTAL,hip=False,axis=[0.054,0.999])  # footprint-following gable, ridge perpendicular front (front gable)
openings(b,FRONT,2,EAVE,spacing=3.2,w=0.95,arch=False,storefront=False,win_h=1.55)
porch_front(b,FRONT,width_frac=0.8,depth=1.9,h=2.75,cols=6)
bay_front(b,FRONT,2,EAVE,side=0.74,size=2.7)
chimneys(b,2,TOTAL+0.55)
# Independent review fix (separate reviewer, did not sculpt): curvilinear porch wraps north and east elevations (Sec7/photo), only north porch was modelled; east porch added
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
porch_front(b,_edge_az(93),width_frac=0.8,depth=1.9,h=2.75,cols=6)
AZ=142  # render3 azimuth: principal front elevation (render2 azimuth showed rear/side)

finish(b,EAVE,TOTAL,['Nomination: Vernacular/Colonial Revival 1.5st rectangular beveled siding full daylight basement south side Oak St hillside, intersecting gable composition roof boxed eaves, 2 brick chimneys corbelled caps, 1-over-1 sash cornice moldings black shutters upper, shallow bays north/west, curvilinear 1st porch north(front)/east eight large Tuscan posts; photos north/east bay porch gable', 'Queue footprint 239m2 height 6.333798885345459 score 71.6 front edge 0 (az 0)'],['Curvilinear porch approximated straight', 'Render iteration in REVIEW'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form + Overture height check; see evidence')
