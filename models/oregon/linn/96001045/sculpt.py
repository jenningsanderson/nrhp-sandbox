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
 {'gersId':'44e03f76-5826-460c-a4ef-eaf52b62a037','version':4,
  'outline':[[-122.9243607,44.6039125],[-122.924359,44.6038564],[-122.9243039,44.6038573],[-122.9243016,44.6037828],[-122.9242104,44.6037843],[-122.9242145,44.6039148],[-122.9243607,44.6039125]]},
]
footprints.use(FOOTPRINTS, name='Maurer, Joseph and Barbara, House')
from _oregon_tranche1_helpers import *
from _t10_helpers import openings,porch_front,columns_front,pediment_front,tower_corner,chimneys,dormers_front,crests,crenellate,balconies_front,awning_front,bay_front,flat_roof2,front_edge,barrel
from _oregon_review_helpers import gablet,arch_front
from _oregon_finish import finish
REF='96001045'
# Maurer, Joseph and Barbara, House, Lebanon — bespoke manual sculpt, tranche22
# Evidence read/viewed: Sec7: 1.5st rural Gothic Revival, side-gable main + kitchen ell T-plan, north 3-bay facade, center wall dormer pointed-arch lancet, single-bay hip porch, shiplap, scissor gable trusses; photo distant white farmhouse
b=B(REF,wall=(0.92, 0.9, 0.84),roof=(0.45, 0.42, 0.4),trim=(0.92, 0.9, 0.84),accent=(0.3, 0.26, 0.22))
EAVE=4.2; TOTAL=6.8; FLOORS=2
FRONT=front_edge(b,359)  # principal facade azimuth ~359deg per nomination/photo
_a,_c=b.edges()[FRONT]; _d=[_c[0]-_a[0],_c[1]-_a[1]]; _l=math.hypot(*_d) or 1; _d=[_d[0]/_l,_d[1]/_l]
AXIS=_d if 'par'=='par' else [-_d[1],_d[0]]
b.colors['brick']=(0.55,0.32,0.24)
b.walls(EAVE,mat='wall')
b.gable_roof(EAVE,TOTAL,hip=False,axis=AXIS)
openings(b,FRONT,FLOORS,EAVE,spacing=3.2,w=1.0,arch=True,storefront=False,win_h=min(1.55,EAVE/FLOORS*0.55))
porch_front(b,FRONT,0.34,1.5,min(2.7,EAVE*0.75),2)
gablet(b,FRONT,0.50,2.4,EAVE*0.55,TOTAL)
chimneys(b,1,TOTAL+0.55)
# Independent review fix (separate reviewer, did not sculpt): center Gothic wall dormer read as a tall blank tower; scissor-truss bargeboard and label headmoldings added and brick foundation band shown per Sec7
_a,_c=b.edges()[FRONT]; _n,_L=b.outward(_a,_c); _yaw=math.atan2(_c[1]-_a[1],_c[0]-_a[0])
def _fp(_t,_off=0): return (_a[0]+(_c[0]-_a[0])*_t+_n[0]*_off,_a[1]+(_c[1]-_a[1])*_t+_n[1]*_off)
band(b,0,0.55,'brick',0.12)
_x,_y=_fp(0.5,0.85); b.box('accent',_x,_y,EAVE+0.4,TOTAL-0.3,0.16,0.14,yaw=_yaw+0.6); b.box('accent',_x,_y,EAVE+0.4,TOTAL-0.3,0.16,0.14,yaw=_yaw-0.6)
band(b,EAVE-0.22,EAVE,'trim',0.13)
AZ=(180-359-35)%360  # oblique principal-front render azimuth
finish(b,EAVE,TOTAL,['Sec7: 1.5st rural Gothic Revival, side-gable main + kitchen ell T-plan, north 3-bay facade, center wall dormer pointed-arch lancet, single-bay hip porch, shiplap, scissor gable trusses; photo distant white farmhouse','Queue footprint 132m2 height 5.271210193634033 score 65.9 front azimuth ~359'],['Unseen elevations use documented bay rhythm, undocumented inference; fine ornament represented by bands/blocks; palette from nomination material/photo tone where B/W'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form + Overture height check; see evidence')
