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
 {'gersId':'423faf1a-97d4-4c75-9342-53f0f76a84e0','version':2,
  'outline':[[-123.8230295,46.1886906],[-123.8232324,46.1886814],[-123.8232006,46.1883463],[-123.8229977,46.1883555],[-123.8230295,46.1886906]]},
]
footprints.use(FOOTPRINTS, name='Svenson Blacksmith Shop')
from _oregon_tranche1_helpers import *
from _t10_helpers import openings,porch_front,columns_front,pediment_front,tower_corner,chimneys,dormers_front,crests,crenellate,balconies_front,awning_front,bay_front,flat_roof2,front_edge,barrel
from _oregon_review_helpers import gablet,arch_front
from _oregon_finish import finish
REF='86003015'
# Svenson Blacksmith Shop, Astoria — bespoke manual sculpt, tranche22
# Evidence read/viewed: Sec7: 2st wood blacksmith shop, green fishscale asphalt shingles, tar roof, upper south/lower north levels; photo stepped false-front, full storefront glazing, side open shed
b=B(REF,wall=(0.35, 0.45, 0.38),roof=(0.3, 0.3, 0.28),trim=(0.92, 0.9, 0.84),accent=(0.3, 0.26, 0.22))
EAVE=6.4; TOTAL=7.4; FLOORS=2
FRONT=front_edge(b,176)  # principal facade azimuth ~176deg per nomination/photo
_a,_c=b.edges()[FRONT]; _d=[_c[0]-_a[0],_c[1]-_a[1]]; _l=math.hypot(*_d) or 1; _d=[_d[0]/_l,_d[1]/_l]
AXIS=_d if 'par'=='par' else [-_d[1],_d[0]]
b.colors['brick']=(0.55,0.32,0.24)
b.walls(EAVE,mat='wall')
flat_roof2(b,EAVE)
openings(b,FRONT,FLOORS,EAVE,spacing=3.0,w=1.0,arch=False,storefront=True,win_h=min(1.55,EAVE/FLOORS*0.55))
_a,_c=b.edges()[FRONT]; _n,_L=b.outward(_a,_c); _yaw=math.atan2(_c[1]-_a[1],_c[0]-_a[0]); _mx=(_a[0]+_c[0])/2+_n[0]*0.15; _my=(_a[1]+_c[1])/2+_n[1]*0.15; b.box('trim',_mx,_my,EAVE,TOTAL+0.85,_L*0.62,0.35,yaw=_yaw); b.box('trim',_mx,_my,EAVE,TOTAL+0.35,_L*0.92,0.35,yaw=_yaw)
# Independent review fix (separate reviewer, did not sculpt): stepped false-front parapet (both ends, Sec7/photo) was missing and storefront read as side windows; wide stepped false front, full plate-glass storefront and east brick chimney added
_a,_c=b.edges()[FRONT]; _n,_L=b.outward(_a,_c); _yaw=math.atan2(_c[1]-_a[1],_c[0]-_a[0])
def _fp(_t,_off=0): return (_a[0]+(_c[0]-_a[0])*_t+_n[0]*_off,_a[1]+(_c[1]-_a[1])*_t+_n[1]*_off)
_x,_y=_fp(0.5,0.25); b.box('wall',_x,_y,EAVE-0.2,EAVE+1.15,_L*0.52,0.35,yaw=_yaw); b.box('wall',_x,_y,EAVE+1.15,EAVE+1.75,_L*0.3,0.35,yaw=_yaw)
_x,_y=_fp(0.5,0.32); b.box('glass',_x,_y,0.45,3.1,_L*0.78,0.12,yaw=_yaw)
for _t in (0.2,0.35,0.65,0.8):
 _x,_y=_fp(_t,0.42); b.box('trim',_x,_y,0.45,3.1,0.16,0.1,yaw=_yaw)
chimneys(b,1,TOTAL+0.9)
AZ=(180-176-35)%360  # oblique principal-front render azimuth
finish(b,EAVE,TOTAL,['Sec7: 2st wood blacksmith shop, green fishscale asphalt shingles, tar roof, upper south/lower north levels; photo stepped false-front, full storefront glazing, side open shed','Queue footprint 586m2 height 6.740294456481934 score 64.9 front azimuth ~176'],['Unseen elevations use documented bay rhythm, undocumented inference; fine ornament represented by bands/blocks; palette from nomination material/photo tone where B/W'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form + Overture height check; see evidence')
