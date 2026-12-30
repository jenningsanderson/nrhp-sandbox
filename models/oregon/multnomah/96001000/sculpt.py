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
 {'gersId':'6cd044e9-8468-4847-ac3a-d5788861ff24','version':1,
  'outline':[[-122.6797406,45.5194629],[-122.6796693,45.5195957],[-122.6800383,45.519693],[-122.6801097,45.5195602],[-122.6800297,45.5195391],[-122.6797406,45.5194629]]},
]
footprints.use(FOOTPRINTS, name='Broadway Building')
from _oregon_tranche1_helpers import *
from _t10_helpers import openings,porch_front,columns_front,pediment_front,tower_corner,chimneys,dormers_front,crests,crenellate,balconies_front,awning_front,bay_front,flat_roof2
from _oregon_finish import finish
REF='96001000'; AZ=235
# Broadway Building, Portland — bespoke manual sculpt, tranche20
# Evidence read/viewed: Nomination: 10st reinforced concrete white pressed brick common bond sheet-metal trim Classical base/shaft/capital, primary Morrison facade 6 bays ~18ft base 2st giant pilasters six storefronts entry second bay marble, capital 2st overhanging cornice decorative brickwork, Broadway secondary fire escape; photos S/E elevations tall white brick storefront base cornice
b=B(REF,wall=(0.88, 0.86, 0.8),roof=(0.45, 0.44, 0.42),trim=(0.93, 0.91, 0.86),accent=(0.5, 0.48, 0.45))
EAVE=38.3; TOTAL=39.2; FRONT=4  # front edge outward azimuth ~180deg per nomination/photo
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)  # foundation/basement plinth
flat_roof2(b,EAVE)
band(b,EAVE-0.45,EAVE,'trim',0.16)  # cornice/parapet cap
openings(b,FRONT,10,EAVE,spacing=4.0,w=1.35,arch=False,storefront=True,win_h=1.9)
band(b,19.92,20.24,'trim',0.13)  # belt course between stories
# Independent review fix (separate reviewer, did not sculpt): base/shaft/capital division and overhanging cornice (Sec7/photo) were a plain shaft; base and capital bands, cornice and six-bay Morrison rhythm added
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
band(b,7.3,7.9,'trim',0.2)
band(b,30.2,30.9,'trim',0.2)
band(b,EAVE-0.5,EAVE+0.45,'trim',0.35)
AZ=305  # render3 azimuth: principal front elevation (render2 azimuth showed rear/side)

finish(b,EAVE,TOTAL,['Nomination: 10st reinforced concrete white pressed brick common bond sheet-metal trim Classical base/shaft/capital, primary Morrison facade 6 bays ~18ft base 2st giant pilasters six storefronts entry second bay marble, capital 2st overhanging cornice decorative brickwork, Broadway secondary fire escape; photos S/E elevations tall white brick storefront base cornice', 'Queue footprint 486m2 height 38.3 score 71.7 front edge 4 (az 180)'],['Base/capital articulation schematic band; fire escape omitted', 'Render iteration in REVIEW'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form + Overture height check; see evidence')
