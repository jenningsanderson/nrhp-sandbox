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
 {'gersId':'64f693ca-b899-437e-b395-ec5c381a1a71','version':1,
  'outline':[[-122.7246133,45.5718294],[-122.7247622,45.5717265],[-122.7246783,45.5716715],[-122.7245817,45.5716081],[-122.7245254,45.571644],[-122.7245102,45.5716398],[-122.7244967,45.5716403],[-122.72448,45.5716431],[-122.7244646,45.571649],[-122.7244528,45.5716615],[-122.7244501,45.5716719],[-122.7244521,45.5716847],[-122.7244579,45.5716927],[-122.7243941,45.5717382],[-122.7243063,45.5718009],[-122.7242955,45.5717988],[-122.7242766,45.5717981],[-122.724256,45.5718026],[-122.7242413,45.5718117],[-122.7242348,45.5718189],[-122.7242304,45.5718304],[-122.7242334,45.5718434],[-122.7242405,45.5718519],[-122.7242307,45.5718604],[-122.7243344,45.571929],[-122.7244081,45.5719777],[-122.7245484,45.5718788],[-122.7245653,45.571884],[-122.7245816,45.5718849],[-122.7245954,45.5718832],[-122.7246087,45.5718771],[-122.7246174,45.5718688],[-122.7246237,45.5718584],[-122.7246238,45.5718478],[-122.7246217,45.5718389],[-122.7246133,45.5718294]]},
]
footprints.use(FOOTPRINTS, name='West Hall')
from _oregon_tranche1_helpers import *
from _t10_helpers import openings,porch_front,columns_front,pediment_front,tower_corner,chimneys,dormers_front,crests,crenellate,balconies_front,awning_front,bay_front,flat_roof2,front_edge,barrel
from _oregon_review_helpers import gablet,arch_front
from _oregon_finish import finish
REF='77001114'
# West Hall, Portland — bespoke manual sculpt, tranche22
# Evidence read/viewed: Sec7: 4.5st Richardsonian Romanesque brick, stone ground floor, truncated hip, hipped dormers, pedimented entrance recessed arch, cylindrical towers conical caps flanking front + rear; first photo aerial, form from text
b=B(REF,wall=(0.55, 0.32, 0.24),roof=(0.34, 0.32, 0.3),trim=(0.62, 0.58, 0.52),accent=(0.62, 0.58, 0.52))
EAVE=15.0; TOTAL=19.5; FLOORS=5
FRONT=front_edge(b,316)  # principal facade azimuth ~316deg per nomination/photo
_a,_c=b.edges()[FRONT]; _d=[_c[0]-_a[0],_c[1]-_a[1]]; _l=math.hypot(*_d) or 1; _d=[_d[0]/_l,_d[1]/_l]
AXIS=_d if 'par'=='par' else [-_d[1],_d[0]]
b.colors['brick']=(0.55,0.32,0.24)
b.walls(EAVE,mat='wall')
b.gable_roof(EAVE,TOTAL,hip=True,axis=AXIS)
openings(b,FRONT,FLOORS,EAVE,spacing=3.8,w=1.0,arch=True,storefront=False,win_h=min(1.55,EAVE/FLOORS*0.55))
tower_corner(b,FRONT,side=-1,size=3.6,h=EAVE+1.2,roof_h=3.6,octagon=True); tower_corner(b,FRONT,side=1,size=3.6,h=EAVE+1.2,roof_h=3.6,octagon=True)
pediment_front(b,FRONT,EAVE,TOTAL,0.42,0.7)
arch_front(b,FRONT,0.5,3.2,0.2,min(EAVE-0.4,6.5),'trim')
dormers_front(b,FRONT,3,EAVE,TOTAL)
band(b,0,0.72,'stone',0.12)
# Independent review fix (separate reviewer, did not sculpt): cylindrical front towers with conical caps and pedimented recessed-arch entrance were barely visible; larger round towers, stone ground floor and entrance arch/pediment added per Sec7
_a,_c=b.edges()[FRONT]; _n,_L=b.outward(_a,_c); _yaw=math.atan2(_c[1]-_a[1],_c[0]-_a[0])
def _fp(_t,_off=0): return (_a[0]+(_c[0]-_a[0])*_t+_n[0]*_off,_a[1]+(_c[1]-_a[1])*_t+_n[1]*_off)
tower_corner(b,FRONT,side=-1,size=4.6,h=EAVE+1.6,roof_h=4.2,octagon=True); tower_corner(b,FRONT,side=1,size=4.6,h=EAVE+1.6,roof_h=4.2,octagon=True)
band(b,0,3.4,'stone',0.18)
arch_front(b,FRONT,0.5,3.8,0.2,7.2,'stone'); pediment_front(b,FRONT,EAVE,TOTAL+0.6,0.34,0.8)
AZ=(180-316-35)%360  # oblique principal-front render azimuth
finish(b,EAVE,TOTAL,['Sec7: 4.5st Richardsonian Romanesque brick, stone ground floor, truncated hip, hipped dormers, pedimented entrance recessed arch, cylindrical towers conical caps flanking front + rear; first photo aerial, form from text','Queue footprint 812m2 height 18.9 score 61.7 front azimuth ~316'],['Unseen elevations use documented bay rhythm, undocumented inference; fine ornament represented by bands/blocks; palette from nomination material/photo tone where B/W'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form + Overture height check; see evidence')
