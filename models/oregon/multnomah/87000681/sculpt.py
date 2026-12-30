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
 {'gersId':'2bf3b348-ec0c-4490-9730-3a97ad98c3e5','version':1,
  'outline':[[-122.732591,45.5018527],[-122.7325589,45.5019209],[-122.7326446,45.5019407],[-122.7327051,45.5018162],[-122.7327923,45.501837],[-122.7327808,45.5018627],[-122.7328328,45.5018754],[-122.7328457,45.5018487],[-122.7328989,45.5018584],[-122.7329668,45.5019198],[-122.7330105,45.5018993],[-122.73298,45.5018667],[-122.7330469,45.501834],[-122.7329962,45.5017821],[-122.7329839,45.5017883],[-122.7327787,45.5017394],[-122.7327656,45.5017249],[-122.7326801,45.5017452],[-122.7326847,45.5017559],[-122.7325867,45.5017784],[-122.7326126,45.5018346],[-122.7326037,45.5018554],[-122.732591,45.5018527]]},
]
footprints.use(FOOTPRINTS, name='Kistner, Dr. Frank B., House')
from _oregon_tranche1_helpers import *
from _t10_helpers import openings,porch_front,columns_front,pediment_front,tower_corner,chimneys,dormers_front,crests,crenellate,balconies_front,awning_front,bay_front,flat_roof2,front_edge,barrel
from _oregon_review_helpers import gablet,arch_front
from _oregon_finish import finish
REF='87000681'
# Kistner, Dr. Frank B., House, Portland — bespoke manual sculpt, tranche22
# Evidence read/viewed: Sec7: 2st English Cottage whitewashed brick, steep gable/hip/dormer roof, north facade 2 gabled wings cedar siding upper, 2 chimneys, 10800sqft; photo brick cottage steep roofs
b=B(REF,wall=(0.84, 0.8, 0.72),roof=(0.34, 0.3, 0.27),trim=(0.92, 0.9, 0.84),accent=(0.3, 0.26, 0.22))
EAVE=6.2; TOTAL=9.8; FLOORS=2
FRONT=front_edge(b,18)  # principal facade azimuth ~18deg per nomination/photo
_a,_c=b.edges()[FRONT]; _d=[_c[0]-_a[0],_c[1]-_a[1]]; _l=math.hypot(*_d) or 1; _d=[_d[0]/_l,_d[1]/_l]
AXIS=_d if 'par'=='par' else [-_d[1],_d[0]]
b.colors['brick']=(0.55,0.32,0.24)
b.walls(EAVE,mat='wall')
b.gable_roof(EAVE,TOTAL,hip=False,axis=AXIS)
openings(b,FRONT,FLOORS,EAVE,spacing=3.8,w=1.0,arch=False,storefront=False,win_h=min(1.55,EAVE/FLOORS*0.55))
gablet(b,FRONT,0.28,2.4,EAVE*0.55,TOTAL)
gablet(b,FRONT,0.72,2.4,EAVE*0.55,TOTAL)
dormers_front(b,FRONT,2,EAVE,TOTAL)
chimneys(b,2,TOTAL+0.55)
# Independent review fix (separate reviewer, did not sculpt): two gabled north wings read as narrow dormer panels and arched entry missing; enlarged wing gablets, cedar upper band and arched entry added per Sec7/photo
_a,_c=b.edges()[FRONT]; _n,_L=b.outward(_a,_c); _yaw=math.atan2(_c[1]-_a[1],_c[0]-_a[0])
def _fp(_t,_off=0): return (_a[0]+(_c[0]-_a[0])*_t+_n[0]*_off,_a[1]+(_c[1]-_a[1])*_t+_n[1]*_off)
gablet(b,FRONT,0.28,3.6,EAVE*0.38,TOTAL+0.25); gablet(b,FRONT,0.72,3.6,EAVE*0.38,TOTAL+0.25)
band(b,EAVE*0.55,EAVE*0.55+0.3,'accent',0.15)
arch_front(b,FRONT,0.5,2.0,0.1,3.2,'trim')
AZ=(180-18-35)%360  # oblique principal-front render azimuth
finish(b,EAVE,TOTAL,['Sec7: 2st English Cottage whitewashed brick, steep gable/hip/dormer roof, north facade 2 gabled wings cedar siding upper, 2 chimneys, 10800sqft; photo brick cottage steep roofs','Queue footprint 430m2 height 7.5 score 64.2 front azimuth ~18'],['Unseen elevations use documented bay rhythm, undocumented inference; fine ornament represented by bands/blocks; palette from nomination material/photo tone where B/W'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form + Overture height check; see evidence')
