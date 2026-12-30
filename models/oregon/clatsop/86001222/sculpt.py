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
 {'gersId':'ee5e33e8-65b7-46d4-a510-6c025559b732','version':2,
  'outline':[[-123.8273432,46.1868536],[-123.8274533,46.1868506],[-123.8274489,46.1867742],[-123.8274929,46.186773],[-123.8274884,46.1866937],[-123.8274367,46.1866951],[-123.8274376,46.1867107],[-123.8273087,46.1867142],[-123.8273146,46.1868169],[-123.8273411,46.1868162],[-123.8273432,46.1868536]]},
]
footprints.use(FOOTPRINTS, name='Flavel, Captain George Conrad, House')
from _oregon_tranche1_helpers import *
from _t10_helpers import openings,porch_front,columns_front,pediment_front,tower_corner,chimneys,dormers_front,crests,crenellate,balconies_front,awning_front,bay_front,flat_roof2,front_edge,barrel
from _oregon_review_helpers import gablet,arch_front
from _oregon_finish import finish
REF='86001222'
# Flavel, Captain George Conrad, House, Astoria — bespoke manual sculpt, tranche22
# Evidence read/viewed: Sec7: 2.5st Colonial Revival lap siding, intersecting flared hip, pedimented/hipped dormers, east front, stone foundation, 2 massive chimneys; photo hip house dormers porch
b=B(REF,wall=(0.84, 0.8, 0.7),roof=(0.38, 0.35, 0.32),trim=(0.92, 0.9, 0.84),accent=(0.55, 0.32, 0.24))
EAVE=7.6; TOTAL=10.6; FLOORS=3
FRONT=front_edge(b,88)  # principal facade azimuth ~88deg per nomination/photo
_a,_c=b.edges()[FRONT]; _d=[_c[0]-_a[0],_c[1]-_a[1]]; _l=math.hypot(*_d) or 1; _d=[_d[0]/_l,_d[1]/_l]
AXIS=_d if 'par'=='par' else [-_d[1],_d[0]]
b.colors['brick']=(0.55,0.32,0.24)
b.walls(EAVE,mat='wall')
b.gable_roof(EAVE,TOTAL,hip=True,axis=AXIS)
openings(b,FRONT,FLOORS,EAVE,spacing=3.4,w=1.0,arch=False,storefront=False,win_h=min(1.55,EAVE/FLOORS*0.55))
dormers_front(b,FRONT,2,EAVE,TOTAL)
porch_front(b,FRONT,0.72,2.0,min(3.0,EAVE*0.62),4)
band(b,0,0.72,'stone',0.12)
chimneys(b,2,TOTAL+0.55)
# Independent review fix (separate reviewer, did not sculpt): pedimented/hipped dormers were tiny and wrap porch/massive chimneys weak; larger hipped dormers, porch posts and massive chimney caps added per Sec7/photo
_a,_c=b.edges()[FRONT]; _n,_L=b.outward(_a,_c); _yaw=math.atan2(_c[1]-_a[1],_c[0]-_a[0])
def _fp(_t,_off=0): return (_a[0]+(_c[0]-_a[0])*_t+_n[0]*_off,_a[1]+(_c[1]-_a[1])*_t+_n[1]*_off)
for _t in (0.3,0.7):
 _x,_y=_fp(_t,-1.35); dormer(b,_x,_y,EAVE+0.1,w=2.2,d=1.8,h=1.8,yaw=math.atan2(-_n[0],-_n[1]))
for _t in (0.18,0.38,0.62,0.82):
 _x,_y=_fp(_t,1.9); b.box('trim',_x,_y,0,3.05,0.26,0.26)
chimneys(b,2,TOTAL+0.95)
AZ=(180-88-35)%360  # oblique principal-front render azimuth
finish(b,EAVE,TOTAL,['Sec7: 2.5st Colonial Revival lap siding, intersecting flared hip, pedimented/hipped dormers, east front, stone foundation, 2 massive chimneys; photo hip house dormers porch','Queue footprint 187m2 height 7.1592020988464355 score 55.4 front azimuth ~88'],['Unseen elevations use documented bay rhythm, undocumented inference; fine ornament represented by bands/blocks; palette from nomination material/photo tone where B/W'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form + Overture height check; see evidence')
