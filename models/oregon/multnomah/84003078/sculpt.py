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
 {'gersId':'10e27fc6-36bd-405c-b115-6a06f2fc94fd','version':4,
  'outline':[[-122.382586,45.5380863],[-122.3824311,45.5381254],[-122.3824873,45.5382353],[-122.3826423,45.5381961],[-122.382586,45.5380863]]},
]
footprints.use(FOOTPRINTS, name='Harlow, Fred, House')
from _oregon_tranche1_helpers import *
from _t10_helpers import openings,porch_front,columns_front,pediment_front,tower_corner,chimneys,dormers_front,crests,crenellate,balconies_front,awning_front,bay_front,flat_roof2,front_edge,barrel
from _oregon_review_helpers import gablet,arch_front
from _oregon_finish import finish
REF='84003078'
# Harlow, Fred, House, Troutdale — bespoke manual sculpt, tranche22
# Evidence read/viewed: Sec7: 2st white clapboard square plan, hip roof gradual all sides, north full covered porch, attic/basement; first photo page is historic engraving, form from text
b=B(REF,wall=(0.92, 0.9, 0.84),roof=(0.45, 0.48, 0.5),trim=(0.92, 0.9, 0.84),accent=(0.3, 0.42, 0.32))
EAVE=6.6; TOTAL=8.8; FLOORS=2
FRONT=front_edge(b,340)  # principal facade azimuth ~340deg per nomination/photo
_a,_c=b.edges()[FRONT]; _d=[_c[0]-_a[0],_c[1]-_a[1]]; _l=math.hypot(*_d) or 1; _d=[_d[0]/_l,_d[1]/_l]
AXIS=_d if 'par'=='par' else [-_d[1],_d[0]]
b.colors['brick']=(0.55,0.32,0.24)
b.walls(EAVE,mat='wall')
b.gable_roof(EAVE,TOTAL,hip=True,axis=AXIS)
openings(b,FRONT,FLOORS,EAVE,spacing=3.2,w=1.0,arch=False,storefront=False,win_h=min(1.55,EAVE/FLOORS*0.55))
porch_front(b,FRONT,0.94,2.2,min(3.1,EAVE*0.7),5)
chimneys(b,1,TOTAL+0.55)
# Independent review fix (separate reviewer, did not sculpt): north full covered porch was a floating slab; porch posts/rail, attic dormer and basement band added per Sec7 (first photo is historic engraving, form from text)
_a,_c=b.edges()[FRONT]; _n,_L=b.outward(_a,_c); _yaw=math.atan2(_c[1]-_a[1],_c[0]-_a[0])
def _fp(_t,_off=0): return (_a[0]+(_c[0]-_a[0])*_t+_n[0]*_off,_a[1]+(_c[1]-_a[1])*_t+_n[1]*_off)
for _t in (0.1,0.28,0.46,0.64,0.82,0.94):
 _x,_y=_fp(_t,2.05); b.box('trim',_x,_y,0,3.15,0.24,0.24)
_x,_y=_fp(0.5,-1.25); dormer(b,_x,_y,EAVE+0.1,w=1.8,d=1.5,h=1.4,yaw=math.atan2(-_n[0],-_n[1]))
band(b,0,0.8,'stone',0.14)
AZ=(180-340-35)%360  # oblique principal-front render azimuth
finish(b,EAVE,TOTAL,['Sec7: 2st white clapboard square plan, hip roof gradual all sides, north full covered porch, attic/basement; first photo page is historic engraving, form from text','Queue footprint 167m2 height 8.6 score 61.7 front azimuth ~340'],['Unseen elevations use documented bay rhythm, undocumented inference; fine ornament represented by bands/blocks; palette from nomination material/photo tone where B/W'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form + Overture height check; see evidence')
