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
 {'gersId':'2e9c2db5-6831-4da3-8fef-45e698e7f423','version':1,
  'outline':[[-123.1058322,45.5179384],[-123.1058325,45.5180949],[-123.1060247,45.5180947],[-123.1060245,45.5180148],[-123.1059033,45.5180149],[-123.1059031,45.5179383],[-123.1058322,45.5179384]]},
]
footprints.use(FOOTPRINTS, name='Cornelius, Benjamin, Jr., House')
from _oregon_tranche1_helpers import *
from _t10_helpers import openings,porch_front,columns_front,pediment_front,tower_corner,chimneys,dormers_front,balconies_front,awning_front,bay_front,flat_roof2,front_edge
from _oregon_review_helpers import gablet,arch_front
from _t21_helpers import gambrel_roof,saltbox_roof,halftimber_front,mission_parapet,false_front,cupola_lookout,corner_turrets,water_tower,piazza,arched_porch,twin_gables,tile_fringe,solarium
from _oregon_finish import finish
REF='88001034'; AZ=150  # independent-review render3 azimuth: principal front elevation (front edge outward ~360deg)
# Cornelius, Benjamin, Jr., House, Forest Grove — bespoke manual sculpt, tranche21
# Evidence read/viewed: Sec7: c1873 Italianate/Gothic 2st rectangle + 1st L appendages, steep gable, veranda square columns entablature upper deck balustrade, polygonal bay ogee arches, hooded lintels; photo veranda/bay
b=B(REF,wall=(0.88, 0.85, 0.78),roof=(0.25, 0.23, 0.21),trim=(0.92, 0.9, 0.85),accent=(0.36, 0.26, 0.19))
EAVE=6.6; TOTAL=9.6; FLOORS=2; FRONT=1  # front edge outward azimuth ~360deg per nomination/photo
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)  # foundation plinth
b.gable_roof(EAVE,TOTAL,hip=False)
openings(b,FRONT,FLOORS,EAVE,spacing=3.2,w=1.0,arch=False,storefront=False,win_h=1.55)
porch_front(b,FRONT,width_frac=0.9,depth=2.5,h=min(3.0,EAVE-0.4),cols=4)  # porch per Sec7/photo
bay_front(b,FRONT,FLOORS,EAVE,side=0.72,size=2.7)  # bay per Sec7/photo
balconies_front(b,FRONT,max(FLOORS,2),EAVE,count=1)  # balcony per Sec7/photo
chimneys(b,1,TOTAL+0.55)  # chim per Sec7/photo
# Independent review fix: floating balcony slabs hid veranda/bay; balconies reduced to upper deck over veranda, bay enlarged, porch deepened
finish(b,EAVE,TOTAL,['Sec7: c1873 Italianate/Gothic 2st rectangle + 1st L appendages, steep gable, veranda square columns entablature upper deck balustrade, polygonal bay ogee arches, hooded lintels; photo veranda/bay', 'Queue footprint 180m2 height 9.7 score 68.8 front edge 1 (az 360)'],['Secondary elevations/additions simplified to footprint walls + principal roof mass; fine ornament (brackets, patterned shingles, signage) as bands/blocks, not literal','Render iteration in REVIEW'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form + Overture height check; see evidence')
