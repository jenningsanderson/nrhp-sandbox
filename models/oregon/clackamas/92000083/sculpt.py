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
 {'gersId':'241a1bcc-cf5d-4242-bdba-431b73620bc6','version':2,
  'outline':[[-122.6495313,45.4091074],[-122.6493918,45.4091259],[-122.6493983,45.4091498],[-122.6493781,45.4091526],[-122.6493941,45.4092124],[-122.6494997,45.4091985],[-122.6494977,45.4091916],[-122.649623,45.4091749],[-122.6496069,45.4091142],[-122.6495698,45.4091192],[-122.6495729,45.4091313],[-122.6495388,45.4091359],[-122.6495313,45.4091074]]},
]
footprints.use(FOOTPRINTS, name='Dana, Marshall, House')
from _oregon_tranche1_helpers import *
from _t10_helpers import openings,porch_front,columns_front,pediment_front,tower_corner,chimneys,dormers_front,crests,crenellate,balconies_front,awning_front,bay_front,flat_roof2,front_edge,barrel
from _oregon_review_helpers import gablet,arch_front
from _oregon_finish import finish
REF='92000083'
# Dana, Marshall, House, Milwaukee — bespoke manual sculpt, tranche22
# Evidence read/viewed: Sec7: 2.5st English Cottage Arts&Crafts wood shingles, bellcast gable+hip deep eaves, bays, formal entry porch south + north porch, stone/brick; photo obscured by trees, form from text
b=B(REF,wall=(0.68, 0.6, 0.5),roof=(0.36, 0.32, 0.28),trim=(0.92, 0.9, 0.84),accent=(0.62, 0.58, 0.52))
EAVE=5.6; TOTAL=8.8; FLOORS=3
FRONT=front_edge(b,169)  # principal facade azimuth ~169deg per nomination/photo
_a,_c=b.edges()[FRONT]; _d=[_c[0]-_a[0],_c[1]-_a[1]]; _l=math.hypot(*_d) or 1; _d=[_d[0]/_l,_d[1]/_l]
AXIS=_d if 'par'=='par' else [-_d[1],_d[0]]
b.colors['brick']=(0.55,0.32,0.24)
b.walls(EAVE,mat='wall')
b.gable_roof(EAVE,TOTAL,hip=True,axis=AXIS)
openings(b,FRONT,FLOORS,EAVE,spacing=3.2,w=1.0,arch=False,storefront=False,win_h=min(1.55,EAVE/FLOORS*0.55))
porch_front(b,FRONT,0.72,2.0,min(3.0,EAVE*0.62),4)
bay_front(b,FRONT,FLOORS,EAVE,side=0.72,size=2.8)
chimneys(b,1,TOTAL+0.55)
# Independent review fix (separate reviewer, did not sculpt): formal entry porch and bellcast eaves were generic; stone entry porch with posts, deep eave band and bay mullions added per Sec7 (photo obscured, form from text)
_a,_c=b.edges()[FRONT]; _n,_L=b.outward(_a,_c); _yaw=math.atan2(_c[1]-_a[1],_c[0]-_a[0])
def _fp(_t,_off=0): return (_a[0]+(_c[0]-_a[0])*_t+_n[0]*_off,_a[1]+(_c[1]-_a[1])*_t+_n[1]*_off)
porch_front(b,FRONT,0.3,2.1,3.1,2)
band(b,EAVE-0.4,EAVE,'accent',0.24)
_x,_y=_fp(0.72,1.25); b.box('trim',_x,_y,0.8,4.6,0.16,0.14,yaw=_yaw)
AZ=(180-169-35)%360  # oblique principal-front render azimuth
finish(b,EAVE,TOTAL,['Sec7: 2.5st English Cottage Arts&Crafts wood shingles, bellcast gable+hip deep eaves, bays, formal entry porch south + north porch, stone/brick; photo obscured by trees, form from text','Queue footprint 148m2 height 7.01173210144043 score 64.2 front azimuth ~169'],['Unseen elevations use documented bay rhythm, undocumented inference; fine ornament represented by bands/blocks; palette from nomination material/photo tone where B/W'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form + Overture height check; see evidence')
