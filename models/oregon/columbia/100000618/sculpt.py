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
 {'gersId':'f9aa9cec-ebbe-4d78-a8d3-86813f254fe1','version':2,
  'outline':[[-122.8785963,45.7594892],[-122.8787882,45.759481],[-122.8787845,45.7594385],[-122.8787837,45.7594298],[-122.8787749,45.7593305],[-122.8788581,45.759327],[-122.8788495,45.7592301],[-122.8787607,45.7592339],[-122.8785195,45.7592443],[-122.8785353,45.7594229],[-122.8785375,45.7594478],[-122.8785925,45.7594455],[-122.8785963,45.7594892]]},
]
footprints.use(FOOTPRINTS, name='United States Post Office (Scappoose)')
from _oregon_tranche1_helpers import *
from _t10_helpers import openings,porch_front,columns_front,pediment_front,tower_corner,chimneys,dormers_front,crests,crenellate,balconies_front,awning_front,bay_front,flat_roof2,front_edge
from _oregon_finish import finish
REF='100000618'; AZ=59; EAVE=4.4; TOTAL=5.2; FLOORS=1
# United States Post Office (Scappoose), Scappoose -- bespoke manual sculpt, tranche24. Front outward az 86deg per nomination/photo; render az 59.
# Evidence: Sec7+embedded photos: Modern post office 1966 1st reinforced concrete flat roof east to US30, modular gray stucco full-height panels alternating plate glass/aluminum, forward east element six window panels entry north, west loading dock roll-ups; photos beige panel/glass box
b=B(REF, wall=(0.8, 0.76, 0.68), roof=(0.45, 0.44, 0.42), trim=(0.6, 0.5, 0.42), accent=(0.35, 0.42, 0.5))
FRONT=front_edge(b,86)
b.walls(EAVE); flat_roof2(b,EAVE); panels(b,FRONT,6,0.25,4.0,w=1.55); band(b,4.15,4.4,'trim',off=0.18); openings(b,FRONT,1,EAVE,spacing=4.4,w=1.8,win_h=2.4,door=False)
# render2 fix after render1-vs-photo review:
# independent review fix (render3): full-height columns+entablature slab contradicted modular panel/glass post office; removed columns, added alternating panel mullions + forward entry element emphasis
_a,_c=b.edges()[FRONT]; _n,_L=b.outward(_a,_c); _yaw=math.atan2(_c[1]-_a[1],_c[0]-_a[0])
def _fp(_t,_off=0): return (_a[0]+(_c[0]-_a[0])*_t+_n[0]*_off,_a[1]+(_c[1]-_a[1])*_t+_n[1]*_off)
for _k in range(1,12):
 _x,_y=_fp(_k/12,0.17); b.box('trim',_x,_y,0.2,4.15,0.26,0.18,yaw=_yaw)
_x,_y=_fp(0.82,0.55); b.box('wall',_x,_y,0,EAVE+0.25,6.5,1.1,yaw=_yaw); panels(b,FRONT,1,0.2,3.9,w=1.6,door_at=0)

finish(b,EAVE,TOTAL,['Sec7+embedded photos: Modern post office 1966 1st reinforced concrete flat roof east to US30, modular gray stucco full-height panels alternating plate glass/aluminum, forward east element six window panels entry north, west loading dock roll-ups; photos beige panel/glass box','Queue footprint 578m2 GERS f9aa9cec-ebbe-4d78-a8d3-86813f254fe1 front az 86deg'],['Unseen/secondary elevations inferred plain from footprint; bay rhythm from nomination Sec7/photos on principal facade', 'Render iteration x2 in REVIEW; fine ornament as bands/blocks, no photo textures', 'Sculptor pass only; separate reviewer follows (no render3/independent review by sculptor)', 'Photos embedded in nomination Text PDF (separate Photos PDF absent/stub); exterior photo pages viewed'],materials=None,held=False,held_reason=None,mismatch='footprint 578m2 vs 4516sqft building incl later loading dock/addition; dock mass retained in footprint walls',az=AZ,height_note='Eave/total from nomination stories/dimensions + photos, checked vs Overture height 5.102450847625732; see evidence')
