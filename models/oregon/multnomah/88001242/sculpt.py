# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
import sys, math
from pathlib import Path
sys.path.insert(0, str((_REPO / 'pipeline/manual')))
from footprint_builder import B, record, ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'c9294576-6c9e-4279-8725-0a6ad3793065','version':1,
  'outline':[[-122.7043187,45.5094968],[-122.7043229,45.5095314],[-122.7044268,45.5095192],[-122.704423,45.5094969],[-122.704452,45.5094963],[-122.7044387,45.509303],[-122.704326,45.5093133],[-122.7043266,45.5093275],[-122.7042574,45.509337],[-122.7042553,45.5093574],[-122.7042438,45.5093597],[-122.7042242,45.5093764],[-122.7042201,45.5094213],[-122.7042322,45.5094353],[-122.7042471,45.5094452],[-122.7042707,45.509455],[-122.7042774,45.5094793],[-122.7042946,45.5094728],[-122.7042957,45.5095013],[-122.7043187,45.5094968]]},
]
footprints.use(FOOTPRINTS, name='Price, O. L., House')
from _oregon_tranche1_helpers import *
from _t10_helpers import openings, porch_front, columns_front, pediment_front, tower_corner, chimneys, dormers_front, crests, crenellate, balconies_front, awning_front, bay_front, flat_roof2, front_edge, barrel, dome
from _oregon_finish import finish
REF='88001242'; AZ=238; EAVE=8.4; TOTAL=11.6; FLOORS=3
# Price, O. L., House, Portland -- bespoke manual sculpt, tranche24. Front outward az 267deg per nomination/photo; render az 238.
# Evidence: Sec7+photos: Mediterranean Revival 1928-29 2.5st stucco irregular plan red tile hip roofs, formal west facade central bay leaded casements iron balcony scrolls, south arched portico tile gable, septagonal bay east, stucco chimney terra-cotta flues
b=B(REF, wall=(0.88, 0.82, 0.72), roof=(0.64, 0.32, 0.24), trim=(0.93, 0.9, 0.84), accent=(0.45, 0.42, 0.4))
FRONT=front_edge(b,267)
b.walls(EAVE); b.gable_roof(EAVE,TOTAL,hip=True); openings(b,FRONT,3,EAVE,spacing=3.1,w=1.15,arch=True); balconies_front(b,FRONT,3,EAVE,count=1); porch_front(b,FRONT,width_frac=0.24,depth=1.8,h=3.2,cols=2,roof_mat='roof'); chimneys(b,1,TOTAL+0.8,mat='trim')
# render2 fix after render1-vs-photo review:
band(b,7.9,8.4,'roof',off=0.28); bay_front(b,FRONT,3,EAVE,side=0.82,size=2.6)
# independent review fix (render3): septagonal bay + arch-all openings obscured west formal facade central bay/iron balcony + south arched portico; added central balcony rail, arched portico panel, tile eave band kept
_a,_c=b.edges()[FRONT]; _n,_L=b.outward(_a,_c); _yaw=math.atan2(_c[1]-_a[1],_c[0]-_a[0])
def _fp(_t,_off=0): return (_a[0]+(_c[0]-_a[0])*_t+_n[0]*_off,_a[1]+(_c[1]-_a[1])*_t+_n[1]*_off)
balconies_front(b,FRONT,3,EAVE,count=1); panels(b,FRONT,1,0.15,3.3,w=1.7,arch=True,door_at=0)

finish(b,EAVE,TOTAL,['Sec7+photos: Mediterranean Revival 1928-29 2.5st stucco irregular plan red tile hip roofs, formal west facade central bay leaded casements iron balcony scrolls, south arched portico tile gable, septagonal bay east, stucco chimney terra-cotta flues','Queue footprint 333m2 GERS c9294576-6c9e-4279-8725-0a6ad3793065 front az 267deg'],['Unseen/secondary elevations inferred plain from footprint; bay rhythm from nomination Sec7/photos on principal facade', 'Render iteration x2 in REVIEW; fine ornament as bands/blocks, no photo textures', 'Sculptor pass only; separate reviewer follows (no render3/independent review by sculptor)'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/dimensions + photos, checked vs Overture height 6.1; see evidence')
