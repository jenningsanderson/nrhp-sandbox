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
from _oregon_builder import B,record,ROOT
from _oregon_tranche1_helpers import *
from _t10_helpers import openings,porch_front,columns_front,pediment_front,tower_corner,chimneys,dormers_front,balconies_front,awning_front,bay_front,flat_roof2,front_edge
from _oregon_review_helpers import gablet,arch_front
from _t21_helpers import gambrel_roof,saltbox_roof,halftimber_front,mission_parapet,false_front,cupola_lookout,corner_turrets,water_tower,piazza,arched_porch,twin_gables,tile_fringe,solarium
from _oregon_finish import finish
REF='91000042'; AZ=329  # independent-review render3 azimuth: principal front elevation (front edge outward ~181deg)
# Gates, C. E. "Pop", House, Medford — bespoke manual sculpt, tranche21
# Evidence read/viewed: Sec7: 1920 Dutch Colonial 1.5st rectangular, steep gambrel wood shingle, front gambrel dormer/porch, shingle walls banded, full-width porch 4 pillars, rough brick chimney; photo gambrel/porch
b=B(REF,wall=(0.62, 0.55, 0.45),roof=(0.42, 0.36, 0.3),trim=(0.92, 0.9, 0.85),accent=(0.55, 0.3, 0.22))
EAVE=4.2; TOTAL=8.4; FLOORS=2; FRONT=5  # front edge outward azimuth ~181deg per nomination/photo
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)  # foundation plinth
gambrel_roof(b,EAVE,TOTAL)
openings(b,FRONT,FLOORS,EAVE,spacing=3.2,w=1.0,arch=False,storefront=False,win_h=1.55)
porch_front(b,FRONT,width_frac=0.95,depth=2.6,h=min(3.0,EAVE-0.4),cols=4)  # porch per Sec7/photo
chimneys(b,1,TOTAL+0.55)  # chim per Sec7/photo
gablet(b,FRONT,t=0.5,w=2.6,h0=EAVE-0.5,h=TOTAL-0.2)  # gablet per Sec7/photo
# Independent review fix: gambrel end filled render, walls same colour as roof and front porch/gambrel dormer invisible; wall shingles lightened vs roof, azimuth to south front elevation, porch deepened
finish(b,EAVE,TOTAL,['Sec7: 1920 Dutch Colonial 1.5st rectangular, steep gambrel wood shingle, front gambrel dormer/porch, shingle walls banded, full-width porch 4 pillars, rough brick chimney; photo gambrel/porch', 'Queue footprint 221m2 height 3.6479647159576416 score 70.5 front edge 5 (az 181)'],['Secondary elevations/additions simplified to footprint walls + principal roof mass; fine ornament (brackets, patterned shingles, signage) as bands/blocks, not literal','Render iteration in REVIEW'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form + Overture height check; see evidence')
