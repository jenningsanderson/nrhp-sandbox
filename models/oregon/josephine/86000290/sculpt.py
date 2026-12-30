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
 {'gersId':'fde4f2cf-38b2-4fcb-9a27-f15e620c4a6f','version':2,
  'outline':[[-123.3266441,42.4414514],[-123.3265166,42.4414127],[-123.3264956,42.4414495],[-123.3264514,42.4415291],[-123.3265776,42.4415707],[-123.3266441,42.4414514]]},
]
footprints.use(FOOTPRINTS, name='Clark-Norton House')
from _oregon_tranche1_helpers import *
from _t10_helpers import openings,porch_front,columns_front,pediment_front,tower_corner,chimneys,dormers_front,crests,crenellate,balconies_front,awning_front,bay_front,flat_roof2,front_edge,barrel
from _oregon_review_helpers import gablet,arch_front
from _oregon_finish import finish
REF='86000290'
# Clark-Norton House, Grants Pass — bespoke manual sculpt, tranche22
# Evidence read/viewed: Sec7: 1st Italianate brick 47x36ft flat roof parapet, north facade central door flanked large windows segmental arches, brick corbel ornament; photo brick flat-roof block arched openings
b=B(REF,wall=(0.55, 0.32, 0.24),roof=(0.35, 0.33, 0.31),trim=(0.92, 0.9, 0.84),accent=(0.55, 0.32, 0.24))
EAVE=4.6; TOTAL=5.1; FLOORS=1
FRONT=front_edge(b,24)  # principal facade azimuth ~24deg per nomination/photo
_a,_c=b.edges()[FRONT]; _d=[_c[0]-_a[0],_c[1]-_a[1]]; _l=math.hypot(*_d) or 1; _d=[_d[0]/_l,_d[1]/_l]
AXIS=_d if 'par'=='par' else [-_d[1],_d[0]]
b.colors['brick']=(0.55,0.32,0.24)
b.walls(EAVE,mat='wall')
flat_roof2(b,EAVE)
openings(b,FRONT,FLOORS,EAVE,spacing=3.6,w=1.0,arch=True,storefront=False,win_h=min(1.55,EAVE/FLOORS*0.55))
band(b,EAVE-0.38,EAVE,'trim',0.16)
[band(b,EAVE*i/FLOORS-0.14,EAVE*i/FLOORS+0.14,'trim',0.10) for i in range(1,FLOORS)]
# Independent review fix (separate reviewer, did not sculpt): brick corbel ornament and segmental-arch north front were plain; corbelled brick cornice bands, parapet cap and arched central entry added per Sec7/photo
_a,_c=b.edges()[FRONT]; _n,_L=b.outward(_a,_c); _yaw=math.atan2(_c[1]-_a[1],_c[0]-_a[0])
def _fp(_t,_off=0): return (_a[0]+(_c[0]-_a[0])*_t+_n[0]*_off,_a[1]+(_c[1]-_a[1])*_t+_n[1]*_off)
band(b,EAVE-0.75,EAVE-0.45,'accent',0.2); band(b,EAVE+0.3,EAVE+0.62,'accent',0.18)
arch_front(b,FRONT,0.5,2.2,0.1,3.4,'trim')
AZ=(180-24-35)%360  # oblique principal-front render azimuth
finish(b,EAVE,TOTAL,['Sec7: 1st Italianate brick 47x36ft flat roof parapet, north facade central door flanked large windows segmental arches, brick corbel ornament; photo brick flat-roof block arched openings','Queue footprint 161m2 height 6.740265369415283 score 64.9 front azimuth ~24'],['Unseen elevations use documented bay rhythm, undocumented inference; fine ornament represented by bands/blocks; palette from nomination material/photo tone where B/W'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form + Overture height check; see evidence')
