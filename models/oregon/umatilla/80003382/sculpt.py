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
 {'gersId':'60040e5c-c482-4274-aa7f-1271021543ce','version':4,
  'outline':[[-118.7827518,45.6747614],[-118.7829597,45.6747106],[-118.7829087,45.6746088],[-118.7826927,45.6746616],[-118.7827086,45.6746933],[-118.7826617,45.6747047],[-118.7826826,45.6747465],[-118.7827376,45.6747331],[-118.7827518,45.6747614]]},
]
footprints.use(FOOTPRINTS, name='Sommerville, Edgar, House')
from _oregon_tranche1_helpers import *
from _t10_helpers import openings,porch_front,columns_front,pediment_front,tower_corner,chimneys,dormers_front,crests,crenellate,balconies_front,awning_front,bay_front,flat_roof2
from _oregon_finish import finish
REF='80003382'; AZ=325
# Sommerville, Edgar, House, Pendleton — bespoke manual sculpt, tranche20
# Evidence read/viewed: Nomination: Queen Anne vernacular Pendleton type pristine white exterior, 2st cruciform gabled farmhouse enfolded massive sweeping roof, verandas dormers chimneys short/octagonal tower attached gazebo, approached NW/SW, west elevation 5th St; photos north/west sweeping roof wraparound veranda round tower/gazebo
b=B(REF,wall=(0.92, 0.9, 0.85),roof=(0.38, 0.35, 0.32),trim=(0.96, 0.95, 0.92),accent=(0.55, 0.5, 0.44))
EAVE=6.2; TOTAL=9.4; FRONT=1  # front edge outward azimuth ~270deg per nomination/photo
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)  # foundation/basement plinth
b.gable_roof(EAVE,TOTAL,hip=False,axis=[-0.943,-0.332])  # footprint-following gable, ridge perpendicular front (front gable)
openings(b,FRONT,2,EAVE,spacing=3.2,w=0.95,arch=False,storefront=False,win_h=1.55)
porch_front(b,FRONT,width_frac=0.82,depth=1.9,h=2.75,cols=4)
tower_corner(b,FRONT,side=1,size=3.2,h=7.6,roof_h=2.4,octagon=True)
dormers_front(b,FRONT,2,EAVE,TOTAL)
chimneys(b,4,TOTAL+0.55)
# Independent review fix (separate reviewer, did not sculpt): circular gazebo with conical roof (NW, Sec7/photo) was missing and chimneys are four (was two); gazebo added opposite octagonal tower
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
_x,_y=_front_pt(0.08,1.6); prism(b,_x,_y,1.9,0,2.9,'trim',n=12); cone(b,_x,_y,2.25,2.9,5.2,'roof',n=12)
AZ=254  # render3 azimuth: principal front elevation (render2 azimuth showed rear/side)

finish(b,EAVE,TOTAL,['Nomination: Queen Anne vernacular Pendleton type pristine white exterior, 2st cruciform gabled farmhouse enfolded massive sweeping roof, verandas dormers chimneys short/octagonal tower attached gazebo, approached NW/SW, west elevation 5th St; photos north/west sweeping roof wraparound veranda round tower/gazebo', 'Queue footprint 231m2 height 5.45314359664917 score 72.7 front edge 1 (az 270)'],['Cruciform roof simplified single gable; gazebo as octagonal tower', 'Render iteration in REVIEW'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form + Overture height check; see evidence')
