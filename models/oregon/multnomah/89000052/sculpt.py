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
 {'gersId':'fcec4924-018a-4541-87b3-9117a6b7e543','version':1,
  'outline':[[-122.6927232,45.5118491],[-122.6926768,45.5119449],[-122.6929227,45.5120029],[-122.6930026,45.5118349],[-122.6929548,45.5118231],[-122.6929651,45.5118014],[-122.692854,45.5117751],[-122.692845,45.5117939],[-122.6927944,45.5117821],[-122.6927597,45.5118572],[-122.6927232,45.5118491]]},
]
footprints.use(FOOTPRINTS, name='Gaston, Joseph, House')
from _oregon_tranche1_helpers import *
from _t10_helpers import openings,porch_front,columns_front,pediment_front,tower_corner,chimneys,dormers_front,crests,crenellate,balconies_front,awning_front,bay_front,flat_roof2,front_edge,barrel
from _oregon_review_helpers import gablet,arch_front
from _oregon_finish import finish
REF='89000052'
# Gaston, Joseph, House, Portland — bespoke manual sculpt, tranche22
# Evidence read/viewed: Sec7: 2.5st Bungalow/Craftsman, voluminous bellcast gable + minor hip, gabled dormer primary north facade, wood shingles, Camas sandstone base, open front porch, 3 chimneys; photo steep gable dark shingles porch
b=B(REF,wall=(0.55, 0.48, 0.4),roof=(0.34, 0.3, 0.27),trim=(0.92, 0.9, 0.84),accent=(0.62, 0.58, 0.52))
EAVE=7.0; TOTAL=11.2; FLOORS=3
FRONT=front_edge(b,18)  # principal facade azimuth ~18deg per nomination/photo
_a,_c=b.edges()[FRONT]; _d=[_c[0]-_a[0],_c[1]-_a[1]]; _l=math.hypot(*_d) or 1; _d=[_d[0]/_l,_d[1]/_l]
AXIS=_d if 'par'=='par' else [-_d[1],_d[0]]
b.colors['brick']=(0.55,0.32,0.24)
b.walls(EAVE,mat='wall')
b.gable_roof(EAVE,TOTAL,hip=False,axis=AXIS)
openings(b,FRONT,FLOORS,EAVE,spacing=3.6,w=1.0,arch=False,storefront=False,win_h=min(1.55,EAVE/FLOORS*0.55))
porch_front(b,FRONT,0.72,2.0,min(3.0,EAVE*0.62),4)
dormers_front(b,FRONT,1,EAVE,TOTAL)
band(b,0,0.72,'stone',0.12)
chimneys(b,2,TOTAL+0.55)
# Independent review fix (separate reviewer, did not sculpt): voluminous bellcast front gable and third chimney were missing (render2 flat 3-row block); dominant front gable, open porch posts and third chimney added per Sec7/photo
_a,_c=b.edges()[FRONT]; _n,_L=b.outward(_a,_c); _yaw=math.atan2(_c[1]-_a[1],_c[0]-_a[0])
def _fp(_t,_off=0): return (_a[0]+(_c[0]-_a[0])*_t+_n[0]*_off,_a[1]+(_c[1]-_a[1])*_t+_n[1]*_off)
gablet(b,FRONT,0.5,5.0,EAVE*0.42,TOTAL+0.35)
for _t in (0.18,0.38,0.62,0.82):
 _x,_y=_fp(_t,1.85); b.box('stone',_x,_y,0,1.0,0.75,0.75,yaw=_yaw); b.box('trim',_x,_y,1.0,2.85,0.34,0.34,yaw=_yaw)
chimneys(b,1,TOTAL+0.7)
AZ=(180-18-35)%360  # oblique principal-front render azimuth
finish(b,EAVE,TOTAL,['Sec7: 2.5st Bungalow/Craftsman, voluminous bellcast gable + minor hip, gabled dormer primary north facade, wood shingles, Camas sandstone base, open front porch, 3 chimneys; photo steep gable dark shingles porch','Queue footprint 399m2 height 8.5 score 64.8 front azimuth ~18'],['Unseen elevations use documented bay rhythm, undocumented inference; fine ornament represented by bands/blocks; palette from nomination material/photo tone where B/W'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form + Overture height check; see evidence')
