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
 {'gersId':'019e886a-d431-4741-a1d8-63ea7007529f','version':3,
  'outline':[[-118.0901894,45.3215978],[-118.0904902,45.3215981],[-118.0904902,45.3215663],[-118.0908205,45.3215666],[-118.0908208,45.3213988],[-118.0904999,45.3213985],[-118.0905,45.3213619],[-118.0901766,45.3213616],[-118.0901765,45.3213947],[-118.0898747,45.3213943],[-118.0898742,45.3215604],[-118.0901895,45.3215608],[-118.0901894,45.3215978]]},
]
footprints.use(FOOTPRINTS, name='Administration Building')
from _oregon_tranche1_helpers import *
from _t10_helpers import openings,porch_front,columns_front,pediment_front,tower_corner,chimneys,dormers_front,crests,crenellate,balconies_front,awning_front,bay_front,flat_roof2,front_edge,barrel
from _oregon_review_helpers import gablet,arch_front
from _oregon_finish import finish
REF='80003384'
# Administration Building, La Grande — bespoke manual sculpt, tranche22
# Evidence read/viewed: Sec7: Italian Renaissance palatial stucco concrete, central pavilion flanking wings 85x242ft, basement+2 floors, hip red terra cotta tile, cast stone, south entrance; photo stucco palace hip tile terrace
b=B(REF,wall=(0.82, 0.76, 0.64),roof=(0.55, 0.32, 0.24),trim=(0.92, 0.9, 0.84),accent=(0.62, 0.58, 0.52))
EAVE=10.5; TOTAL=13.8; FLOORS=3
FRONT=front_edge(b,180)  # principal facade azimuth ~180deg per nomination/photo
_a,_c=b.edges()[FRONT]; _d=[_c[0]-_a[0],_c[1]-_a[1]]; _l=math.hypot(*_d) or 1; _d=[_d[0]/_l,_d[1]/_l]
AXIS=_d if 'par'=='par' else [-_d[1],_d[0]]
b.colors['brick']=(0.55,0.32,0.24)
b.walls(EAVE,mat='wall')
b.gable_roof(EAVE,TOTAL,hip=True,axis=AXIS)
openings(b,FRONT,FLOORS,EAVE,spacing=3.8,w=1.0,arch=True,storefront=False,win_h=min(1.55,EAVE/FLOORS*0.55))
pediment_front(b,FRONT,EAVE,TOTAL,0.42,0.7)
columns_front(b,FRONT,6,min(EAVE*0.72,7.5),depth=1.7,width_frac=0.66)
balconies_front(b,FRONT,max(2,FLOORS),EAVE,3)
[band(b,EAVE*i/FLOORS-0.14,EAVE*i/FLOORS+0.14,'trim',0.10) for i in range(1,FLOORS)]
arch_front(b,FRONT,0.5,3.2,0.2,min(EAVE-0.4,6.5),'trim')
# Independent review fix (separate reviewer, did not sculpt): central pavilion/grand stair terrace were weak on the long hip block; central pavilion pediment, arched south entrance and terrace stair blocks added per Sec7/photo
_a,_c=b.edges()[FRONT]; _n,_L=b.outward(_a,_c); _yaw=math.atan2(_c[1]-_a[1],_c[0]-_a[0])
def _fp(_t,_off=0): return (_a[0]+(_c[0]-_a[0])*_t+_n[0]*_off,_a[1]+(_c[1]-_a[1])*_t+_n[1]*_off)
pediment_front(b,FRONT,EAVE,TOTAL+0.9,0.2,0.9)
arch_front(b,FRONT,0.5,3.6,0.2,6.8,'trim')
for _k in range(4):
 _x,_y=_fp(0.5,2.2+_k*0.55); b.box('stone',_x,_y,0,1.05-_k*0.24,7.5-_k*0.8,0.55,yaw=_yaw)
AZ=(180-180-35)%360  # oblique principal-front render azimuth
finish(b,EAVE,TOTAL,['Sec7: Italian Renaissance palatial stucco concrete, central pavilion flanking wings 85x242ft, basement+2 floors, hip red terra cotta tile, cast stone, south entrance; photo stucco palace hip tile terrace','Queue footprint 1569m2 height 9.500327110290527 score 55.0 front azimuth ~180'],['Unseen elevations use documented bay rhythm, undocumented inference; fine ornament represented by bands/blocks; palette from nomination material/photo tone where B/W'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form + Overture height check; see evidence')
