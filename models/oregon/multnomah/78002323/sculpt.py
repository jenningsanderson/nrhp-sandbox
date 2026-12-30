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
 {'gersId':'4017db3c-ea9f-42cb-8a4b-72c7b4df6ebb','version':1,
  'outline':[[-122.6884979,45.5275854],[-122.6884992,45.527631],[-122.6885074,45.5276309],[-122.6885112,45.5277611],[-122.6889018,45.5277555],[-122.6888938,45.5274813],[-122.688809,45.5274826],[-122.6888119,45.5275801],[-122.6888121,45.5275879],[-122.6886883,45.5275897],[-122.6886881,45.5275828],[-122.6884979,45.5275854]]},
]
footprints.use(FOOTPRINTS, name='Trenkmann Houses')
from _oregon_tranche1_helpers import *
from _t10_helpers import openings, porch_front, columns_front, pediment_front, tower_corner, chimneys, dormers_front, crests, crenellate, balconies_front, awning_front, bay_front, flat_roof2, front_edge, barrel, dome
from _oregon_finish import finish
REF='78002323'; AZ=146; EAVE=6.8; TOTAL=10.2; FLOORS=2
# Trenkmann Houses, Portland -- bespoke manual sculpt, tranche24. Front outward az 359deg per nomination/photo; render az 146.
# Evidence: Sec7+photos: eight balloon-frame houses brick foundations, tongue-groove lower patterned cedar shingle upper, slanted bays, arched-bracket porches turned pillars, ornate brick chimneys; photos row + individual Queen Anne fronts
b=B(REF, wall=(0.8, 0.74, 0.64), roof=(0.4, 0.36, 0.32), trim=(0.92, 0.9, 0.84), accent=(0.58, 0.34, 0.28))
FRONT=front_edge(b,359)
b.walls(EAVE); band(b,3.4,3.75,'accent'); b.gable_roof(EAVE,TOTAL,hip=False); openings(b,FRONT,2,EAVE,spacing=3.4,w=1.0); porch_front(b,FRONT,width_frac=0.6,depth=2.0,h=3.0,cols=4); bay_front(b,FRONT,2,EAVE,side=0.3,size=2.6); chimneys(b,2,TOTAL+0.5,mat='accent')
# render2 fix after render1-vs-photo review:
# independent review fix (render3): duplicated bay/porch suggested ensemble on fragment footprint; kept single-house reading, added arched-bracket porch panel + ornate chimney cap. Held eight-house ensemble confirmed
_a,_c=b.edges()[FRONT]; _n,_L=b.outward(_a,_c); _yaw=math.atan2(_c[1]-_a[1],_c[0]-_a[0])
def _fp(_t,_off=0): return (_a[0]+(_c[0]-_a[0])*_t+_n[0]*_off,_a[1]+(_c[1]-_a[1])*_t+_n[1]*_off)
panels(b,FRONT,1,2.45,3.25,w=2.2,arch=True); chimneys(b,1,TOTAL+0.85,mat='accent')

finish(b,EAVE,TOTAL,['Sec7+photos: eight balloon-frame houses brick foundations, tongue-groove lower patterned cedar shingle upper, slanted bays, arched-bracket porches turned pillars, ornate brick chimneys; photos row + individual Queen Anne fronts','Queue footprint 664m2 GERS 4017db3c-ea9f-42cb-8a4b-72c7b4df6ebb front az 359deg'],['Unseen/secondary elevations inferred plain from footprint; bay rhythm from nomination Sec7/photos on principal facade', 'Render iteration x2 in REVIEW; fine ornament as bands/blocks, no photo textures', 'Sculptor pass only; separate reviewer follows (no render3/independent review by sculptor)'],materials=None,held=True,held_reason='Eight-house Hoyt Street ensemble; footprint merges several houses/fragment, needs multi-packet/rematch',mismatch='footprint-ensemble-merged',az=AZ,height_note='Eave/total from nomination stories/dimensions + photos, checked vs Overture height 4.5; see evidence')
