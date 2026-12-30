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
 {'gersId':'86d22e9e-f380-45ee-bfe9-63d4916fedb9','version':2,
  'outline':[[-118.5634149,45.7664952],[-118.5636119,45.7664974],[-118.563614,45.766408],[-118.5632939,45.7664043],[-118.5632906,45.7665481],[-118.5634137,45.7665495],[-118.5634149,45.7664952]]},
]
footprints.use(FOOTPRINTS, name='Reese and Redman General Merchandise Store')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
from _oregon_review_helpers import *
REF='94000811'; AZ=175
# Reese and Redman General Merchandise Store, Adams — bespoke manual sculpt, tranche17
# Evidence read/viewed: Italianate brick store 1885, rectangular 33ft Main x84ft Center, locally kilned brick foundation, front long narrow windows central door metal lintels/sills iron shutters, tin overhang/awnings, parapet arched crest sign band (photo), 2nd floor rooms. Photos front brick parapet storefront awning
b=B(REF,wall=(0.58, 0.38, 0.3),roof=(0.38, 0.36, 0.34),trim=(0.82, 0.74, 0.64),accent=(0.25, 0.3, 0.28))
EAVE=7.8; TOTAL=8.6; FRONT=0  # front edge outward normal [0.02, 1.0], L=15.3m
b.walls(EAVE,mat='wall')
b.flat_roof(EAVE)
panels(b,0,3,0.35,2.90,w=2.60,arch=False,door_at=1)  # edge 0 L=15.3m floor0
panels(b,0,3,4.75,6.75,w=1.00,arch=False,door_at=None)  # edge 0 L=15.3m floor1
panels(b,1,2,0.85,2.85,w=1.00,arch=False,door_at=None)  # edge 1 L=9.9m floor0
panels(b,1,2,4.75,6.75,w=1.00,arch=False,door_at=None)  # edge 1 L=9.9m floor1
panels(b,2,6,0.85,2.85,w=1.00,arch=False,door_at=None)  # edge 2 L=24.9m floor0
panels(b,2,6,4.75,6.75,w=1.00,arch=False,door_at=None)  # edge 2 L=24.9m floor1
panels(b,3,4,0.85,2.85,w=1.00,arch=False,door_at=None)  # edge 3 L=15.9m floor0
panels(b,3,4,4.75,6.75,w=1.00,arch=False,door_at=None)  # edge 3 L=15.9m floor1
panels(b,4,2,0.85,2.85,w=1.00,arch=False,door_at=None)  # edge 4 L=9.6m floor0
panels(b,4,2,4.75,6.75,w=1.00,arch=False,door_at=None)  # edge 4 L=9.6m floor1
panels(b,5,1,0.85,2.85,w=1.00,arch=False,door_at=None)  # edge 5 L=6.0m floor0
panels(b,5,1,4.75,6.75,w=1.00,arch=False,door_at=None)  # edge 5 L=6.0m floor1
band(b,3.9,4.2,'trim',0.14); band(b,EAVE-0.6,EAVE+0.35,'trim',0.18)  # sign band + parapet cornice
b.porch(FRONT,width_frac=0.85,h=3.4,depth=1.8)  # tin overhang/awning approx
# Independent review fix (tranche17): arched parapet crest/sign band and storefront were a flat slab; added crest, three storefront arches and awning columns (footprint includes attached 20x30ft garage).
a,c=b.edges()[FRONT]; n,L=b.outward(a,c); b.box('trim',(a[0]+c[0])/2+n[0]*0.18,(a[1]+c[1])/2+n[1]*0.18,EAVE+0.3,EAVE+1.25,3.4,0.4,yaw=math.atan2(c[1]-a[1],c[0]-a[0])); arch_front(b,FRONT,t=0.25,w=2.2,h0=0.2,h1=3.6); arch_front(b,FRONT,t=0.5,w=2.2,h0=0.2,h1=3.6); arch_front(b,FRONT,t=0.75,w=2.2,h0=0.2,h1=3.6); cap(b,EAVE-0.1)
finish(b,EAVE,TOTAL,['Italianate brick store 1885, rectangular 33ft Main x84ft Center, locally kilned brick foundation, front long narrow windows central door metal lintels/sills iron shutters, tin overhang/awnings, parapet arched crest sign band (photo), 2nd floor rooms. Photos front brick parapet storefront awning', 'Queue footprint 306m2 height 4.523860931396484 floors None score 76.8 front edge 0 extents 24.9x15.9m'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Nomination stories/form checked vs Overture height; see evidence')
