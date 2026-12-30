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
 {'gersId':'8bca5bae-bcd8-4a83-82e9-9bb926f748ab','version':3,
  'outline':[[-122.7128109,42.1933655],[-122.7128118,42.1933079],[-122.7126068,42.1933061],[-122.7126052,42.1934044],[-122.7128654,42.1934066],[-122.712866,42.193366],[-122.7128109,42.1933655]]},
]
footprints.use(FOOTPRINTS, name='Boslough-Claycomb House')
from _oregon_tranche1_helpers import *
from _t10_helpers import openings,porch_front,columns_front,pediment_front,tower_corner,chimneys,dormers_front,crests,crenellate,balconies_front,awning_front,bay_front,flat_roof2,front_edge,barrel
from _oregon_review_helpers import gablet,arch_front
from _oregon_finish import finish
REF='81000486'
# Boslough-Claycomb House, Ashland — bespoke manual sculpt, tranche22
# Evidence read/viewed: Sec7: 1st Bungalow 36x60ft, longitudinal gable crossed by 2 north gables, east front porch shed roof on tapered cobblestone columns, shingle+weatherboard light paint, stone chimney; photo low bungalow porch
b=B(REF,wall=(0.85, 0.8, 0.68),roof=(0.38, 0.34, 0.3),trim=(0.92, 0.9, 0.84),accent=(0.62, 0.58, 0.52))
EAVE=3.4; TOTAL=5.6; FLOORS=1
FRONT=front_edge(b,91)  # principal facade azimuth ~91deg per nomination/photo
_a,_c=b.edges()[FRONT]; _d=[_c[0]-_a[0],_c[1]-_a[1]]; _l=math.hypot(*_d) or 1; _d=[_d[0]/_l,_d[1]/_l]
AXIS=_d if 'perp'=='par' else [-_d[1],_d[0]]
b.colors['brick']=(0.55,0.32,0.24)
b.walls(EAVE,mat='wall')
b.gable_roof(EAVE,TOTAL,hip=False,axis=AXIS)
openings(b,FRONT,FLOORS,EAVE,spacing=3.2,w=1.0,arch=False,storefront=False,win_h=min(1.55,EAVE/FLOORS*0.55))
porch_front(b,FRONT,0.94,2.2,min(3.1,EAVE*0.7),5)
gablet(b,FRONT,0.28,2.4,EAVE*0.55,TOTAL)
gablet(b,FRONT,0.72,2.4,EAVE*0.55,TOTAL)
chimneys(b,1,TOTAL+0.55)
band(b,0,0.72,'stone',0.12)
# Independent review fix (separate reviewer, did not sculpt): east front porch columns were thin trim posts; tapered cobblestone porch columns and dominant front cross-gable per Sec7/photo added
_a,_c=b.edges()[FRONT]; _n,_L=b.outward(_a,_c); _yaw=math.atan2(_c[1]-_a[1],_c[0]-_a[0])
def _fp(_t,_off=0): return (_a[0]+(_c[0]-_a[0])*_t+_n[0]*_off,_a[1]+(_c[1]-_a[1])*_t+_n[1]*_off)
for _t in (0.18,0.38,0.62,0.82):
 _x,_y=_fp(_t,2.0); b.box('stone',_x,_y,0,1.15,0.85,0.85,yaw=_yaw); b.box('stone',_x,_y,1.15,2.35,0.5,0.5,yaw=_yaw)
gablet(b,FRONT,0.5,4.2,EAVE*0.45,TOTAL+0.25)
AZ=(180-91-35)%360  # oblique principal-front render azimuth
finish(b,EAVE,TOTAL,['Sec7: 1st Bungalow 36x60ft, longitudinal gable crossed by 2 north gables, east front porch shed roof on tapered cobblestone columns, shingle+weatherboard light paint, stone chimney; photo low bungalow porch','Queue footprint 205m2 height 4.915719032287598 score 65.6 front azimuth ~91'],['Unseen elevations use documented bay rhythm, undocumented inference; fine ornament represented by bands/blocks; palette from nomination material/photo tone where B/W'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form + Overture height check; see evidence')
