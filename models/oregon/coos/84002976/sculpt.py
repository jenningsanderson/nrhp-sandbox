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
 {'gersId':'393d9059-4e83-4cad-ae35-b8b54b486a11','version':1,
  'outline':[[-124.2761518,43.3929874],[-124.2761395,43.3930075],[-124.2761963,43.393026],[-124.2761292,43.3931349],[-124.2762226,43.3931653],[-124.2763348,43.3929833],[-124.2762568,43.3929579],[-124.2762414,43.3929529],[-124.2761845,43.3929344],[-124.2761662,43.392964],[-124.2761472,43.3929578],[-124.2761327,43.3929811],[-124.2761518,43.3929874]]},
]
footprints.use(FOOTPRINTS, name='Tower-Flanagan House')
from _oregon_tranche1_helpers import *
from _t10_helpers import openings,porch_front,columns_front,pediment_front,tower_corner,chimneys,dormers_front,crests,crenellate,balconies_front,awning_front,bay_front,flat_roof2,front_edge,barrel
from _oregon_review_helpers import gablet,arch_front
from _oregon_finish import finish
REF='84002976'
# Tower-Flanagan House, Coos Bay — bespoke manual sculpt, tranche22
# Evidence read/viewed: Sec7: 1.5st Gothic Revival shiplap, complex steep gables 6 ends, shingled south gable/dormers, hip porches S/E; photo steep gable house
b=B(REF,wall=(0.82, 0.78, 0.68),roof=(0.4, 0.36, 0.32),trim=(0.92, 0.9, 0.84),accent=(0.3, 0.26, 0.22))
EAVE=4.6; TOTAL=8.4; FLOORS=2
FRONT=front_edge(b,204)  # principal facade azimuth ~204deg per nomination/photo
_a,_c=b.edges()[FRONT]; _d=[_c[0]-_a[0],_c[1]-_a[1]]; _l=math.hypot(*_d) or 1; _d=[_d[0]/_l,_d[1]/_l]
AXIS=_d if 'perp'=='par' else [-_d[1],_d[0]]
b.colors['brick']=(0.55,0.32,0.24)
b.walls(EAVE,mat='wall')
b.gable_roof(EAVE,TOTAL,hip=False,axis=AXIS)
openings(b,FRONT,FLOORS,EAVE,spacing=3.4,w=1.0,arch=False,storefront=False,win_h=min(1.55,EAVE/FLOORS*0.55))
porch_front(b,FRONT,0.72,2.0,min(3.0,EAVE*0.62),4)
gablet(b,FRONT,0.28,2.4,EAVE*0.55,TOTAL)
gablet(b,FRONT,0.72,2.4,EAVE*0.55,TOTAL)
chimneys(b,1,TOTAL+0.55)
# Independent review fix (separate reviewer, did not sculpt): steep south Gothic gable with paired lancets and hip porches read as narrow dormer panels; dominant steep front gable with lancet pair and hip porch posts added per Sec7/photo
_a,_c=b.edges()[FRONT]; _n,_L=b.outward(_a,_c); _yaw=math.atan2(_c[1]-_a[1],_c[0]-_a[0])
def _fp(_t,_off=0): return (_a[0]+(_c[0]-_a[0])*_t+_n[0]*_off,_a[1]+(_c[1]-_a[1])*_t+_n[1]*_off)
gablet(b,FRONT,0.5,4.4,EAVE*0.35,TOTAL+0.55)
for _t in (0.44,0.56):
 _x,_y=_fp(_t,0.85); b.box('glass',_x,_y,EAVE+0.7,TOTAL-0.7,0.55,0.12,yaw=_yaw)
for _t in (0.16,0.84):
 _x,_y=_fp(_t,1.9); b.box('trim',_x,_y,0,2.85,0.22,0.22)
AZ=(180-204-35)%360  # oblique principal-front render azimuth
finish(b,EAVE,TOTAL,['Sec7: 1.5st Gothic Revival shiplap, complex steep gables 6 ends, shingled south gable/dormers, hip porches S/E; photo steep gable house','Queue footprint 233m2 height None score 55.7 front azimuth ~204'],['Unseen elevations use documented bay rhythm, undocumented inference; fine ornament represented by bands/blocks; palette from nomination material/photo tone where B/W'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form + Overture height check; see evidence')
