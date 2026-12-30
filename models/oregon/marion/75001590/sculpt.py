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
 {'gersId':'04734890-d700-4c2e-945a-d58aceb849ea','version':2,
  'outline':[[-123.0334593,44.9482351],[-123.0332635,44.9480679],[-123.0331861,44.9481133],[-123.033382,44.9482805],[-123.0334593,44.9482351]]},
]
footprints.use(FOOTPRINTS, name='Boon Brick Store')
from _oregon_tranche1_helpers import *
from _t10_helpers import openings,porch_front,columns_front,pediment_front,tower_corner,chimneys,dormers_front,crests,crenellate,balconies_front,awning_front,bay_front,flat_roof2
from _oregon_finish import finish
REF='75001590'; AZ=16
# Boon Brick Store, Salem — bespoke manual sculpt, tranche20
# Evidence read/viewed: Nomination: 2st brick store 25x80ft, long blank tapered side walls, squat west storefront vernacular Italianate plastered delicate moldings/brackets, upper double 3-light casements heavy cast iron shutters, east back 3 casements, north wall mostly blind; photos west Italianate front storefront + historic side
b=B(REF,wall=(0.55, 0.34, 0.27),roof=(0.36, 0.34, 0.33),trim=(0.88, 0.84, 0.76),accent=(0.3, 0.28, 0.27))
EAVE=7.0; TOTAL=7.6; FRONT=3  # front edge outward azimuth ~321deg per nomination/photo
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)  # foundation/basement plinth
flat_roof2(b,EAVE)
band(b,EAVE-0.45,EAVE,'trim',0.16)  # cornice/parapet cap
openings(b,FRONT,2,EAVE,spacing=2.6,w=0.95,arch=False,storefront=True,win_h=1.55)
band(b,3.64,3.96,'trim',0.13)  # belt course between stories
# Independent review fix (separate reviewer, did not sculpt): plastered Italianate front with delicate moldings/brackets and parapet to total height (Sec7/photo) added; long blank side walls retained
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
band(b,EAVE+0.3,TOTAL,'wall',0.22)
for _t in (0.1,0.5,0.9):
 _x,_y=_front_pt(_t,0.16); b.box('trim',_x,_y,0,EAVE,0.55,0.2,yaw=_yaw)
AZ=184  # render3 azimuth: principal front elevation (render2 azimuth showed rear/side)

finish(b,EAVE,TOTAL,['Nomination: 2st brick store 25x80ft, long blank tapered side walls, squat west storefront vernacular Italianate plastered delicate moldings/brackets, upper double 3-light casements heavy cast iron shutters, east back 3 casements, north wall mostly blind; photos west Italianate front storefront + historic side', 'Queue footprint 191m2 height 6.736268520355225 score 72.0 front edge 3 (az 321)'],['Iron shutters/plaster ornament schematic; side walls get inferred windows contrary to blank - noted', 'Render iteration in REVIEW'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form + Overture height check; see evidence')
