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
 {'gersId':'f2eb6511-8758-4206-836c-34b66f025f3a','version':2,
  'outline':[[-122.6753812,45.5204155],[-122.6754495,45.5202886],[-122.6750936,45.5201946],[-122.6751634,45.5200649],[-122.6747979,45.5199683],[-122.6746598,45.5202249],[-122.6753812,45.5204155]]},
]
footprints.use(FOOTPRINTS, name="Railway Exchange Building and Huber's Restaurant")
from _oregon_tranche1_helpers import *
from _t10_helpers import openings, porch_front, columns_front, pediment_front, tower_corner, chimneys, dormers_front, crests, crenellate, balconies_front, awning_front, bay_front, flat_roof2, front_edge, barrel, dome
from _oregon_finish import finish
REF='79002132'; AZ=124; EAVE=21.5; TOTAL=22.8; FLOORS=6
# Railway Exchange Building and Huber's Restaurant, Portland -- bespoke manual sculpt, tranche24. Front outward az 21deg per nomination/photo; render az 124.
# Evidence: Sec7+photos: 6st office 1910 L site 200x50+50x100ft, Stark north 13 bays Fourth west 3 Third east 6, galvanized pilasters frieze column-spandrel plate windows arched top floor, storefront awnings; photo long arched-top block
b=B(REF, wall=(0.72, 0.62, 0.52), roof=(0.4, 0.38, 0.36), trim=(0.86, 0.8, 0.7), accent=(0.5, 0.42, 0.36))
FRONT=front_edge(b,21)
b.walls(EAVE); flat_roof2(b,EAVE); band(b,4.4,5.0,'trim'); band(b,20.7,21.5,'trim',off=0.28); openings(b,FRONT,6,EAVE,spacing=4.4,w=2.2,storefront=True,arch=True,win_h=2.0); awning_front(b,FRONT,h=3.9)
# render2 fix after render1-vs-photo review:
# independent review fix (render3): crests + duplicated awning on L block; arches only top floor in Sec7. Removed crests/duplicate awning, added pilaster strips + frieze band
_a,_c=b.edges()[FRONT]; _n,_L=b.outward(_a,_c); _yaw=math.atan2(_c[1]-_a[1],_c[0]-_a[0])
def _fp(_t,_off=0): return (_a[0]+(_c[0]-_a[0])*_t+_n[0]*_off,_a[1]+(_c[1]-_a[1])*_t+_n[1]*_off)
for _k in range(1,12):
 _x,_y=_fp(_k/12,0.15); b.box('trim',_x,_y,5.0,20.7,0.34,0.16,yaw=_yaw)

finish(b,EAVE,TOTAL,['Sec7+photos: 6st office 1910 L site 200x50+50x100ft, Stark north 13 bays Fourth west 3 Third east 6, galvanized pilasters frieze column-spandrel plate windows arched top floor, storefront awnings; photo long arched-top block','Queue footprint 1377m2 GERS f2eb6511-8758-4206-836c-34b66f025f3a front az 21deg'],['Unseen/secondary elevations inferred plain from footprint; bay rhythm from nomination Sec7/photos on principal facade', 'Render iteration x2 in REVIEW; fine ornament as bands/blocks, no photo textures', 'Sculptor pass only; separate reviewer follows (no render3/independent review by sculptor)'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/dimensions + photos, checked vs Overture height 22.3; see evidence')
