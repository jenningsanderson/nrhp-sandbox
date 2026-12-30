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
 {'gersId':'6e625bf1-e917-4f3d-a263-506353b334ce','version':1,
  'outline':[[-122.6794501,45.5193763],[-122.6790857,45.5192822],[-122.6787013,45.519183],[-122.6785983,45.5193788],[-122.6788751,45.5194502],[-122.6791276,45.5195154],[-122.6793472,45.5195721],[-122.6794501,45.5193763]]},
]
footprints.use(FOOTPRINTS, name='Northwestern National Bank Building')
from _oregon_tranche1_helpers import *
from _t10_helpers import openings,porch_front,columns_front,pediment_front,tower_corner,chimneys,dormers_front,crests,crenellate,balconies_front,awning_front,bay_front,flat_roof2,front_edge,barrel
from _oregon_review_helpers import gablet,arch_front
from _oregon_finish import finish
REF='96001001'
# Northwestern National Bank Building, Portland — bespoke manual sculpt, tranche22
# Evidence read/viewed: Sec7: 15st Classical bank tower 216ft, 200x60ft Morrison front, base/shaft/capital, giant pilasters Corinthian, stone; photo tall stone tower colonnade base
b=B(REF,wall=(0.78, 0.74, 0.66),roof=(0.45, 0.43, 0.4),trim=(0.92, 0.9, 0.84),accent=(0.3, 0.26, 0.22))
EAVE=62.0; TOTAL=65.8; FLOORS=15
FRONT=front_edge(b,20)  # principal facade azimuth ~20deg per nomination/photo
_a,_c=b.edges()[FRONT]; _d=[_c[0]-_a[0],_c[1]-_a[1]]; _l=math.hypot(*_d) or 1; _d=[_d[0]/_l,_d[1]/_l]
AXIS=_d if 'par'=='par' else [-_d[1],_d[0]]
b.colors['brick']=(0.55,0.32,0.24)
b.walls(EAVE,mat='wall')
flat_roof2(b,EAVE)
openings(b,FRONT,FLOORS,EAVE,spacing=3.6,w=1.0,arch=False,storefront=True,win_h=min(1.55,EAVE/FLOORS*0.55))
columns_front(b,FRONT,8,min(EAVE*0.72,7.5),depth=1.7,width_frac=0.66)
band(b,EAVE-0.38,EAVE,'trim',0.16)
[band(b,EAVE*i/FLOORS-0.14,EAVE*i/FLOORS+0.14,'trim',0.10) for i in range(1,FLOORS)]
# Independent review fix (separate reviewer, did not sculpt): DEMOTED publishable->held: footprint 1445m2 bbox 66x43m vs Sec7 60x200ft=1115m2 (18.3m deep); depth more than double documented, merges rear block buildings, needs rematch/splitting. Giant Corinthian pilaster base, entablature and capital bands added per Sec7/photo; held flag set
_a,_c=b.edges()[FRONT]; _n,_L=b.outward(_a,_c); _yaw=math.atan2(_c[1]-_a[1],_c[0]-_a[0])
def _fp(_t,_off=0): return (_a[0]+(_c[0]-_a[0])*_t+_n[0]*_off,_a[1]+(_c[1]-_a[1])*_t+_n[1]*_off)
for _t in (0.06,0.15,0.24,0.33,0.42,0.51,0.6,0.69,0.78,0.87,0.96):
 _x,_y=_fp(_t,0.35); b.box('trim',_x,_y,0.4,13.5,1.0,0.5,yaw=_yaw); b.box('trim',_x,_y,13.5,14.6,1.5,0.65,yaw=_yaw)
band(b,14.6,15.7,'trim',0.22); band(b,EAVE-4.2,EAVE-0.6,'trim',0.18)
AZ=(180-20-35)%360  # oblique principal-front render azimuth
finish(b,EAVE,TOTAL,['Sec7: 15st Classical bank tower 216ft, 200x60ft Morrison front, base/shaft/capital, giant pilasters Corinthian, stone; photo tall stone tower colonnade base','Queue footprint 1445m2 height 62.0 score 60.0 front azimuth ~20'],['Unseen elevations use documented bay rhythm, undocumented inference; fine ornament represented by bands/blocks; palette from nomination material/photo tone where B/W'],materials=None,held=True,held_reason='Footprint 1445m2 bbox 66.4x43m vs nomination 60x200ft=1115m2 and 60ft (18.3m) deep; footprint depth >2x documented, merges rear block buildings, needs rematch/splitting (independent review demotion)',mismatch='footprint-oversize',az=AZ,height_note='Eave/total from nomination stories/form + Overture height check; see evidence')
