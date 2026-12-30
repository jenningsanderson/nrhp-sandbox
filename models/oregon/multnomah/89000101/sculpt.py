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
 {'gersId':'35cd5ed8-0234-4210-a683-92334d6a5117','version':1,
  'outline':[[-122.6260939,45.5159486],[-122.6261912,45.5159489],[-122.626192,45.5158196],[-122.6259667,45.5158188],[-122.6259659,45.515942],[-122.6260616,45.5159423],[-122.6260618,45.515913],[-122.6260942,45.5159131],[-122.6260939,45.5159486]]},
]
footprints.use(FOOTPRINTS, name='Wallace, John M., Fourplex')
from _oregon_tranche1_helpers import *
from _t10_helpers import openings,porch_front,columns_front,pediment_front,tower_corner,chimneys,dormers_front,crests,crenellate,balconies_front,awning_front,bay_front,flat_roof2
from _oregon_finish import finish
REF='89000101'; AZ=235
# Wallace, John M., Fourplex, Portland — bespoke manual sculpt, tranche20
# Evidence read/viewed: Nomination: Craftsman fourplex 2.5st U-plan two parallel gable roofs N-S axis stepped gable parapet ends, variegated shingle cladding, overhanging eaves dentilated cornice mock rafter ends, miniature gable dormers over 2st polygonal bays east/west, south main elevation pair doors centred recess corner porches criss-cross balustrades square columns, 2 red brick chimneys; photos south stepped gables porches bays
b=B(REF,wall=(0.42, 0.36, 0.3),roof=(0.32, 0.3, 0.29),trim=(0.88, 0.84, 0.76),accent=(0.5, 0.3, 0.24))
EAVE=7.0; TOTAL=10.4; FRONT=2  # front edge outward azimuth ~180deg per nomination/photo
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)  # foundation/basement plinth
b.gable_roof(EAVE,TOTAL,hip=False,axis=[-0.005,-1.000])  # footprint-following gable, ridge perpendicular front (front gable)
openings(b,FRONT,2,EAVE,spacing=3.2,w=0.95,arch=False,storefront=False,win_h=1.55)
porch_front(b,FRONT,width_frac=0.7,depth=1.9,h=2.8,cols=4)
porch_front(b,FRONT,width_frac=0.7,depth=1.9,h=5.9,cols=4)  # upper veranda tier
bay_front(b,FRONT,2,EAVE,side=0.74,size=2.7)
chimneys(b,2,TOTAL+0.55)
# stepped gable parapets, no iron cresting (Sec7)
# Independent review fix (separate reviewer, did not sculpt): floating iron cresting is not evidenced; stepped gable parapet ends and miniature dormers over east/west bays (Sec7/photo) added, cresting removed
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
for _t in (0.06,0.94):
 _x,_y=_front_pt(_t,0.25); b.box('wall',_x,_y,EAVE,TOTAL-0.6,2.6,0.5,yaw=_yaw); b.box('wall',_x,_y,TOTAL-0.6,TOTAL+0.15,1.5,0.5,yaw=_yaw)
for _az in (90,270):
 dormers_front(b,_edge_az(_az),1,EAVE,TOTAL)
AZ=325  # render3 azimuth: principal front elevation (render2 azimuth showed rear/side)

finish(b,EAVE,TOTAL,['Nomination: Craftsman fourplex 2.5st U-plan two parallel gable roofs N-S axis stepped gable parapet ends, variegated shingle cladding, overhanging eaves dentilated cornice mock rafter ends, miniature gable dormers over 2st polygonal bays east/west, south main elevation pair doors centred recess corner porches criss-cross balustrades square columns, 2 red brick chimneys; photos south stepped gables porches bays', 'Queue footprint 238m2 height 10.4 score 72.1 front edge 2 (az 180)'],['Twin parallel gables simplified single ridge; stepped parapet as crest blocks', 'Render iteration in REVIEW'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form + Overture height check; see evidence')
