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
from footprint_builder import B,record
import footprints
FOOTPRINTS=[
 {'gersId':'6c7c8bb7-c66a-402e-8907-33ee0687c40e','version':1,
  'outline':[[-122.6619395,45.4337794],[-122.6619128,45.4338369],[-122.6620103,45.4338595],[-122.6620575,45.4337585],[-122.6620431,45.4337382],[-122.6622015,45.433682],[-122.6622094,45.4336931],[-122.6622329,45.4336984],[-122.6622591,45.4336891],[-122.6622656,45.433675],[-122.6623036,45.4336614],[-122.6622073,45.4335268],[-122.6621074,45.4335625],[-122.6621284,45.433592],[-122.6619657,45.4336497],[-122.6619851,45.4336767],[-122.6619274,45.4336973],[-122.6619735,45.4337617],[-122.6619627,45.4337847],[-122.6619395,45.4337794]]},
]
footprints.use(FOOTPRINTS, name='Corbett, Elliott R., House')
from _t10_helpers import *
from _oregon_finish import finish
REF='96001070'; AZ=0
# Bespoke manual sculpt tranche10 — evidence read/viewed below; form/features chosen for this building only.
# 2st Colonial Revival rambling 9551sf lap siding gabled asphalt,main facade >115ft N,central full-height bay entrance shed porch brick deck,Palladian window above,S 1st porch full length flat roof rect cols+balustrade,W gabled wing,NE servants wing,photo N+S facades tall brick chimneys
b=B(REF,wall=(0.9, 0.88, 0.82),roof=(0.34, 0.33, 0.34),trim=(0.93, 0.9, 0.84),accent=(0.25, 0.28, 0.3))
EAVE=6.6; TOTAL=10.4; FRONT=front_edge(b,AZ)
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)
b.gable_roof(EAVE,TOTAL,mat='roof')
openings(b,FRONT,2,EAVE,spacing=3.8,w=1.05,arch=False,storefront=False,win_h=1.5)
porch_front(b,FRONT,0.42,2.2,3.2,4)
bay_front(b,FRONT,2,EAVE,0.5,4.0)
chimneys(b,3,TOTAL)
dormers_front(b,FRONT,3,EAVE,TOTAL)
# Independent review (separate agent, did not sculpt): raised roof, larger central bay and entrance porch, taller chimneys
finish(b,EAVE,TOTAL,['2st Colonial Revival rambling 9551sf lap siding gabled asphalt,main facade >115ft N,central full-height bay entrance shed porch brick deck,Palladian window above,S 1st porch full length flat roof rect cols+balustrade,W gabled wing,NE servants wing,photo N+S facades tall brick chimneys','Queue Overture footprint/GERS roots model; front edge by nomination compass/photo azimuth 0'],['Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred', 'Colours from nomination materials; B&W photos do not document paint colour'],materials=None,held=False,held_reason=None,mismatch=None,az=(205-AZ)%360,height_note='Eave/total from nomination stories/form checked vs Overture height; see evidence')
