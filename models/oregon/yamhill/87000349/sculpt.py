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
 {'gersId':'47bf519a-f211-47bd-a856-e1b3635a7f08','version':1,
  'outline':[[-123.079493,45.222396],[-123.079437,45.222434],[-123.079528,45.2225],[-123.079583,45.222462],[-123.079493,45.222396]]},
]
footprints.use(FOOTPRINTS, name='Fletcher--Stretch House')
from _oregon_tranche1_helpers import *
from _t10_helpers import openings,porch_front,columns_front,pediment_front,tower_corner,chimneys,dormers_front,crests,crenellate,balconies_front,awning_front,bay_front,flat_roof2,front_edge,barrel
from _oregon_review_helpers import gablet,arch_front
from _oregon_finish import finish
REF='87000349'
# Fletcher--Stretch House, Dayton — bespoke manual sculpt, tranche22
# Evidence read/viewed: Sec7: 1.5st Classic Revival vernacular clapboard 19x43ft, gable boxed eaves, centered door 2 windows, small flat porch chamfered posts, rear addition; photo white gable house
b=B(REF,wall=(0.92, 0.9, 0.84),roof=(0.45, 0.42, 0.4),trim=(0.92, 0.9, 0.84),accent=(0.3, 0.26, 0.22))
EAVE=3.8; TOTAL=6.0; FLOORS=2
FRONT=front_edge(b,46)  # principal facade azimuth ~46deg per nomination/photo
_a,_c=b.edges()[FRONT]; _d=[_c[0]-_a[0],_c[1]-_a[1]]; _l=math.hypot(*_d) or 1; _d=[_d[0]/_l,_d[1]/_l]
AXIS=_d if 'perp'=='par' else [-_d[1],_d[0]]
b.colors['brick']=(0.55,0.32,0.24)
b.walls(EAVE,mat='wall')
b.gable_roof(EAVE,TOTAL,hip=False,axis=AXIS)
openings(b,FRONT,FLOORS,EAVE,spacing=3.0,w=1.0,arch=False,storefront=False,win_h=min(1.55,EAVE/FLOORS*0.55))
porch_front(b,FRONT,0.34,1.5,min(2.7,EAVE*0.75),2)
chimneys(b,1,TOTAL+0.55)
# Independent review fix (separate reviewer, did not sculpt): 1.5-story house read as two full floors with blank gable; centered door with cap moldings, small flat porch posts and gable window emphasized per Sec7/photo
_a,_c=b.edges()[FRONT]; _n,_L=b.outward(_a,_c); _yaw=math.atan2(_c[1]-_a[1],_c[0]-_a[0])
def _fp(_t,_off=0): return (_a[0]+(_c[0]-_a[0])*_t+_n[0]*_off,_a[1]+(_c[1]-_a[1])*_t+_n[1]*_off)
_x,_y=_fp(0.5,0.3); b.box('door',_x,_y,0.1,2.5,1.1,0.16,yaw=_yaw); b.box('trim',_x,_y,2.55,2.85,1.7,0.2,yaw=_yaw)
band(b,EAVE-0.28,EAVE,'trim',0.16)
AZ=(180-46-35)%360  # oblique principal-front render azimuth
finish(b,EAVE,TOTAL,['Sec7: 1.5st Classic Revival vernacular clapboard 19x43ft, gable boxed eaves, centered door 2 windows, small flat porch chamfered posts, rear addition; photo white gable house','Queue footprint 62m2 height None score 63.7 front azimuth ~46'],['Unseen elevations use documented bay rhythm, undocumented inference; fine ornament represented by bands/blocks; palette from nomination material/photo tone where B/W'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form + Overture height check; see evidence')
