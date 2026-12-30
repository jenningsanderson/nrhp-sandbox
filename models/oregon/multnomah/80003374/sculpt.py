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
 {'gersId':'04d3e1fa-f601-4234-8faf-03ea37960281','version':2,
  'outline':[[-122.6952763,45.5245005],[-122.6955581,45.5244976],[-122.6955562,45.5243998],[-122.6955559,45.524393],[-122.6954469,45.5243941],[-122.6954254,45.5243772],[-122.6954244,45.5243283],[-122.6954921,45.5243276],[-122.6954901,45.5242296],[-122.6952729,45.5242318],[-122.6952733,45.5242523],[-122.6952752,45.5243404],[-122.6952967,45.5243402],[-122.6952978,45.5243902],[-122.6952739,45.5243904],[-122.6952758,45.5244797],[-122.6952763,45.5245005]]},
]
footprints.use(FOOTPRINTS, name='Seven Hundred Five Davis Street Apartments')
from _oregon_tranche1_helpers import *
from _t10_helpers import openings,porch_front,columns_front,pediment_front,tower_corner,chimneys,dormers_front,crests,crenellate,balconies_front,awning_front,bay_front,flat_roof2,front_edge,barrel
from _oregon_review_helpers import gablet,arch_front
from _oregon_finish import finish
REF='80003374'
# Seven Hundred Five Davis Street Apartments, Portland — bespoke manual sculpt, tranche22
# Evidence read/viewed: Sec7: 7st apartments U-plan, red brick upper, off-white terra cotta base/cornice/frieze, balconies inner bays, flat parapet; photo brick tower terra cotta base balconies
b=B(REF,wall=(0.55, 0.32, 0.24),roof=(0.4, 0.38, 0.36),trim=(0.92, 0.9, 0.84),accent=(0.92, 0.9, 0.84))
EAVE=21.0; TOTAL=22.2; FLOORS=7
FRONT=front_edge(b,180)  # principal facade azimuth ~180deg per nomination/photo
_a,_c=b.edges()[FRONT]; _d=[_c[0]-_a[0],_c[1]-_a[1]]; _l=math.hypot(*_d) or 1; _d=[_d[0]/_l,_d[1]/_l]
AXIS=_d if 'par'=='par' else [-_d[1],_d[0]]
b.colors['brick']=(0.55,0.32,0.24)
b.walls(EAVE,mat='wall')
flat_roof2(b,EAVE)
openings(b,FRONT,FLOORS,EAVE,spacing=3.6,w=1.0,arch=True,storefront=False,win_h=min(1.55,EAVE/FLOORS*0.55))
balconies_front(b,FRONT,max(2,FLOORS),EAVE,3)
band(b,EAVE-0.38,EAVE,'trim',0.16)
[band(b,EAVE*i/FLOORS-0.14,EAVE*i/FLOORS+0.14,'trim',0.10) for i in range(1,FLOORS)]
# Independent review fix (separate reviewer, did not sculpt): off-white terra cotta base/cornice/frieze and inner-bay balconies were missing; terra cotta base and crown bands with balcony rails added per Sec7/photo
_a,_c=b.edges()[FRONT]; _n,_L=b.outward(_a,_c); _yaw=math.atan2(_c[1]-_a[1],_c[0]-_a[0])
def _fp(_t,_off=0): return (_a[0]+(_c[0]-_a[0])*_t+_n[0]*_off,_a[1]+(_c[1]-_a[1])*_t+_n[1]*_off)
band(b,0,6.2,'trim',0.18); band(b,EAVE-2.6,EAVE-0.5,'trim',0.2); band(b,6.2,6.75,'accent',0.16)
balconies_front(b,FRONT,7,EAVE,2)
AZ=(180-180-35)%360  # oblique principal-front render azimuth
finish(b,EAVE,TOTAL,['Sec7: 7st apartments U-plan, red brick upper, off-white terra cotta base/cornice/frieze, balconies inner bays, flat parapet; photo brick tower terra cotta base balconies','Queue footprint 519m2 height 13.403059959411621 score 57.1 front azimuth ~180'],['Unseen elevations use documented bay rhythm, undocumented inference; fine ornament represented by bands/blocks; palette from nomination material/photo tone where B/W'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form + Overture height check; see evidence')
