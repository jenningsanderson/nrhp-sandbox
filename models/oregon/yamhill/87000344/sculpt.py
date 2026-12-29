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
from _oregon_builder import B,record,ROOT
from _oregon_tranche1_helpers import *
from _t10_helpers import openings,porch_front,columns_front,pediment_front,tower_corner,chimneys,dormers_front,crests,crenellate,balconies_front,awning_front,bay_front,flat_roof2,front_edge,barrel
from _oregon_review_helpers import gablet,arch_front
from _oregon_finish import finish
REF='87000344'
# Diehl--Seitters House, Dayton — bespoke manual sculpt, tranche22
# Evidence read/viewed: Sec7: 1st Classic Revival clapboard 28x54ft, medium gable eave to SE street, rear shed wing, small front porch lattice; photo white gable house porch
b=B(REF,wall=(0.92, 0.9, 0.84),roof=(0.45, 0.42, 0.4),trim=(0.92, 0.9, 0.84),accent=(0.3, 0.26, 0.22))
EAVE=3.4; TOTAL=5.8; FLOORS=1
FRONT=front_edge(b,144)  # principal facade azimuth ~144deg per nomination/photo
_a,_c=b.edges()[FRONT]; _d=[_c[0]-_a[0],_c[1]-_a[1]]; _l=math.hypot(*_d) or 1; _d=[_d[0]/_l,_d[1]/_l]
AXIS=_d if 'par'=='par' else [-_d[1],_d[0]]
b.colors['brick']=(0.55,0.32,0.24)
b.walls(EAVE,mat='wall')
b.gable_roof(EAVE,TOTAL,hip=False,axis=AXIS)
openings(b,FRONT,FLOORS,EAVE,spacing=3.2,w=1.0,arch=False,storefront=False,win_h=min(1.55,EAVE/FLOORS*0.55))
porch_front(b,FRONT,0.34,1.5,min(2.7,EAVE*0.75),2)
chimneys(b,1,TOTAL+0.55)
# Independent review fix (separate reviewer, did not sculpt): held confirmed (204m2 vs 28x54ft=140m2, length oversize); lattice front porch and boxed-eave cornice per Sec7 added; held flag retained
_a,_c=b.edges()[FRONT]; _n,_L=b.outward(_a,_c); _yaw=math.atan2(_c[1]-_a[1],_c[0]-_a[0])
def _fp(_t,_off=0): return (_a[0]+(_c[0]-_a[0])*_t+_n[0]*_off,_a[1]+(_c[1]-_a[1])*_t+_n[1]*_off)
for _t in (0.36,0.5,0.64):
 _x,_y=_fp(_t,1.4); b.box('trim',_x,_y,0.15,2.35,0.09,0.09,yaw=_yaw+0.5)
band(b,EAVE-0.3,EAVE,'trim',0.16)
AZ=(180-144-35)%360  # oblique principal-front render azimuth
finish(b,EAVE,TOTAL,['Sec7: 1st Classic Revival clapboard 28x54ft, medium gable eave to SE street, rear shed wing, small front porch lattice; photo white gable house porch','Queue footprint 204m2 height 4.679654598236084 score 64.2 front azimuth ~144'],['Unseen elevations use documented bay rhythm, undocumented inference; fine ornament represented by bands/blocks; palette from nomination material/photo tone where B/W', 'HELD: Footprint 204m2 rect 24x8.4m vs nomination 28x54ft=140m2; length oversize/merges rear structures, needs rematch'],materials=None,held=True,held_reason='Footprint 204m2 rect 24x8.4m vs nomination 28x54ft=140m2; length oversize/merges rear structures, needs rematch',mismatch='footprint-oversize',az=AZ,height_note='Eave/total from nomination stories/form + Overture height check; see evidence')
