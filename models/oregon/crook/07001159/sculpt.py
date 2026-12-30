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
 {'gersId':'5b3335ca-719b-4e61-9f1a-48bdecdbfad3','version':2,
  'outline':[[-120.0015882,44.2269425],[-120.0015881,44.2270353],[-120.001629,44.2270353],[-120.001629,44.2270474],[-120.0016637,44.2270474],[-120.0016638,44.2270063],[-120.0017946,44.2270064],[-120.0017948,44.2269058],[-120.0016439,44.2269056],[-120.0016439,44.2269426],[-120.0015882,44.2269425]]},
]
footprints.use(FOOTPRINTS, name='Roba Ranch, The')
from _oregon_tranche1_helpers import *
from _t10_helpers import openings,porch_front,columns_front,pediment_front,tower_corner,chimneys,dormers_front,balconies_front,awning_front,bay_front,flat_roof2,front_edge
from _oregon_review_helpers import gablet,arch_front
from _t21_helpers import gambrel_roof,saltbox_roof,halftimber_front,mission_parapet,false_front,cupola_lookout,corner_turrets,water_tower,piazza,arched_porch,twin_gables,tile_fringe,solarium
from _oregon_finish import finish
REF='07001159'; AZ=330  # independent-review render3 azimuth: principal front elevation (front edge outward ~180deg)
# Roba Ranch, The, Paulina — bespoke manual sculpt, tranche21
# Evidence read/viewed: Sec7: 1910 ranch house 1.5st tuff stone Folk Victorian side-gable clipped ends, 6 gable dormers fishscale, full front porch + balcony, 2 brick chimneys, 1950s NE addition; photo stone dormers/balcony
b=B(REF,wall=(0.68, 0.62, 0.52),roof=(0.25, 0.23, 0.21),trim=(0.92, 0.9, 0.85),accent=(0.55, 0.3, 0.22))
EAVE=4.6; TOTAL=7.8; FLOORS=2; FRONT=7  # front edge outward azimuth ~180deg per nomination/photo
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)  # foundation plinth
b.gable_roof(EAVE,TOTAL,hip=False)
openings(b,FRONT,FLOORS,EAVE,spacing=3.2,w=1.0,arch=False,storefront=False,win_h=1.55)
porch_front(b,FRONT,width_frac=0.98,depth=2.6,h=min(3.0,EAVE-0.4),cols=6)  # porch per Sec7/photo
dormers_front(b,FRONT,3,EAVE,TOTAL)  # dormers per Sec7/photo
balconies_front(b,FRONT,max(FLOORS,2),EAVE,count=1)  # balcony per Sec7/photo
chimneys(b,2,TOTAL+0.55)  # chim per Sec7/photo
# Independent review fix: balconies floated as slabs and 3 front dormers/clipped gables were not reading; balconies reduced to single front balcony over porch, porch deepened, azimuth to front
finish(b,EAVE,TOTAL,['Sec7: 1910 ranch house 1.5st tuff stone Folk Victorian side-gable clipped ends, 6 gable dormers fishscale, full front porch + balcony, 2 brick chimneys, 1950s NE addition; photo stone dormers/balcony', 'Queue footprint 190m2 height 2.148557424545288 score 69.5 front edge 7 (az 180)'],['Secondary elevations/additions simplified to footprint walls + principal roof mass; fine ornament (brackets, patterned shingles, signage) as bands/blocks, not literal','Render iteration in REVIEW'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form + Overture height check; see evidence')
