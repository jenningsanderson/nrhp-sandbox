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
 {'gersId':'b8ff197d-529b-4cf4-9300-ed78f0c17344','version':2,
  'outline':[[-124.495596,42.7461043],[-124.4956837,42.7461049],[-124.495684,42.7460843],[-124.4957269,42.7460846],[-124.4957276,42.7460271],[-124.4957049,42.7460269],[-124.4957053,42.7459928],[-124.4956876,42.7459811],[-124.4956877,42.7459731],[-124.4956312,42.7459727],[-124.4956308,42.7459972],[-124.495579,42.7459968],[-124.4955783,42.7460497],[-124.4955967,42.7460498],[-124.495596,42.7461043]]},
]
footprints.use(FOOTPRINTS, name='Lindberg, Peter John, House')
from _oregon_tranche1_helpers import *
from _t10_helpers import openings,porch_front,columns_front,pediment_front,tower_corner,chimneys,dormers_front,crests,crenellate,balconies_front,awning_front,bay_front,flat_roof2,front_edge
from _oregon_finish import finish
REF='14001131'; AZ=234; EAVE=5.2; TOTAL=8.6; FLOORS=2
# Lindberg, Peter John, House, Port Orford -- bespoke manual sculpt, tranche24. Front outward az 271deg per nomination/photo; render az 234.
# Evidence: Sec7+embedded photos: 1.5st Queen Anne 1892-96, unpainted patterned wood shingles walls+roof, offset cross gables, corner tower conical roof, west elevated porch entry, brick chimney, decorative woodwork
b=B(REF, wall=(0.42, 0.36, 0.3), roof=(0.38, 0.34, 0.3), trim=(0.8, 0.74, 0.64), accent=(0.5, 0.3, 0.22))
FRONT=front_edge(b,271)
b.walls(EAVE); b.gable_roof(EAVE,TOTAL,hip=False); openings(b,FRONT,2,EAVE,spacing=2.8,w=0.95); porch_front(b,FRONT,width_frac=0.55,depth=1.9,h=2.9,cols=3); chimneys(b,1,TOTAL+0.4,mat='accent')
# render2 fix after render1-vs-photo review:
band(b,EAVE-0.45,EAVE-0.15,'trim',off=0.16)  # render2 refinement: eave/cornice band from photo
# independent review fix (render3): corner tower with conical roof (photo landmark) was at far/hidden corner and undersized vs cross-gabled shingle mass; moved/enlarged octagonal tower to visible front corner
_a,_c=b.edges()[FRONT]; _n,_L=b.outward(_a,_c); _yaw=math.atan2(_c[1]-_a[1],_c[0]-_a[0])
def _fp(_t,_off=0): return (_a[0]+(_c[0]-_a[0])*_t+_n[0]*_off,_a[1]+(_c[1]-_a[1])*_t+_n[1]*_off)
tower_corner(b,FRONT,side=1,size=3.7,h=7.0,roof_h=3.3,octagon=True)

finish(b,EAVE,TOTAL,['Sec7+embedded photos: 1.5st Queen Anne 1892-96, unpainted patterned wood shingles walls+roof, offset cross gables, corner tower conical roof, west elevated porch entry, brick chimney, decorative woodwork','Queue footprint 137m2 GERS b8ff197d-529b-4cf4-9300-ed78f0c17344 front az 271deg'],['Unseen/secondary elevations inferred plain from footprint; bay rhythm from nomination Sec7/photos on principal facade', 'Render iteration x2 in REVIEW; fine ornament as bands/blocks, no photo textures', 'Sculptor pass only; separate reviewer follows (no render3/independent review by sculptor)', 'Photos embedded in nomination Text PDF (separate Photos PDF absent/stub); exterior photo pages viewed'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/dimensions + photos, checked vs Overture height 5.213842868804932; see evidence')
