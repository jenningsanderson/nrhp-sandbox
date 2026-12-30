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
 {'gersId':'73eb79d7-d924-4360-bff5-3803e1b0e405','version':1,
  'outline':[[-123.1195714,44.4052693],[-123.1194341,44.4052719],[-123.1194392,44.4054088],[-123.1194746,44.4054082],[-123.1194755,44.4054332],[-123.1195459,44.4054319],[-123.1195466,44.405451],[-123.119607,44.4054499],[-123.1196035,44.4053553],[-123.1195746,44.4053558],[-123.1195714,44.4052693]]},
]
footprints.use(FOOTPRINTS, name='Smith, James Alexander, and Elmarion, Barn and Lame--Smith House')
from _oregon_tranche1_helpers import *
from _t10_helpers import openings,porch_front,columns_front,pediment_front,tower_corner,chimneys,dormers_front,crests,crenellate,balconies_front,awning_front,bay_front,flat_roof2,front_edge,barrel
from _oregon_review_helpers import gablet,arch_front
from _oregon_finish import finish
REF='99000783'
# Smith, James Alexander, and Elmarion, Barn and Lame--Smith House, Halsey — bespoke manual sculpt, tranche22
# Evidence read/viewed: Sec7: Smith Barn 40x60ft timber frame, vertical siding gray white trim, medium gable N-S axis, cupolas cross-gable, lean-to; photo white/gray barn cupolas
b=B(REF,wall=(0.62, 0.62, 0.6),roof=(0.42, 0.4, 0.38),trim=(0.92, 0.9, 0.84),accent=(0.3, 0.26, 0.22))
EAVE=5.2; TOTAL=8.6; FLOORS=2
FRONT=front_edge(b,178)  # principal facade azimuth ~178deg per nomination/photo
_a,_c=b.edges()[FRONT]; _d=[_c[0]-_a[0],_c[1]-_a[1]]; _l=math.hypot(*_d) or 1; _d=[_d[0]/_l,_d[1]/_l]
AXIS=_d if 'perp'=='par' else [-_d[1],_d[0]]
b.colors['brick']=(0.55,0.32,0.24)
b.walls(EAVE,mat='wall')
b.gable_roof(EAVE,TOTAL,hip=False,axis=AXIS)
openings(b,FRONT,FLOORS,EAVE,spacing=4.5,w=1.0,arch=False,storefront=False,win_h=min(1.55,EAVE/FLOORS*0.55))
[ (prism(b,b.cx,b.cy+_o,0.85,TOTAL-0.5,TOTAL+0.7,'trim',n=8), cone(b,b.cx,b.cy+_o,1.05,TOTAL+0.7,TOTAL+1.7,'roof',n=8)) for _o in (-3.2,3.2)]
# Independent review fix (separate reviewer, did not sculpt): cupolas read as flattened hats and lean-to/big barn doors missing; taller louvered cupolas with cross-gable caps, lean-to shed and large sliding barn door added per Sec7/photo
_a,_c=b.edges()[FRONT]; _n,_L=b.outward(_a,_c); _yaw=math.atan2(_c[1]-_a[1],_c[0]-_a[0])
def _fp(_t,_off=0): return (_a[0]+(_c[0]-_a[0])*_t+_n[0]*_off,_a[1]+(_c[1]-_a[1])*_t+_n[1]*_off)
for _o in (-3.2,3.2):
 prism(b,b.cx,b.cy+_o,0.8,TOTAL-0.2,TOTAL+0.95,'trim',n=8); cone(b,b.cx,b.cy+_o,1.05,TOTAL+0.95,TOTAL+2.05,'roof',n=8)
_x,_y=_fp(0.62,0.35); b.box('accent',_x,_y,0.1,3.6,2.6,0.16,yaw=_yaw)
_x,_y=_fp(0.2,1.5); b.box('roof',_x,_y,2.5,3.1,4.2,3.0,yaw=_yaw)
AZ=(180-178-35)%360  # oblique principal-front render azimuth
finish(b,EAVE,TOTAL,['Sec7: Smith Barn 40x60ft timber frame, vertical siding gray white trim, medium gable N-S axis, cupolas cross-gable, lean-to; photo white/gray barn cupolas','Queue footprint 219m2 height None score 64.5 front azimuth ~178'],['Unseen elevations use documented bay rhythm, undocumented inference; fine ornament represented by bands/blocks; palette from nomination material/photo tone where B/W'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form + Overture height check; see evidence')
