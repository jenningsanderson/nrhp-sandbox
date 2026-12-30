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
 {'gersId':'f7b5521e-ace8-4ed9-9ad3-d99eee3c964b','version':1,
  'outline':[[-122.6181184,45.543409],[-122.6181244,45.5434197],[-122.6181561,45.5434113],[-122.6181501,45.5433996],[-122.6181832,45.5433912],[-122.6181727,45.5433708],[-122.6181975,45.5433645],[-122.6181448,45.5432588],[-122.61812,45.5432651],[-122.6181185,45.5432622],[-122.6180412,45.5432812],[-122.6180697,45.5433365],[-122.6180407,45.5433439],[-122.6180693,45.5434002],[-122.61809,45.5433949],[-122.6181004,45.5434133],[-122.6181184,45.543409]]},
]
footprints.use(FOOTPRINTS, name='Tannler--Armstrong House')
from _oregon_tranche1_helpers import *
from _t10_helpers import openings,porch_front,columns_front,pediment_front,tower_corner,chimneys,dormers_front,crests,crenellate,balconies_front,awning_front,bay_front,flat_roof2
from _oregon_finish import finish
REF='02000948'; AZ=145
# Tannler--Armstrong House, Portland — bespoke manual sculpt, tranche20
# Evidence read/viewed: Nomination: English Cottage 1924 stucco over hollow clay tile, rolling mock-thatched roof intersecting gables eyebrow dormers, 2st two intersecting volumes projecting front-end-gable volume off centre, arched doorways decorative brick, narrow paired small-pane windows, red brick belt course, daylight basement west (front east); photos white stucco front gable arched brick entry balcony eyebrow dormer
b=B(REF,wall=(0.9, 0.87, 0.8),roof=(0.36, 0.33, 0.3),trim=(0.94, 0.92, 0.88),accent=(0.48, 0.3, 0.24))
EAVE=6.4; TOTAL=9.2; FRONT=11  # front edge outward azimuth ~90deg per nomination/photo
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)  # foundation/basement plinth
b.gable_roof(EAVE,TOTAL,hip=False,axis=[0.941,0.337])  # footprint-following gable, ridge perpendicular front (front gable)
openings(b,FRONT,2,EAVE,spacing=3.2,w=0.95,arch=False,storefront=False,win_h=1.55)
dormers_front(b,FRONT,1,EAVE,TOTAL)
balconies_front(b,FRONT,2,EAVE,count=1)
band(b,3.33,3.65,'trim',0.13)  # belt course between stories
# Independent review fix (separate reviewer, did not sculpt): red brick belt course is at foundation/first-story division (Sec7), not mid-wall trim; brick belt and eyebrow dormer added, balconies reduced to entry balcony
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
band(b,0.55,0.95,'accent',0.16)
_x,_y=_front_pt(0.5,-1.2); b.box('wall',_x,_y,EAVE+0.35,EAVE+1.05,3.4,1.3,yaw=_yaw); b.box('roof',_x,_y,EAVE+1.05,EAVE+1.35,3.8,1.7,yaw=_yaw)
AZ=75  # render3 azimuth: principal front elevation (render2 azimuth showed rear/side)

finish(b,EAVE,TOTAL,['Nomination: English Cottage 1924 stucco over hollow clay tile, rolling mock-thatched roof intersecting gables eyebrow dormers, 2st two intersecting volumes projecting front-end-gable volume off centre, arched doorways decorative brick, narrow paired small-pane windows, red brick belt course, daylight basement west (front east); photos white stucco front gable arched brick entry balcony eyebrow dormer', 'Queue footprint 143m2 height 9.2 score 72.5 front edge 11 (az 90)'],['Rolled thatch eaves/ridges approximated straight gable', 'Render iteration in REVIEW'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form + Overture height check; see evidence')
