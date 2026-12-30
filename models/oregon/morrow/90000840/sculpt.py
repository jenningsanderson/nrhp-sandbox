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
 {'gersId':'a64f93a8-74ce-4397-a5f2-070c4e472b4b','version':1,
  'outline':[[-119.5530114,45.353382],[-119.5533497,45.3533889],[-119.5533659,45.3529944],[-119.5530765,45.3529885],[-119.5530694,45.3531611],[-119.5530205,45.3531601],[-119.5530114,45.353382]]},
]
footprints.use(FOOTPRINTS, name='Gilliam and Bisbee Building')
from _oregon_tranche1_helpers import *
from _t10_helpers import openings,porch_front,columns_front,pediment_front,tower_corner,chimneys,dormers_front,crests,crenellate,balconies_front,awning_front,bay_front,flat_roof2,front_edge,barrel
from _oregon_review_helpers import gablet,arch_front
from _oregon_finish import finish
REF='90000840'
# Gilliam and Bisbee Building, Heppner — bespoke manual sculpt, tranche22
# Evidence read/viewed: Sec7: 2st commercial brick/stucco, flat roof, pilasters faux chimney caps, corbel courses, storefront, corner public facades; photo ornate 2st store block pilasters
b=B(REF,wall=(0.78, 0.7, 0.58),roof=(0.4, 0.38, 0.35),trim=(0.92, 0.9, 0.84),accent=(0.55, 0.32, 0.24))
EAVE=7.6; TOTAL=8.4; FLOORS=2
FRONT=front_edge(b,2)  # principal facade azimuth ~2deg per nomination/photo
_a,_c=b.edges()[FRONT]; _d=[_c[0]-_a[0],_c[1]-_a[1]]; _l=math.hypot(*_d) or 1; _d=[_d[0]/_l,_d[1]/_l]
AXIS=_d if 'par'=='par' else [-_d[1],_d[0]]
b.colors['brick']=(0.55,0.32,0.24)
b.walls(EAVE,mat='wall')
flat_roof2(b,EAVE)
openings(b,FRONT,FLOORS,EAVE,spacing=3.8,w=1.0,arch=False,storefront=True,win_h=min(1.55,EAVE/FLOORS*0.55))
band(b,EAVE-0.38,EAVE,'trim',0.16)
crests(b,FRONT,EAVE,6)
# Independent review fix (separate reviewer, did not sculpt): pilasters with faux chimney caps and corbel courses (Sec7/photo) read as small teeth; tall pilaster caps, corbel bands and storefront transom added, cresting retained as caps
_a,_c=b.edges()[FRONT]; _n,_L=b.outward(_a,_c); _yaw=math.atan2(_c[1]-_a[1],_c[0]-_a[0])
def _fp(_t,_off=0): return (_a[0]+(_c[0]-_a[0])*_t+_n[0]*_off,_a[1]+(_c[1]-_a[1])*_t+_n[1]*_off)
for _t in (0.06,0.28,0.5,0.72,0.94):
 _x,_y=_fp(_t,0.3); b.box('accent',_x,_y,0.4,EAVE+1.05,0.85,0.45,yaw=_yaw); b.box('trim',_x,_y,EAVE+1.05,EAVE+1.4,1.15,0.6,yaw=_yaw)
band(b,EAVE-1.15,EAVE-0.8,'accent',0.18); band(b,3.55,3.9,'trim',0.16)
AZ=(180-2-35)%360  # oblique principal-front render azimuth
finish(b,EAVE,TOTAL,['Sec7: 2st commercial brick/stucco, flat roof, pilasters faux chimney caps, corbel courses, storefront, corner public facades; photo ornate 2st store block pilasters','Queue footprint 1091m2 height 5.315884590148926 score 63.0 front azimuth ~2'],['Unseen elevations use documented bay rhythm, undocumented inference; fine ornament represented by bands/blocks; palette from nomination material/photo tone where B/W'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form + Overture height check; see evidence')
