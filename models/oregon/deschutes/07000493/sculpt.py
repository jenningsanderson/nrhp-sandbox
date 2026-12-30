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
 {'gersId':'5b06d261-b94f-47e4-be25-a915f7bb4d97','version':1,
  'outline':[[-121.315122,44.0594063],[-121.3149237,44.0592923],[-121.3148842,44.0593278],[-121.3149143,44.0593451],[-121.3148797,44.0593762],[-121.3150438,44.0594706],[-121.3150586,44.0594573],[-121.315093,44.0594771],[-121.3151319,44.0594422],[-121.3151016,44.0594247],[-121.315122,44.0594063]]},
]
footprints.use(FOOTPRINTS, name='Goodwillie--Allen House')
from _oregon_tranche1_helpers import *
from _t10_helpers import openings,porch_front,columns_front,pediment_front,tower_corner,chimneys,dormers_front,crests,crenellate,balconies_front,awning_front,bay_front,flat_roof2
from _oregon_finish import finish
REF='07000493'; AZ=325
# Goodwillie--Allen House, Bend — bespoke manual sculpt, tranche20
# Evidence read/viewed: Nomination: early Craftsman Bungalow 1904 rectangular 1.5st low horizontal, cruciform large hipped dormers west(front)/north/south + shed dormer east, full-length west porch lava-rock piers/columns, south pergola tapered lava pillars, three stone chimneys, narrow eaves; photos west porch stone piers hip dormer
b=B(REF,wall=(0.62, 0.54, 0.44),roof=(0.36, 0.32, 0.28),trim=(0.9, 0.86, 0.76),accent=(0.4, 0.34, 0.3))
EAVE=3.8; TOTAL=6.3; FRONT=0  # front edge outward azimuth ~270deg per nomination/photo
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)  # foundation/basement plinth
b.gable_roof(EAVE,TOTAL,hip=True,axis=[-0.628,-0.778])  # footprint-following hip (render1 bbox slab overhung irregular plan; fixed)
openings(b,FRONT,1,EAVE,spacing=3.2,w=0.95,arch=False,storefront=False,win_h=1.55)
porch_front(b,FRONT,width_frac=0.92,depth=1.9,h=2.75,cols=5)
dormers_front(b,FRONT,1,EAVE,TOTAL)
chimneys(b,3,TOTAL+0.55)
# Independent review fix (separate reviewer, did not sculpt): front edge was a 5m NW end segment; full-length porch and large hipped dormer are on west (SW long) elevation (Sec7/photo) - front edge corrected to long SW edge, south pergola piers and third stone chimney added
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
for _k in range(4):
 _e=_edge_az(129); _a,_c=b.edges()[_e]; _nn,_L=b.outward(_a,_c); _t=0.15+_k*0.22; b.box('stone',_a[0]+(_c[0]-_a[0])*_t+_nn[0]*1.6,_a[1]+(_c[1]-_a[1])*_t+_nn[1]*1.6,0,2.7,0.7,0.7)
AZ=287  # render3 azimuth: principal front elevation (render2 azimuth showed rear/side)

finish(b,EAVE,TOTAL,['Nomination: early Craftsman Bungalow 1904 rectangular 1.5st low horizontal, cruciform large hipped dormers west(front)/north/south + shed dormer east, full-length west porch lava-rock piers/columns, south pergola tapered lava pillars, three stone chimneys, narrow eaves; photos west porch stone piers hip dormer', 'Queue footprint 194m2 height None score 72.2 front edge 7 (az 270)'],['Pergola not modelled; stone piers schematic porch posts', 'Render iteration in REVIEW'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form + Overture height check; see evidence')
