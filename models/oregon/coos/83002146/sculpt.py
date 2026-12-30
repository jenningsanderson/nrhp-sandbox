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
 {'gersId':'a050078c-be02-4ee1-b45f-b1afd8a536a5','version':1,
  'outline':[[-124.2142577,43.3675729],[-124.2146478,43.3675742],[-124.2146495,43.367312],[-124.2142593,43.3673107],[-124.2142577,43.3675729]]},
]
footprints.use(FOOTPRINTS, name='Marshfield Elks Temple')
from _oregon_tranche1_helpers import *
from _t10_helpers import openings,porch_front,columns_front,pediment_front,tower_corner,chimneys,dormers_front,balconies_front,awning_front,bay_front,flat_roof2,front_edge
from _oregon_review_helpers import gablet,arch_front
from _t21_helpers import gambrel_roof,saltbox_roof,halftimber_front,mission_parapet,false_front,cupola_lookout,corner_turrets,water_tower,piazza,arched_porch,twin_gables,tile_fringe,solarium
from _oregon_finish import finish
REF='83002146'; AZ=240  # independent-review render3 azimuth: principal front elevation (front edge outward ~270deg)
# Marshfield Elks Temple, Coos Bay — bespoke manual sculpt, tranche21
# Evidence read/viewed: Sec7: 1919-20 Elks Temple 2st 100x100ft, commercial ground stucco columns plate glass, brick upper arched casements fanlights, belt course cornice, round-arch west portal; photo arched upper/storefront
b=B(REF,wall=(0.55, 0.3, 0.22),roof=(0.25, 0.23, 0.21),trim=(0.92, 0.9, 0.85),accent=(0.68, 0.62, 0.52))
EAVE=8.8; TOTAL=9.6; FLOORS=2; FRONT=1  # front edge outward azimuth ~270deg per nomination/photo
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)  # foundation plinth
flat_roof2(b,EAVE)
openings(b,FRONT,FLOORS,EAVE,spacing=6.0,w=1.0,arch=True,storefront=True,win_h=1.55)
band(b,EAVE*0.48,EAVE*0.48+0.35,'trim',0.13)  # belt per Sec7/photo
arch_front(b,FRONT,t=0.5,w=2.6,h0=0.2,h1=min(EAVE-0.3,4.6))  # arch per Sec7/photo
# Independent review fix: ground floor read as small arched windows instead of plate-glass commercial fronts between stucco columns, round-arch west portal invisible; openings spacing widened for storefront bays, azimuth to west/south corner
finish(b,EAVE,TOTAL,['Sec7: 1919-20 Elks Temple 2st 100x100ft, commercial ground stucco columns plate glass, brick upper arched casements fanlights, belt course cornice, round-arch west portal; photo arched upper/storefront', 'Queue footprint 921m2 height None score 68.0 front edge 1 (az 270)'],['Secondary elevations/additions simplified to footprint walls + principal roof mass; fine ornament (brackets, patterned shingles, signage) as bands/blocks, not literal','Render iteration in REVIEW'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form + Overture height check; see evidence')
