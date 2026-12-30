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
 {'gersId':'c9ca606f-51ef-49f2-89dd-efe4771d1193','version':2,
  'outline':[[-117.834682,44.780339],[-117.8346817,44.7803623],[-117.8344734,44.780361],[-117.8344719,44.7804832],[-117.8348628,44.7804857],[-117.834863,44.7804695],[-117.8348974,44.7804697],[-117.8348973,44.7804835],[-117.8349184,44.7805056],[-117.8350621,44.7805057],[-117.8350624,44.7803477],[-117.8349218,44.7803476],[-117.8348981,44.7803669],[-117.834898,44.7803784],[-117.8348656,44.7803782],[-117.8348672,44.780237],[-117.8349515,44.7802374],[-117.8349528,44.7801184],[-117.834837,44.7801178],[-117.8348373,44.7800909],[-117.8348377,44.780056],[-117.8347001,44.7800553],[-117.8346998,44.78009],[-117.8346995,44.780117],[-117.83457,44.7801163],[-117.8345687,44.7802381],[-117.8346828,44.7802387],[-117.8346825,44.7802674],[-117.8346614,44.7802804],[-117.8346604,44.7803239],[-117.834682,44.780339]]},
]
footprints.use(FOOTPRINTS, name='St. Elizabeth Hospital (Old)')
from _oregon_tranche1_helpers import *
from _t10_helpers import openings,porch_front,columns_front,pediment_front,tower_corner,chimneys,dormers_front,crests,crenellate,balconies_front,awning_front,bay_front,flat_roof2,front_edge,barrel
from _oregon_review_helpers import gablet,arch_front
from _oregon_finish import finish
REF='89000047'
# St. Elizabeth Hospital (Old), Baker — bespoke manual sculpt, tranche22
# Evidence read/viewed: Sec7: 3st+high basement Jacobethan quarry-faced tuff H-plan 163x140ft, parapet gables entrance pavilion cross, polygonal bay, Tuscan portico, paired windows; photo stone hospital gable pavilion
b=B(REF,wall=(0.62, 0.58, 0.52),roof=(0.4, 0.38, 0.36),trim=(0.92, 0.9, 0.84),accent=(0.3, 0.26, 0.22))
EAVE=12.5; TOTAL=15.5; FLOORS=4
FRONT=front_edge(b,91)  # principal facade azimuth ~91deg per nomination/photo
_a,_c=b.edges()[FRONT]; _d=[_c[0]-_a[0],_c[1]-_a[1]]; _l=math.hypot(*_d) or 1; _d=[_d[0]/_l,_d[1]/_l]
AXIS=_d if 'par'=='par' else [-_d[1],_d[0]]
b.colors['brick']=(0.55,0.32,0.24)
b.walls(EAVE,mat='wall')
flat_roof2(b,EAVE)
openings(b,FRONT,FLOORS,EAVE,spacing=3.8,w=1.0,arch=True,storefront=False,win_h=min(1.55,EAVE/FLOORS*0.55))
gablet(b,FRONT,0.28,2.4,EAVE*0.55,TOTAL)
gablet(b,FRONT,0.72,2.4,EAVE*0.55,TOTAL)
bay_front(b,FRONT,FLOORS,EAVE,side=0.72,size=2.8)
columns_front(b,FRONT,4,min(EAVE*0.72,7.5),depth=1.7,width_frac=0.66)
[band(b,EAVE*i/FLOORS-0.14,EAVE*i/FLOORS+0.14,'trim',0.10) for i in range(1,FLOORS)]
# Independent review fix (separate reviewer, did not sculpt): central entrance pavilion with parapet gable/cross and Tuscan portico were offset/absent; central parapet-gabled pavilion, cross and portico columns added per Sec7/photo
_a,_c=b.edges()[FRONT]; _n,_L=b.outward(_a,_c); _yaw=math.atan2(_c[1]-_a[1],_c[0]-_a[0])
def _fp(_t,_off=0): return (_a[0]+(_c[0]-_a[0])*_t+_n[0]*_off,_a[1]+(_c[1]-_a[1])*_t+_n[1]*_off)
gablet(b,FRONT,0.5,4.6,EAVE*0.42,TOTAL+1.0)
_x,_y=_fp(0.5,0.95); b.box('trim',_x,_y,TOTAL+0.55,TOTAL+1.85,0.22,0.22); b.box('trim',_x,_y,TOTAL+1.25,TOTAL+1.45,1.05,0.2,yaw=_yaw)
for _t in (0.4,0.47,0.53,0.6):
 _x,_y=_fp(_t,1.85); prism(b,_x,_y,0.3,0,4.4,'trim',n=10)
AZ=(180-91-35)%360  # oblique principal-front render azimuth
finish(b,EAVE,TOTAL,['Sec7: 3st+high basement Jacobethan quarry-faced tuff H-plan 163x140ft, parapet gables entrance pavilion cross, polygonal bay, Tuscan portico, paired windows; photo stone hospital gable pavilion','Queue footprint 1371m2 height 9.757802963256836 score 60.0 front azimuth ~91'],['Unseen elevations use documented bay rhythm, undocumented inference; fine ornament represented by bands/blocks; palette from nomination material/photo tone where B/W'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form + Overture height check; see evidence')
