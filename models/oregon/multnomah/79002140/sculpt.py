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
 {'gersId':'52681c20-c8d3-48bb-8a2f-bd541d859090','version':1,
  'outline':[[-122.6770605,45.5412665],[-122.6770768,45.541266],[-122.6770775,45.5411191],[-122.6770386,45.5410951],[-122.6763719,45.5410936],[-122.6763662,45.5412649],[-122.6766447,45.5412655],[-122.6770605,45.5412665]]},
]
footprints.use(FOOTPRINTS, name='Smithson and McKay Brothers Blocks')
from _oregon_tranche1_helpers import *
from _t10_helpers import openings, porch_front, columns_front, pediment_front, tower_corner, chimneys, dormers_front, crests, crenellate, balconies_front, awning_front, bay_front, flat_roof2, front_edge, barrel, dome
from _oregon_finish import finish
REF='79002140'; AZ=145; EAVE=11.4; TOTAL=12.6; FLOORS=3
# Smithson and McKay Brothers Blocks, Portland -- bespoke manual sculpt, tranche24. Front outward az 0deg per nomination/photo; render az 145.
# Evidence: Sec7+photos: two contiguous 3st masonry blocks Smithson 1893 60x100ft + McKay Bros 1890 similar, combined footprint covers both, storefront bays differing entries, arched upper windows cornice; photos brick arched blocks seam/fire escape
b=B(REF, wall=(0.62, 0.4, 0.32), roof=(0.42, 0.4, 0.38), trim=(0.84, 0.78, 0.68), accent=(0.5, 0.42, 0.36))
FRONT=front_edge(b,0)
b.walls(EAVE); flat_roof2(b,EAVE); band(b,4.0,4.45,'trim'); band(b,10.7,11.4,'trim',off=0.28); openings(b,FRONT,3,EAVE,spacing=4.0,w=1.5,storefront=True,arch=True,win_h=1.9)
# render2 fix after render1-vs-photo review:
band(b,7.6,8.0,'trim')
# independent review fix (render3): duplicated crests (6+8) on two contiguous blocks; removed both rows, added block seam + cornice band distinguishing Smithson/McKay
_a,_c=b.edges()[FRONT]; _n,_L=b.outward(_a,_c); _yaw=math.atan2(_c[1]-_a[1],_c[0]-_a[0])
def _fp(_t,_off=0): return (_a[0]+(_c[0]-_a[0])*_t+_n[0]*_off,_a[1]+(_c[1]-_a[1])*_t+_n[1]*_off)
band(b,EAVE-0.55,EAVE,'trim',off=0.3); _x,_y=_fp(0.52,0.2); b.box('accent',_x,_y,0,EAVE,0.45,0.22,yaw=_yaw)

finish(b,EAVE,TOTAL,['Sec7+photos: two contiguous 3st masonry blocks Smithson 1893 60x100ft + McKay Bros 1890 similar, combined footprint covers both, storefront bays differing entries, arched upper windows cornice; photos brick arched blocks seam/fire escape','Queue footprint 1048m2 GERS 52681c20-c8d3-48bb-8a2f-bd541d859090 front az 0deg'],['Unseen/secondary elevations inferred plain from footprint; bay rhythm from nomination Sec7/photos on principal facade', 'Render iteration x2 in REVIEW; fine ornament as bands/blocks, no photo textures', 'Sculptor pass only; separate reviewer follows (no render3/independent review by sculptor)'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/dimensions + photos, checked vs Overture height 12.6; see evidence')
