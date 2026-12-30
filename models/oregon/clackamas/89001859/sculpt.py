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
 {'gersId':'0f43c60e-9045-4fc8-9f7b-8792cc3345b0','version':1,
  'outline':[[-122.6764279,45.420996],[-122.6764487,45.4210352],[-122.6765247,45.4210153],[-122.6764711,45.4209141],[-122.6763526,45.4209453],[-122.6763853,45.4210072],[-122.6764279,45.420996]]},
]
footprints.use(FOOTPRINTS, name='Ladd Estate Company Model House')
from _oregon_tranche1_helpers import *
from _t10_helpers import openings,porch_front,columns_front,pediment_front,tower_corner,chimneys,dormers_front,crests,crenellate,balconies_front,awning_front,bay_front,flat_roof2,front_edge,barrel
from _oregon_review_helpers import gablet,arch_front
from _oregon_finish import finish
REF='89001859'
# Ladd Estate Company Model House, Lake Oswego — bespoke manual sculpt, tranche22
# Evidence read/viewed: Sec7: 1.5st English Cottage stucco, half-timber gable ends/dormers, steep gable ridge parallel street, north front, 11ft leaded diaper window stairhall wing, loggia SW; photo white cottage steep roof tall window
b=B(REF,wall=(0.9, 0.87, 0.8),roof=(0.28, 0.25, 0.23),trim=(0.92, 0.9, 0.84),accent=(0.35, 0.25, 0.18))
EAVE=4.6; TOTAL=7.8; FLOORS=2
FRONT=front_edge(b,70)  # principal facade azimuth ~70deg per nomination/photo
_a,_c=b.edges()[FRONT]; _d=[_c[0]-_a[0],_c[1]-_a[1]]; _l=math.hypot(*_d) or 1; _d=[_d[0]/_l,_d[1]/_l]
AXIS=_d if 'par'=='par' else [-_d[1],_d[0]]
b.colors['brick']=(0.55,0.32,0.24)
b.walls(EAVE,mat='wall')
b.gable_roof(EAVE,TOTAL,hip=False,axis=AXIS)
openings(b,FRONT,FLOORS,EAVE,spacing=3.0,w=1.0,arch=False,storefront=False,win_h=min(1.55,EAVE/FLOORS*0.55))
gablet(b,FRONT,0.28,2.4,EAVE*0.55,TOTAL)
gablet(b,FRONT,0.72,2.4,EAVE*0.55,TOTAL)
band(b,EAVE*0.58,EAVE*0.58+0.28,'accent',0.14); _a,_c=b.edges()[FRONT]; _n,_L=b.outward(_a,_c); _yaw=math.atan2(_c[1]-_a[1],_c[0]-_a[0]); [b.box('accent',_a[0]+(_c[0]-_a[0])*_t+_n[0]*0.13,_a[1]+(_c[1]-_a[1])*_t+_n[1]*0.13,EAVE*0.58,EAVE,0.22,0.13,yaw=_yaw) for _t in [i/8 for i in range(1,8)]]
chimneys(b,1,TOTAL+0.55)
# Independent review fix (separate reviewer, did not sculpt): 11ft leaded diaper stairhall window and half-timber gable ends were missing; tall leaded window with diaper mullions and half-timber studs added per Sec7/photo
_a,_c=b.edges()[FRONT]; _n,_L=b.outward(_a,_c); _yaw=math.atan2(_c[1]-_a[1],_c[0]-_a[0])
def _fp(_t,_off=0): return (_a[0]+(_c[0]-_a[0])*_t+_n[0]*_off,_a[1]+(_c[1]-_a[1])*_t+_n[1]*_off)
_x,_y=_fp(0.82,0.28); b.box('glass',_x,_y,0.7,4.05,1.15,0.14,yaw=_yaw)
for _h in (1.5,2.3,3.1): b.box('accent',_x+_n[0]*0.09,_y+_n[1]*0.09,_h,_h+0.09,1.15,0.08,yaw=_yaw)
for _t in (0.14,0.3,0.62,0.78):
 _x,_y=_fp(_t,0.16); b.box('accent',_x,_y,EAVE*0.58,EAVE,0.2,0.12,yaw=_yaw)
AZ=(180-70-35)%360  # oblique principal-front render azimuth
finish(b,EAVE,TOTAL,['Sec7: 1.5st English Cottage stucco, half-timber gable ends/dormers, steep gable ridge parallel street, north front, 11ft leaded diaper window stairhall wing, loggia SW; photo white cottage steep roof tall window','Queue footprint 102m2 height None score 65.2 front azimuth ~70'],['Unseen elevations use documented bay rhythm, undocumented inference; fine ornament represented by bands/blocks; palette from nomination material/photo tone where B/W'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form + Overture height check; see evidence')
