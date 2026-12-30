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
 {'gersId':'01face28-dca6-496e-b3e4-c3179b336640','version':2,
  'outline':[[-123.0790591,45.2214148],[-123.0789645,45.221466],[-123.0790638,45.2215573],[-123.0791595,45.2215059],[-123.0790591,45.2214148]]},
]
footprints.use(FOOTPRINTS, name='Avery House')
from _oregon_tranche1_helpers import *
from _t10_helpers import openings,porch_front,columns_front,pediment_front,tower_corner,chimneys,dormers_front,crests,crenellate,balconies_front,awning_front,bay_front,flat_roof2
from _oregon_finish import finish
REF='87000329'; AZ=235
# Avery House, Dayton — bespoke manual sculpt, tranche20
# Evidence read/viewed: Nomination survey: square plan 1.5st front facade 3 bays first/2 second, shiplap cornerboards steep gable boxed eaves full returns, 1-over-1 sash lambs tongues decorative surrounds, front porch attached hip roof four turned posts wood railing; photo front gable full porch
b=B(REF,wall=(0.85, 0.82, 0.73),roof=(0.36, 0.33, 0.3),trim=(0.94, 0.92, 0.86),accent=(0.5, 0.43, 0.35))
EAVE=5.0; TOTAL=8.0; FRONT=0  # front edge outward azimuth ~180deg per nomination/photo
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)  # foundation/basement plinth
b.gable_roof(EAVE,TOTAL,hip=False,axis=[0.607,-0.795])  # footprint-following gable, ridge perpendicular front (front gable)
openings(b,FRONT,2,EAVE,spacing=3.2,w=0.95,arch=False,storefront=False,win_h=1.55)
porch_front(b,FRONT,width_frac=0.78,depth=1.9,h=2.75,cols=4)
chimneys(b,1,TOTAL+0.55)
# Independent review fix (separate reviewer, did not sculpt): front facade is 3 bays first story / 2 second with full hip-roof porch on four turned posts (Sec7 survey/photo); porch railing and centre door emphasis added, render azimuth corrected to front gable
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
_x,_y=_front_pt(0.5,1.8); b.box('trim',_x,_y,0.55,0.78,6.4,0.1,yaw=_yaw)
AZ=2  # render3 azimuth: principal front elevation (render2 azimuth showed rear/side)

finish(b,EAVE,TOTAL,['Nomination survey: square plan 1.5st front facade 3 bays first/2 second, shiplap cornerboards steep gable boxed eaves full returns, 1-over-1 sash lambs tongues decorative surrounds, front porch attached hip roof four turned posts wood railing; photo front gable full porch', 'Queue footprint 120m2 height 5.725274562835693 score 71.3 front edge 0 (az 180)'],['Survey text brief', 'Render iteration in REVIEW'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form + Overture height check; see evidence')
