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
 {'gersId':'5e2c6560-6e2f-4a89-8e31-a05376d6cb66','version':3,
  'outline':[[-122.6724287,45.5636375],[-122.6723841,45.5636373],[-122.6723826,45.5636373],[-122.6723832,45.56354],[-122.6722245,45.5635396],[-122.6722234,45.5637232],[-122.6719565,45.5637225],[-122.6719554,45.5638996],[-122.6719512,45.5638996],[-122.6719506,45.5639949],[-122.6723607,45.5639961],[-122.6723611,45.5639327],[-122.672379,45.5639328],[-122.6723789,45.5639544],[-122.6724166,45.5639545],[-122.6724168,45.5639234],[-122.6724673,45.5639235],[-122.6724677,45.5638665],[-122.6727883,45.5638675],[-122.6727934,45.5638675],[-122.6727937,45.5638079],[-122.6728165,45.5637852],[-122.6728143,45.5637019],[-122.6728142,45.5636964],[-122.6728138,45.5636808],[-122.6724693,45.5636811],[-122.6724692,45.5636942],[-122.672442,45.5636941],[-122.6724283,45.5636941],[-122.6724287,45.5636375]]},
]
footprints.use(FOOTPRINTS, name='Mount Hood Masonic Temple')
from _oregon_tranche1_helpers import *
from _t10_helpers import openings, porch_front, columns_front, pediment_front, tower_corner, chimneys, dormers_front, crests, crenellate, balconies_front, awning_front, bay_front, flat_roof2, front_edge, barrel, dome
from _oregon_finish import finish
REF='08000473'; AZ=235; EAVE=11.0; TOTAL=13.2; FLOORS=3
# Mount Hood Masonic Temple, Portland -- bespoke manual sculpt, tranche24. Front outward az 270deg per nomination/photo; render az 235.
# Evidence: Sec7+photos: 3st Georgian Revival red brick cast-stone trim, west Commercial Ave engaged portico pediment four Doric pilasters Masonic medallion acroteria, recessed outer bays 1/1 sash belt course; photos brick portico long side
b=B(REF, wall=(0.58, 0.3, 0.24), roof=(0.36, 0.34, 0.32), trim=(0.88, 0.84, 0.76), accent=(0.5, 0.46, 0.42))
FRONT=front_edge(b,270)
b.walls(EAVE); flat_roof2(b,EAVE); band(b,3.6,3.9,'trim'); band(b,10.4,11.0,'trim',off=0.25); openings(b,FRONT,3,EAVE,spacing=3.4,w=1.1)
# render2 fix after render1-vs-photo review:
columns_front(b,FRONT,4,8.6,depth=2.2,width_frac=0.5,r=0.5); pediment_front(b,FRONT,9.15,11.8,width_frac=0.54,depth=2.3)
# independent review fix (render3): portico duplicated at two scales (columns+pediment twice); removed smaller first set, kept engaged west portico, added Masonic medallion panel. Held merged parking/adjacent footprint confirmed
_a,_c=b.edges()[FRONT]; _n,_L=b.outward(_a,_c); _yaw=math.atan2(_c[1]-_a[1],_c[0]-_a[0])
def _fp(_t,_off=0): return (_a[0]+(_c[0]-_a[0])*_t+_n[0]*_off,_a[1]+(_c[1]-_a[1])*_t+_n[1]*_off)
panels(b,FRONT,1,8.9,10.1,w=1.25,mat='trim',arch=True)

finish(b,EAVE,TOTAL,['Sec7+photos: 3st Georgian Revival red brick cast-stone trim, west Commercial Ave engaged portico pediment four Doric pilasters Masonic medallion acroteria, recessed outer bays 1/1 sash belt course; photos brick portico long side','Queue footprint 2002m2 GERS 5e2c6560-6e2f-4a89-8e31-a05376d6cb66 front az 270deg'],['Unseen/secondary elevations inferred plain from footprint; bay rhythm from nomination Sec7/photos on principal facade', 'Render iteration x2 in REVIEW; fine ornament as bands/blocks, no photo textures', 'Sculptor pass only; separate reviewer follows (no render3/independent review by sculptor)'],materials=None,held=True,held_reason='Footprint 2002m2/67x50m vs rectangular temple on south end of 100x200ft parcel (north parking); merges parking/adjacent mass, needs rematch',mismatch='footprint-merged-oversize',az=AZ,height_note='Eave/total from nomination stories/dimensions + photos, checked vs Overture height 8.784156799316406; see evidence')
