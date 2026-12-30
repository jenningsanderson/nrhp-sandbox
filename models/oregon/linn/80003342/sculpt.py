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
 {'gersId':'89ad370a-a2f9-4018-810a-c0b27d99a936','version':2,
  'outline':[[-123.0972156,44.6356156],[-123.0972084,44.6355744],[-123.0970952,44.6355843],[-123.0970973,44.6355967],[-123.097077,44.6355985],[-123.0970816,44.6356252],[-123.097102,44.6356234],[-123.0971094,44.6356659],[-123.0971226,44.6356647],[-123.097132,44.6357185],[-123.0971808,44.6357142],[-123.0971831,44.6357279],[-123.0972489,44.6357221],[-123.0972398,44.6356698],[-123.0972443,44.6356694],[-123.0972346,44.6356139],[-123.0972156,44.6356156]]},
]
footprints.use(FOOTPRINTS, name='Parker, Moses, House')
from _oregon_tranche1_helpers import *
from _t10_helpers import openings,porch_front,columns_front,pediment_front,tower_corner,chimneys,dormers_front,crests,crenellate,balconies_front,awning_front,bay_front,flat_roof2,front_edge
from _oregon_finish import finish
REF='80003342'; AZ=152; EAVE=4.2; TOTAL=7.8; FLOORS=2
# Parker, Moses, House, Albany -- bespoke manual sculpt, tranche24. Front outward az 353deg per nomination/photo; render az 152.
# Evidence: Sec7+photos: Gothic Revival 1875-77 1.5st T-plan 46x28ft drop siding steep cedar gables, 4/4 sash, north Bungalow gabled porch, lancet upper doors hood mouldings; photos steep cross gables north porch
b=B(REF, wall=(0.78, 0.74, 0.66), roof=(0.4, 0.36, 0.32), trim=(0.92, 0.9, 0.85), accent=(0.55, 0.42, 0.34))
FRONT=front_edge(b,353)
b.walls(EAVE); b.gable_roof(EAVE,TOTAL,hip=False); openings(b,FRONT,2,EAVE,spacing=2.9,w=0.95,arch=True); porch_front(b,FRONT,width_frac=0.82,depth=2.1,h=2.9,cols=4); chimneys(b,1,TOTAL+0.5,mat='accent')
# render2 fix after render1-vs-photo review:
band(b,EAVE-0.45,EAVE-0.15,'trim',off=0.16)  # render2 refinement: eave/cornice band from photo
# independent review fix (render3): two dormers not in photo; steep cross gable + lancet upper doors instead. Removed dormers, added cross-gable panel, lancet panels, gabled porch roof
_a,_c=b.edges()[FRONT]; _n,_L=b.outward(_a,_c); _yaw=math.atan2(_c[1]-_a[1],_c[0]-_a[0])
def _fp(_t,_off=0): return (_a[0]+(_c[0]-_a[0])*_t+_n[0]*_off,_a[1]+(_c[1]-_a[1])*_t+_n[1]*_off)
b.tri('wall',b.P(_fp(0.36,0.16),EAVE-0.2),b.P(_fp(0.64,0.16),EAVE-0.2),b.P(_fp(0.5,0.16),TOTAL+0.25)); panels(b,FRONT,2,3.7,5.6,w=0.8,arch=True); pediment_front(b,FRONT,2.95,4.15,width_frac=0.5,depth=2.1)

finish(b,EAVE,TOTAL,['Sec7+photos: Gothic Revival 1875-77 1.5st T-plan 46x28ft drop siding steep cedar gables, 4/4 sash, north Bungalow gabled porch, lancet upper doors hood mouldings; photos steep cross gables north porch','Queue footprint 158m2 GERS 89ad370a-a2f9-4018-810a-c0b27d99a936 front az 353deg'],['Unseen/secondary elevations inferred plain from footprint; bay rhythm from nomination Sec7/photos on principal facade', 'Render iteration x2 in REVIEW; fine ornament as bands/blocks, no photo textures', 'Sculptor pass only; separate reviewer follows (no render3/independent review by sculptor)'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/dimensions + photos, checked vs Overture height 3.9749999046325684; see evidence')
