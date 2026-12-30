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
 {'gersId':'855733ac-9fa8-4fa4-9d49-ae25fe7664a2','version':2,
  'outline':[[-123.2759793,44.4551638],[-123.2759785,44.4551728],[-123.2760564,44.455176],[-123.2760571,44.4551672],[-123.2760935,44.4551687],[-123.276097,44.455126],[-123.2761353,44.4551276],[-123.2761401,44.455068],[-123.2760889,44.4550659],[-123.2760897,44.4550566],[-123.2759862,44.4550523],[-123.2759856,44.4550599],[-123.2759372,44.4550579],[-123.275938,44.4550481],[-123.2758149,44.455043],[-123.2758057,44.4551561],[-123.2758239,44.4551568],[-123.2758234,44.4551638],[-123.2758975,44.4551669],[-123.275898,44.4551605],[-123.2759793,44.4551638]]},
]
footprints.use(FOOTPRINTS, name='Willamette Community and Grange Hall')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF='09000359'; AZ=117
# Willamette Community and Grange Hall, Corvallis — bespoke manual sculpt, tranche9
# Evidence read/viewed: Nomination: 2st Georgian Revival rectangular 66x36ft wood lap siding, shallow hip roof, projecting gabled bays N/S, east double-door flat porch square posts, beltcourse/frieze/watertable, brick chimneys; embedded photos in Text (Photos PDF not digitized) ext/interior viewed
b=B(REF,wall=(0.82, 0.8, 0.74),roof=(0.38, 0.36, 0.34),trim=(0.92, 0.9, 0.85),accent=(0.25, 0.3, 0.28))
EAVE=6.4; TOTAL=8.4; FRONT=14
b.walls(EAVE,mat='wall')
bcx=(min(p[0] for p in b.pts)+max(p[0] for p in b.pts))/2; bcy=(min(p[1] for p in b.pts)+max(p[1] for p in b.pts))/2
b.gable_roof(EAVE,TOTAL,hip=True)
panels(b,1,2,1,2.9,w=1.0,arch=False,door_at=None)  # edge 1 L=6.2m floor0
panels(b,1,2,4.1,6.0,w=1.0,arch=False,door_at=None)  # edge 1 L=6.2m floor1
panels(b,3,1,1,2.9,w=1.0,arch=False,door_at=None)  # edge 3 L=2.9m floor0
panels(b,3,1,4.1,6.0,w=1.0,arch=False,door_at=None)  # edge 3 L=2.9m floor1
panels(b,4,1,1,2.9,w=1.0,arch=False,door_at=None)  # edge 4 L=4.7m floor0
panels(b,4,1,4.1,6.0,w=1.0,arch=False,door_at=None)  # edge 4 L=4.7m floor1
panels(b,5,1,1,2.9,w=1.0,arch=False,door_at=None)  # edge 5 L=3.0m floor0
panels(b,5,1,4.1,6.0,w=1.0,arch=False,door_at=None)  # edge 5 L=3.0m floor1
panels(b,6,2,1,2.9,w=1.0,arch=False,door_at=None)  # edge 6 L=6.6m floor0
panels(b,6,2,4.1,6.0,w=1.0,arch=False,door_at=None)  # edge 6 L=6.6m floor1
panels(b,7,1,1,2.9,w=1.0,arch=False,door_at=None)  # edge 7 L=4.1m floor0
panels(b,7,1,4.1,6.0,w=1.0,arch=False,door_at=None)  # edge 7 L=4.1m floor1
panels(b,9,2,1,2.9,w=1.0,arch=False,door_at=None)  # edge 9 L=8.2m floor0
panels(b,9,2,4.1,6.0,w=1.0,arch=False,door_at=None)  # edge 9 L=8.2m floor1
panels(b,11,1,1,2.9,w=1.0,arch=False,door_at=None)  # edge 11 L=3.9m floor0
panels(b,11,1,4.1,6.0,w=1.0,arch=False,door_at=None)  # edge 11 L=3.9m floor1
panels(b,13,3,1,2.9,w=1.0,arch=False,door_at=None)  # edge 13 L=9.8m floor0
panels(b,13,3,4.1,6.0,w=1.0,arch=False,door_at=None)  # edge 13 L=9.8m floor1
panels(b,14,3,1,2.9,w=1.0,arch=False,door_at=1)  # edge 14 L=12.5m floor0
panels(b,14,3,4.1,6.0,w=1.0,arch=False,door_at=None)  # edge 14 L=12.5m floor1
panels(b,17,2,1,2.9,w=1.0,arch=False,door_at=None)  # edge 17 L=5.9m floor0
panels(b,17,2,4.1,6.0,w=1.0,arch=False,door_at=None)  # edge 17 L=5.9m floor1
panels(b,19,2,1,2.9,w=1.0,arch=False,door_at=None)  # edge 19 L=6.5m floor0
panels(b,19,2,4.1,6.0,w=1.0,arch=False,door_at=None)  # edge 19 L=6.5m floor1
band(b,3.3,3.65,'trim',0.14); band(b,6.1,6.5,'trim',0.18)
b.porch(FRONT,width_frac=0.34,h=3.4,depth=1.8)
b.chimney(8,3,9.0); b.chimney(-11,0,8.6)
# Independent review fix: shallow hip roof + projecting gabled bays (embedded photos re-viewed) were a slab with four stray gablets; main hip rebuilt footprint-following.
finish(b,EAVE,TOTAL,['Nomination: 2st Georgian Revival rectangular 66x36ft wood lap siding, shallow hip roof, projecting gabled bays N/S, east double-door flat porch square posts, beltcourse/frieze/watertable, brick chimneys; embedded photos in Text (Photos PDF not digitized) ext/interior viewed', 'Queue footprint 313m2 height 5.41288948059082 floors None score 140.0 front edge 14'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Overture height adopted/checked vs nomination stories; see evidence')
