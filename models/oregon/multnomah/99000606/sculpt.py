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
 {'gersId':'add8486b-166d-4530-9584-954b0af73bdc','version':1,
  'outline':[[-122.5288137,45.4750618],[-122.5288149,45.4749199],[-122.528689,45.4749194],[-122.5286881,45.475026],[-122.5286285,45.4750258],[-122.5286279,45.4751007],[-122.5287218,45.4751011],[-122.5287221,45.4750614],[-122.5288137,45.4750618]]},
]
footprints.use(FOOTPRINTS, name='Miller, Claude Hayes, House')
from _oregon_tranche1_helpers import *
from _t10_helpers import openings,porch_front,columns_front,pediment_front,tower_corner,chimneys,dormers_front,crests,crenellate,balconies_front,awning_front,bay_front,flat_roof2,front_edge,barrel
from _oregon_review_helpers import gablet,arch_front
from _oregon_finish import finish
REF='99000606'
# Miller, Claude Hayes, House, Portland — bespoke manual sculpt, tranche22
# Evidence read/viewed: Sec7: 1.5st Craftsman bungalow shiplap/weatherboard, gable parallel street, large shed dormer front, full-width front porch boxed/battered supports, trellises; photo bungalow porch dormer
b=B(REF,wall=(0.78, 0.72, 0.6),roof=(0.38, 0.34, 0.3),trim=(0.92, 0.9, 0.84),accent=(0.3, 0.26, 0.22))
EAVE=3.9; TOTAL=6.6; FLOORS=2
FRONT=front_edge(b,270)  # principal facade azimuth ~270deg per nomination/photo
_a,_c=b.edges()[FRONT]; _d=[_c[0]-_a[0],_c[1]-_a[1]]; _l=math.hypot(*_d) or 1; _d=[_d[0]/_l,_d[1]/_l]
AXIS=_d if 'par'=='par' else [-_d[1],_d[0]]
b.colors['brick']=(0.55,0.32,0.24)
b.walls(EAVE,mat='wall')
b.gable_roof(EAVE,TOTAL,hip=False,axis=AXIS)
openings(b,FRONT,FLOORS,EAVE,spacing=3.2,w=1.0,arch=False,storefront=False,win_h=min(1.55,EAVE/FLOORS*0.55))
porch_front(b,FRONT,0.94,2.2,min(3.1,EAVE*0.7),5)
dormers_front(b,FRONT,1,EAVE,TOTAL)
chimneys(b,1,TOTAL+0.55)
# Independent review fix (separate reviewer, did not sculpt): large shed dormer was a tiny gabled dormer; wide shed dormer with ribbon windows and battered porch supports added per Sec7/photo
_a,_c=b.edges()[FRONT]; _n,_L=b.outward(_a,_c); _yaw=math.atan2(_c[1]-_a[1],_c[0]-_a[0])
def _fp(_t,_off=0): return (_a[0]+(_c[0]-_a[0])*_t+_n[0]*_off,_a[1]+(_c[1]-_a[1])*_t+_n[1]*_off)
_x,_y=_fp(0.5,-1.5); b.box('wall',_x,_y,EAVE+0.05,EAVE+1.55,5.2,1.9,yaw=_yaw); b.box('glass',_x+_n[0]*1.0,_y+_n[1]*1.0,EAVE+0.35,EAVE+1.3,4.5,0.12,yaw=_yaw); b.box('roof',_x,_y,EAVE+1.55,EAVE+1.85,5.6,2.3,yaw=_yaw)
for _t in (0.14,0.86):
 _x,_y=_fp(_t,2.05); b.box('stone',_x,_y,0,1.1,0.8,0.8,yaw=_yaw); b.box('trim',_x,_y,1.1,2.65,0.42,0.42,yaw=_yaw)
AZ=(180-270-35)%360  # oblique principal-front render azimuth
finish(b,EAVE,TOTAL,['Sec7: 1.5st Craftsman bungalow shiplap/weatherboard, gable parallel street, large shed dormer front, full-width front porch boxed/battered supports, trellises; photo bungalow porch dormer','Queue footprint 206m2 height 8.3 score 65.1 front azimuth ~270'],['Unseen elevations use documented bay rhythm, undocumented inference; fine ornament represented by bands/blocks; palette from nomination material/photo tone where B/W'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form + Overture height check; see evidence')
