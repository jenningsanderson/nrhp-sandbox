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
 {'gersId':'365d3fd2-6753-4192-82cd-a865123ce190','version':2,
  'outline':[[-118.0956151,45.3291861],[-118.0957302,45.3292584],[-118.096023,45.3290349],[-118.0959038,45.3289578],[-118.095889,45.3289686],[-118.0956151,45.3291861]]},
]
footprints.use(FOOTPRINTS, name='U.S. Post Office and Federal Building')
from _oregon_tranche1_helpers import *
from _t10_helpers import openings,porch_front,columns_front,pediment_front,tower_corner,chimneys,dormers_front,crests,crenellate,balconies_front,awning_front,bay_front,flat_roof2
from _oregon_finish import finish
REF='79002149'; AZ=55
# U.S. Post Office and Federal Building, La Grande — bespoke manual sculpt, tranche20
# Evidence read/viewed: Nomination: 2st+basement rectangular dark-red Flemish-bond brick, stone string course/sills/lintels/keystones, quoins, low hipped metal roof small rounded dormers hidden by parapet/balustrade over wood cornice, entrances Adams Ave (north)+4th St, 5-bay main facade recessed centre; photos Adams facade
b=B(REF,wall=(0.48, 0.24, 0.19),roof=(0.35, 0.36, 0.38),trim=(0.8, 0.76, 0.68),accent=(0.3, 0.28, 0.26))
EAVE=8.6; TOTAL=10.2; FRONT=1  # front edge outward azimuth ~0deg per nomination/photo
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)  # foundation/basement plinth
b.gable_roof(EAVE,TOTAL,hip=True,axis=[-0.680,-0.733])  # footprint-following hip (render1 bbox slab overhung irregular plan; fixed)
openings(b,FRONT,2,EAVE,spacing=3.6,w=1.15,arch=False,storefront=False,win_h=2.0)
band(b,4.47,4.79,'trim',0.13)  # belt course between stories
chimneys(b,1,TOTAL+0.55)
# dormers hidden by parapet per Sec7
# Independent review fix (separate reviewer, did not sculpt): DEMOTED publishable->held: footprint 422m2 rectangle ~33.7x12.3m (110x40ft) contradicts Sec7 80x47ft building; parapet/balustrade hiding low hip added, dormers (hidden by parapet) removed, single east chimney retained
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
band(b,EAVE-0.15,EAVE+0.55,'trim',0.20)
AZ=192  # render3 azimuth: principal front elevation (render2 azimuth showed rear/side)

finish(b,EAVE,TOTAL,['Nomination: 2st+basement rectangular dark-red Flemish-bond brick, stone string course/sills/lintels/keystones, quoins, low hipped metal roof small rounded dormers hidden by parapet/balustrade over wood cornice, entrances Adams Ave (north)+4th St, 5-bay main facade recessed centre; photos Adams facade', 'Queue footprint 422m2 height None score 73.2 front edge 1 (az 0)'],['Balustrade/quoin detail schematic band', 'Render iteration in REVIEW'],materials=None,held=True,held_reason='Footprint 422m2 rectangle ~33.7x12.3m (110x40ft) contradicts nomination 80x47ft (350m2) Federal Building; length merges adjoining mass, needs rematch',mismatch='footprint-oversize-merged',az=AZ,height_note='Eave/total from nomination stories/form + Overture height check; see evidence')
