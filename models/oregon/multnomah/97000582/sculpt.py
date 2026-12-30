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
 {'gersId':'46727f61-8516-4f2e-9533-77ee504a60e4','version':1,
  'outline':[[-122.6468002,45.5417837],[-122.6467535,45.5417835],[-122.6467536,45.5417636],[-122.6465753,45.5417628],[-122.6465752,45.541778],[-122.646523,45.5417778],[-122.6465225,45.5418356],[-122.6465692,45.5418358],[-122.6465689,45.5418775],[-122.646753,45.5418784],[-122.6467534,45.5418328],[-122.6467998,45.5418331],[-122.6468002,45.5417837]]},
]
footprints.use(FOOTPRINTS, name='Barnhart--Wright House')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
from _oregon_review_helpers import *
REF='97000582'; AZ=170
# Barnhart--Wright House, Portland — bespoke manual sculpt, tranche17
# Evidence read/viewed: English Arts/Crafts Prairie 1913-14 Bowman, 2.5st main 36x42ft stucco, truncated hip wide eaves asbestos shingles central front shed dormer, north front Knott, shed attachments E/W open porch east breakfast west, central recessed porch classical columns relieving arch loggia enclosed mullioned half-timber spandrel, formal 2/3-part double-hung high upper band. Photos north facade hip/shed dormer/arch porch/loggia
b=B(REF,wall=(0.82, 0.76, 0.66),roof=(0.4, 0.37, 0.33),trim=(0.93, 0.89, 0.8),accent=(0.38, 0.3, 0.24))
EAVE=7.0; TOTAL=10.0; FRONT=8  # front edge outward normal [0.01, 1.0], L=14.4m
b.walls(EAVE,mat='wall')
hip_prism(b,0.91,1.20,18.16,10.66,EAVE,TOTAL,over=0.4,yaw=3.135,ridge_frac=0.45)
panels(b,0,1,0.85,2.45,w=1.00,arch=False,door_at=None)  # edge 0 L=3.6m floor0
panels(b,0,1,4.35,5.95,w=1.00,arch=False,door_at=None)  # edge 0 L=3.6m floor1
panels(b,2,4,0.85,2.45,w=1.00,arch=False,door_at=None)  # edge 2 L=13.9m floor0
panels(b,2,4,4.35,5.95,w=1.00,arch=False,door_at=None)  # edge 2 L=13.9m floor1
panels(b,4,1,0.85,2.45,w=1.00,arch=False,door_at=None)  # edge 4 L=4.1m floor0
panels(b,4,1,4.35,5.95,w=1.00,arch=False,door_at=None)  # edge 4 L=4.1m floor1
panels(b,5,2,0.85,2.45,w=1.00,arch=False,door_at=None)  # edge 5 L=6.4m floor0
panels(b,5,2,4.35,5.95,w=1.00,arch=False,door_at=None)  # edge 5 L=6.4m floor1
panels(b,6,1,0.85,2.45,w=1.00,arch=False,door_at=None)  # edge 6 L=3.6m floor0
panels(b,6,1,4.35,5.95,w=1.00,arch=False,door_at=None)  # edge 6 L=3.6m floor1
panels(b,7,1,0.85,2.45,w=1.00,arch=False,door_at=None)  # edge 7 L=4.6m floor0
panels(b,7,1,4.35,5.95,w=1.00,arch=False,door_at=None)  # edge 7 L=4.6m floor1
panels(b,8,5,0.85,2.45,w=1.00,arch=False,door_at=2)  # edge 8 L=14.4m floor0
panels(b,8,5,4.35,5.95,w=1.00,arch=False,door_at=None)  # edge 8 L=14.4m floor1
panels(b,9,1,0.85,2.45,w=1.00,arch=False,door_at=None)  # edge 9 L=5.0m floor0
panels(b,9,1,4.35,5.95,w=1.00,arch=False,door_at=None)  # edge 9 L=5.0m floor1
panels(b,10,1,0.85,2.45,w=1.00,arch=False,door_at=None)  # edge 10 L=3.6m floor0
panels(b,10,1,4.35,5.95,w=1.00,arch=False,door_at=None)  # edge 10 L=3.6m floor1
panels(b,11,2,0.85,2.45,w=1.00,arch=False,door_at=None)  # edge 11 L=5.5m floor0
panels(b,11,2,4.35,5.95,w=1.00,arch=False,door_at=None)  # edge 11 L=5.5m floor1
band(b,3.55,3.95,'accent',0.10)  # half-timber loggia spandrel
b.porch(FRONT,width_frac=0.30,h=3.6,depth=1.8)  # recessed central porch columns/arch approx
dormer(b,b.cx,b.cy+5.2,8.1,w=3.4,d=1.7,h=1.5,yaw=0)  # central front shed dormer reseated
b.chimney(-3,-2,10.8)
# Independent review fix (tranche17): central recessed porch with relieving arch and loggia above was a slab; added arch front, columns and loggia bay.
arch_front(b,FRONT,t=0.5,w=3.6,h0=0.2,h1=6.8); porch_cols(b,FRONT,width_frac=0.3,h=3.6,depth=1.8,ncols=3); bay(b,FRONT,t=0.5,w=3.4,depth=0.7,h0=3.9,h1=6.8)
finish(b,EAVE,TOTAL,['English Arts/Crafts Prairie 1913-14 Bowman, 2.5st main 36x42ft stucco, truncated hip wide eaves asbestos shingles central front shed dormer, north front Knott, shed attachments E/W open porch east breakfast west, central recessed porch classical columns relieving arch loggia enclosed mullioned half-timber spandrel, formal 2/3-part double-hung high upper band. Photos north facade hip/shed dormer/arch porch/loggia', 'Queue footprint Nonem2 height None floors 2 score 76.4 front edge 8 extents 21.6x12.7m'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Nomination stories/form checked vs Overture height; see evidence')
