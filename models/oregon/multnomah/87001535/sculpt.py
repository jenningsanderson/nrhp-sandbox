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
 {'gersId':'637d8d5d-64b5-415c-90a6-4bbcd902dd70','version':1,
  'outline':[[-122.6748475,45.5535643],[-122.6749008,45.5535644],[-122.6749013,45.5534829],[-122.6746845,45.5534823],[-122.674684,45.5535848],[-122.6748474,45.5535853],[-122.6748475,45.5535643]]},
]
footprints.use(FOOTPRINTS, name='Jeppesen, Peter, House')
from _oregon_tranche1_helpers import *
from _t10_helpers import openings,porch_front,columns_front,pediment_front,tower_corner,chimneys,dormers_front,crests,crenellate,balconies_front,awning_front,bay_front,flat_roof2
from _oregon_finish import finish
REF='87001535'; AZ=145
# Jeppesen, Peter, House, Portland — bespoke manual sculpt, tranche20
# Evidence read/viewed: Nomination: 1.5st Arts&Crafts bungalow double-wall load-bearing brick ~33x43ft, steeply pitched hipped roof wide eaves, four hipped dormers (one each side), symmetrical east front, small porch two massive brick piers flat exposed-beam roof, south dining bay; photos east front + south/east, brick, dormer, piers
b=B(REF,wall=(0.5, 0.27, 0.2),roof=(0.3, 0.28, 0.27),trim=(0.9, 0.87, 0.8),accent=(0.36, 0.3, 0.26))
EAVE=4.4; TOTAL=8.4; FRONT=3  # front edge outward azimuth ~90deg per nomination/photo
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)  # foundation/basement plinth
b.gable_roof(EAVE,TOTAL,hip=True,axis=[0.003,1.000])  # footprint-following hip (render1 bbox slab overhung irregular plan; fixed)
openings(b,FRONT,1,EAVE,spacing=3.2,w=0.95,arch=False,storefront=False,win_h=1.55)
porch_front(b,FRONT,width_frac=0.34,depth=1.9,h=3.0,cols=2)
dormers_front(b,FRONT,1,EAVE,TOTAL)
chimneys(b,1,TOTAL+0.55)
bay_front(b,FRONT,1,EAVE,side=0.74,size=2.7)
# Independent review fix (separate reviewer, did not sculpt): four hipped dormers, one on each side (Sec7/photo), only front was modelled; added dormers on north/south/west slopes and massive brick porch piers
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
for _az in (0,180,270):
 dormers_front(b,_edge_az(_az),1,EAVE,TOTAL)
for _t in (0.38,0.62):
 _x,_y=_front_pt(_t,1.75); b.box('brick',_x,_y,0,3.0,0.85,0.85,yaw=_yaw)
AZ=55  # render3 azimuth: principal front elevation (render2 azimuth showed rear/side)

finish(b,EAVE,TOTAL,['Nomination: 1.5st Arts&Crafts bungalow double-wall load-bearing brick ~33x43ft, steeply pitched hipped roof wide eaves, four hipped dormers (one each side), symmetrical east front, small porch two massive brick piers flat exposed-beam roof, south dining bay; photos east front + south/east, brick, dormer, piers', 'Queue footprint 183m2 height 8.4 score 72.9 front edge 3 (az 90)'],['Only front dormer modelled of four', 'Render iteration in REVIEW'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form + Overture height check; see evidence')
