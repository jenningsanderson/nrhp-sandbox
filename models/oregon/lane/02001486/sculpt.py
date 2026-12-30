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
 {'gersId':'39b75427-6b7f-4717-856c-6d4a12389578','version':2,
  'outline':[[-122.1603687,44.1744738],[-122.160346,44.174449],[-122.1603985,44.1744243],[-122.1603474,44.1743685],[-122.1602361,44.1744209],[-122.16031,44.1745015],[-122.1603687,44.1744738]]},
]
footprints.use(FOOTPRINTS, name='Log Cabin Inn Ensemble')
from _oregon_tranche1_helpers import *
from _t10_helpers import openings,porch_front,columns_front,pediment_front,tower_corner,chimneys,dormers_front,crests,crenellate,balconies_front,awning_front,bay_front,flat_roof2,front_edge,barrel
from _oregon_review_helpers import gablet,arch_front
from _oregon_finish import finish
REF='02001486'
# Log Cabin Inn Ensemble, McKenzie Bridge — bespoke manual sculpt, tranche22
# Evidence read/viewed: Sec7: Log Cabin Inn 2st gable dormers, log walls, 5-bay front, 1st ell, Rustic ensemble 9 resources; photo distant inn sign/buildings
b=B(REF,wall=(0.48, 0.38, 0.28),roof=(0.4, 0.36, 0.32),trim=(0.92, 0.9, 0.84),accent=(0.3, 0.26, 0.22))
EAVE=6.0; TOTAL=8.6; FLOORS=2
FRONT=front_edge(b,147)  # principal facade azimuth ~147deg per nomination/photo
_a,_c=b.edges()[FRONT]; _d=[_c[0]-_a[0],_c[1]-_a[1]]; _l=math.hypot(*_d) or 1; _d=[_d[0]/_l,_d[1]/_l]
AXIS=_d if 'par'=='par' else [-_d[1],_d[0]]
b.colors['brick']=(0.55,0.32,0.24)
b.walls(EAVE,mat='wall')
b.gable_roof(EAVE,TOTAL,hip=False,axis=AXIS)
openings(b,FRONT,FLOORS,EAVE,spacing=3.2,w=1.0,arch=False,storefront=False,win_h=min(1.55,EAVE/FLOORS*0.55))
dormers_front(b,FRONT,3,EAVE,TOTAL)
porch_front(b,FRONT,0.72,2.0,min(3.0,EAVE*0.62),4)
[band(b,_h,_h+0.07,'accent',0.05) for _h in [0.45*i for i in range(1,int(EAVE/0.45))]]
chimneys(b,1,TOTAL+0.55)
# Independent review fix (separate reviewer, did not sculpt): held confirmed (97m2 too small for 19-room 2-story inn+ell, likely cabin/wrong resource); five-bay front rhythm and log porch posts per Sec7 emphasized; held flag retained
_a,_c=b.edges()[FRONT]; _n,_L=b.outward(_a,_c); _yaw=math.atan2(_c[1]-_a[1],_c[0]-_a[0])
def _fp(_t,_off=0): return (_a[0]+(_c[0]-_a[0])*_t+_n[0]*_off,_a[1]+(_c[1]-_a[1])*_t+_n[1]*_off)
for _t in (0.14,0.32,0.5,0.68,0.86):
 _x,_y=_fp(_t,1.9); b.box('accent',_x,_y,0,2.85,0.26,0.26)
band(b,0,0.6,'stone',0.14)
AZ=(180-147-35)%360  # oblique principal-front render azimuth
finish(b,EAVE,TOTAL,['Sec7: Log Cabin Inn 2st gable dormers, log walls, 5-bay front, 1st ell, Rustic ensemble 9 resources; photo distant inn sign/buildings','Queue footprint 97m2 height 6.374304294586182 score 56.4 front azimuth ~147'],['Unseen elevations use documented bay rhythm, undocumented inference; fine ornament represented by bands/blocks; palette from nomination material/photo tone where B/W', 'HELD: Footprint 97m2 too small for 19-room 2st inn+ell; likely a cabin resource/wrong resource, needs rematch'],materials=None,held=True,held_reason='Footprint 97m2 too small for 19-room 2st inn+ell; likely a cabin resource/wrong resource, needs rematch',mismatch='footprint-undersize',az=AZ,height_note='Eave/total from nomination stories/form + Overture height check; see evidence')
