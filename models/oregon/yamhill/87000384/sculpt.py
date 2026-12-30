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
 {'gersId':'68f1a0d3-312f-483a-87b7-f5ce85b71df8','version':4,
  'outline':[[-123.0773995,45.2211474],[-123.0774787,45.2212669],[-123.0775968,45.2212281],[-123.0775177,45.2211086],[-123.0773995,45.2211474]]},
]
footprints.use(FOOTPRINTS, name='Londershausen House')
from _oregon_tranche1_helpers import *
from _t10_helpers import openings,porch_front,columns_front,pediment_front,tower_corner,chimneys,dormers_front,crests,crenellate,balconies_front,awning_front,bay_front,flat_roof2
from _oregon_finish import finish
REF='87000384'; AZ=235
# Londershausen House, Dayton — bespoke manual sculpt, tranche20
# Evidence read/viewed: Nomination (Dayton survey): vernacular 2st + 1st rear wing, beveled California siding, steeply pitched gable roof boxed eaves, 1-over-1 sash plain surrounds, fixed diamond window centre 2nd front, centre front door, attached front porch hip roof wooden posts, rear shed dormer; photo long front porch + gable end
b=B(REF,wall=(0.85, 0.82, 0.73),roof=(0.36, 0.33, 0.3),trim=(0.94, 0.92, 0.86),accent=(0.5, 0.43, 0.35))
EAVE=6.0; TOTAL=8.6; FRONT=3  # front edge outward azimuth ~180deg per nomination/photo
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)  # foundation/basement plinth
b.gable_roof(EAVE,TOTAL,hip=False,axis=[0.908,0.420])  # footprint-following gable, ridge parallel front
openings(b,FRONT,2,EAVE,spacing=3.2,w=0.95,arch=False,storefront=False,win_h=1.55)
porch_front(b,FRONT,width_frac=0.66,depth=1.9,h=2.75,cols=4)
chimneys(b,1,TOTAL+0.55)
# Independent review fix (separate reviewer, did not sculpt): fixed diamond window centre of second-story front (Sec7/photo) was missing; diamond window and hip porch roof added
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
_x,_y=_front_pt(0.5,0.2); b.box('glass',_x,_y,4.5,5.5,0.85,0.14,yaw=_yaw+0.785)
_x,_y=_front_pt(0.5,1.0); cone(b,_x,_y,2.6,2.75,3.7,'roof',n=4)
AZ=350  # render3 azimuth: principal front elevation (render2 azimuth showed rear/side)

finish(b,EAVE,TOTAL,['Nomination (Dayton survey): vernacular 2st + 1st rear wing, beveled California siding, steeply pitched gable roof boxed eaves, 1-over-1 sash plain surrounds, fixed diamond window centre 2nd front, centre front door, attached front porch hip roof wooden posts, rear shed dormer; photo long front porch + gable end', 'Queue footprint 150m2 height 5.087879657745361 score 72.4 front edge 3 (az 180)'],['Diamond window not literal; survey text brief', 'Render iteration in REVIEW'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form + Overture height check; see evidence')
