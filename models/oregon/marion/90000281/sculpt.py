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
REF='90000281'; AZ=149  # independent-review render3 azimuth: principal front elevation (front edge outward ~1deg)
# Cusick, Dr. William A., House, Salem — bespoke manual sculpt, tranche21
# Evidence read/viewed: Sec7: Colonial Revival 3st square plan hip roof 5 pedimented dormers, flat balustraded peak, verandas E+S Doric piers concrete veranda 3 sides, lapped cedar; photo curved veranda/hip dormers
b=B(REF,wall=(0.88, 0.85, 0.78),roof=(0.25, 0.23, 0.21),trim=(0.92, 0.9, 0.85),accent=(0.36, 0.26, 0.19))
EAVE=9.2; TOTAL=12.4; FLOORS=3; FRONT=7  # front edge outward azimuth ~1deg per nomination/photo
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)  # foundation plinth
b.gable_roof(EAVE,TOTAL,hip=True)
openings(b,FRONT,FLOORS,EAVE,spacing=3.2,w=1.0,arch=False,storefront=False,win_h=1.55)
porch_front(b,FRONT,width_frac=0.98,depth=2.8,h=min(3.0,EAVE-0.4),cols=6)  # porch per Sec7/photo
dormers_front(b,FRONT,1,EAVE,TOTAL)  # dormers per Sec7/photo
bay_front(b,FRONT,FLOORS,EAVE,side=0.72,size=2.7)  # bay per Sec7/photo
# Independent review fix: duplicate porch+full-height columns made veranda read as colonnade and 3 dormers crowded front slope; removed duplicate columns_front (veranda piers are porch), dormers corrected to one pedimented dormer per slope on front
finish(b,EAVE,TOTAL,['Sec7: Colonial Revival 3st square plan hip roof 5 pedimented dormers, flat balustraded peak, verandas E+S Doric piers concrete veranda 3 sides, lapped cedar; photo curved veranda/hip dormers', 'Queue footprint 342m2 height None score 70.0 front edge 7 (az 1)'],['Secondary elevations/additions simplified to footprint walls + principal roof mass; fine ornament (brackets, patterned shingles, signage) as bands/blocks, not literal','Render iteration in REVIEW'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form + Overture height check; see evidence')
