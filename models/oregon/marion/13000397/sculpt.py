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
 {'gersId':'0e15ec37-a1a0-47e9-9da9-d4b62dc2a9b5','version':2,
  'outline':[[-122.7934699,45.0129429],[-122.7934568,45.0130349],[-122.7933506,45.0130273],[-122.7933409,45.0130949],[-122.7935746,45.0131116],[-122.7935974,45.012952],[-122.7934699,45.0129429]]},
]
footprints.use(FOOTPRINTS, name='Soderberg, Peter and Bertha, House')
from _oregon_tranche1_helpers import *
from _t10_helpers import openings,porch_front,columns_front,pediment_front,tower_corner,chimneys,dormers_front,crests,crenellate,balconies_front,awning_front,bay_front,flat_roof2,front_edge
from _oregon_finish import finish
REF='13000397'; AZ=319; EAVE=3.8; TOTAL=7.0; FLOORS=2
# Soderberg, Peter and Bertha, House, Silverton -- bespoke manual sculpt, tranche24. Front outward az 186deg per nomination/photo; render az 319.
# Evidence: Sec7+embedded photos: 1.5st Craftsman bungalow faces south Pine, side gable wide eaves knee braces, full-width front porch roof kick-out, broad shed dormer south, coved shiplap/drop siding shingle gables water-table; photos white house porch
b=B(REF, wall=(0.9, 0.88, 0.82), roof=(0.55, 0.45, 0.38), trim=(0.94, 0.92, 0.88), accent=(0.5, 0.42, 0.36))
FRONT=front_edge(b,186)
b.walls(EAVE); band(b,3.35,3.8,'trim'); b.gable_roof(EAVE,TOTAL,hip=False,axis=[1,0]); openings(b,FRONT,1,EAVE,spacing=3.0,w=1.15,win_h=1.6); porch_front(b,FRONT,width_frac=0.95,depth=2.3,h=3.0,cols=6); chimneys(b,1,TOTAL+0.3,mat='accent')
# render2 fix after render1-vs-photo review:
band(b,EAVE-0.45,EAVE-0.15,'trim',off=0.16)  # render2 refinement: eave/cornice band from photo
# independent review fix (render3): small dormer vs broad south shed dormer + full-width porch kick-out in photo; removed small dormer, added broad shed dormer box/glass + porch kick-out band
_a,_c=b.edges()[FRONT]; _n,_L=b.outward(_a,_c); _yaw=math.atan2(_c[1]-_a[1],_c[0]-_a[0])
def _fp(_t,_off=0): return (_a[0]+(_c[0]-_a[0])*_t+_n[0]*_off,_a[1]+(_c[1]-_a[1])*_t+_n[1]*_off)
_x,_y=_fp(0.5,-1.5); b.box('wall',_x,_y,EAVE+0.25,EAVE+1.75,_L*0.58,2.6,yaw=_yaw); _x,_y=_fp(0.5,-0.15); b.box('glass',_x,_y,EAVE+0.55,EAVE+1.5,_L*0.52,0.16,yaw=_yaw); band(b,2.75,3.05,'roof',off=0.45)

finish(b,EAVE,TOTAL,['Sec7+embedded photos: 1.5st Craftsman bungalow faces south Pine, side gable wide eaves knee braces, full-width front porch roof kick-out, broad shed dormer south, coved shiplap/drop siding shingle gables water-table; photos white house porch','Queue footprint 243m2 GERS 0e15ec37-a1a0-47e9-9da9-d4b62dc2a9b5 front az 186deg'],['Unseen/secondary elevations inferred plain from footprint; bay rhythm from nomination Sec7/photos on principal facade', 'Render iteration x2 in REVIEW; fine ornament as bands/blocks, no photo textures', 'Sculptor pass only; separate reviewer follows (no render3/independent review by sculptor)', 'Photos embedded in nomination Text PDF (separate Photos PDF absent/stub); exterior photo pages viewed'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/dimensions + photos, checked vs Overture height 3.137805700302124; see evidence')
