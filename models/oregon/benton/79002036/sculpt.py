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
 {'gersId':'fe86e118-d706-43c6-8988-f8d72b409c57','version':2,
  'outline':[[-123.2645389,44.5672038],[-123.2645038,44.5672715],[-123.264589,44.567294],[-123.2645842,44.5673032],[-123.2646444,44.5673191],[-123.2646509,44.5673066],[-123.2647139,44.5673232],[-123.2647225,44.5673067],[-123.2647385,44.567311],[-123.2647796,44.5672319],[-123.2646989,44.5672106],[-123.2647064,44.5671962],[-123.2646278,44.5671755],[-123.2646222,44.5671864],[-123.2645602,44.5671701],[-123.2645423,44.5672047],[-123.2645389,44.5672038]]},
]
footprints.use(FOOTPRINTS, name='Bryson, J. R., House')
from _oregon_tranche1_helpers import *
from _t10_helpers import openings,porch_front,columns_front,pediment_front,tower_corner,chimneys,dormers_front,crests,crenellate,balconies_front,awning_front,bay_front,flat_roof2
from _oregon_finish import finish
REF='79002036'; AZ=145
# Bryson, J. R., House, Corvallis — bespoke manual sculpt, tranche20
# Evidence read/viewed: Nomination: Italianate 2st wood frame shiplap c1882, hipped roof boxed eaves console brackets, 2 brick chimneys, 1-over-1 sash hooded lintels, 1st polygonal bays east+south, east porch coupled square columns, double-leaf entry segmental transom; photos east/south/north elevations, later additions
b=B(REF,wall=(0.85, 0.82, 0.74),roof=(0.34, 0.32, 0.3),trim=(0.94, 0.92, 0.86),accent=(0.45, 0.38, 0.3))
EAVE=6.8; TOTAL=8.7; FRONT=0  # front edge outward azimuth ~90deg per nomination/photo
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)  # foundation/basement plinth
b.gable_roof(EAVE,TOTAL,hip=True,axis=[0.349,0.937])  # footprint-following hip (render1 bbox slab overhung irregular plan; fixed)
openings(b,FRONT,2,EAVE,spacing=3.2,w=0.95,arch=False,storefront=False,win_h=1.55)
porch_front(b,FRONT,width_frac=0.6,depth=1.9,h=2.75,cols=4)
bay_front(b,FRONT,2,EAVE,side=0.74,size=2.7)
chimneys(b,2,TOTAL+0.55)
band(b,3.54,3.86,'trim',0.13)  # belt course between stories
# Independent review fix (separate reviewer, did not sculpt): second one-story polygonal bay is on south elevation (Sec7), only east bay was modelled; added south bay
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
_bay2(b,_edge_az(200),t=0.5,w=2.7,depth=0.9,h0=0.3,h1=3.4)
AZ=35  # render3 azimuth: principal front elevation (render2 azimuth showed rear/side)

finish(b,EAVE,TOTAL,['Nomination: Italianate 2st wood frame shiplap c1882, hipped roof boxed eaves console brackets, 2 brick chimneys, 1-over-1 sash hooded lintels, 1st polygonal bays east+south, east porch coupled square columns, double-leaf entry segmental transom; photos east/south/north elevations, later additions', 'Queue footprint 235m2 height 6.826035022735596 score 73.0 front edge 0 (az 90)'],['1912 additions over porches not separately massed', 'Render iteration in REVIEW'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form + Overture height check; see evidence')
