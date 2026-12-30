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
from footprint_builder import B,record,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'a7c3b2da-b78f-4a56-bca2-4baeed4b1142','version':2,
  'outline':[[-122.6949995,45.5144208],[-122.6951015,45.5144474],[-122.695137,45.5143807],[-122.6950286,45.5143524],[-122.6950327,45.5143448],[-122.6950124,45.5143395],[-122.6950005,45.5143619],[-122.695009,45.5143641],[-122.6949856,45.5144082],[-122.6949786,45.5144083],[-122.6949739,45.5144171],[-122.6949981,45.5144234],[-122.6949995,45.5144208]]},
]
footprints.use(FOOTPRINTS, name='Druhot, Alice, House')
from _oregon_tranche1_helpers import *
from _t10_helpers import openings,porch_front,columns_front,pediment_front,tower_corner,chimneys,dormers_front,balconies_front,awning_front,bay_front,flat_roof2,front_edge
from _oregon_review_helpers import gablet,arch_front
from _t21_helpers import gambrel_roof,saltbox_roof,halftimber_front,mission_parapet,false_front,cupola_lookout,corner_turrets,water_tower,piazza,arched_porch,twin_gables,tile_fringe,solarium
from _oregon_finish import finish
REF='88000079'; AZ=39  # independent-review render3 azimuth: principal front elevation (front edge outward ~111deg)
# Druhot, Alice, House, Portland — bespoke manual sculpt, tranche21
# Evidence read/viewed: Sec7: 1891 Italian Villa castellated 3st flat roof small square 30.75x23.75ft, 3 square corner turrets, shiplap, round-top sash, front/rear porches; photo arched windows/porch tower
b=B(REF,wall=(0.76, 0.68, 0.54),roof=(0.55, 0.53, 0.48),trim=(0.92, 0.9, 0.85),accent=(0.36, 0.26, 0.19))
EAVE=8.6; TOTAL=9.4; FLOORS=3; FRONT=7  # front edge outward azimuth ~111deg per nomination/photo
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)  # foundation plinth
flat_roof2(b,EAVE)
openings(b,FRONT,FLOORS,EAVE,spacing=3.2,w=1.0,arch=True,storefront=False,win_h=1.55)
corner_turrets(b,FRONT,EAVE+1.0)  # turrets per Sec7/photo
porch_front(b,FRONT,width_frac=0.55,depth=2.0,h=min(3.0,EAVE-0.4),cols=2)  # porch per Sec7/photo
# Independent review fix: square corner turrets and front porch were on far side in render2; azimuth corrected to east front, turrets raised above parapet
finish(b,EAVE,TOTAL,['Sec7: 1891 Italian Villa castellated 3st flat roof small square 30.75x23.75ft, 3 square corner turrets, shiplap, round-top sash, front/rear porches; photo arched windows/porch tower', 'Queue footprint 83m2 height 5.4634833335876465 score 69.1 front edge 7 (az 111)'],['Secondary elevations/additions simplified to footprint walls + principal roof mass; fine ornament (brackets, patterned shingles, signage) as bands/blocks, not literal','Render iteration in REVIEW'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form + Overture height check; see evidence')
