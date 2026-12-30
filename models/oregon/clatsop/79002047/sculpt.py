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
 {'gersId':'5aa56e3b-2687-4726-b83f-b8b19641190e','version':1,
  'outline':[[-123.8022893,46.192798],[-123.8023855,46.1927964],[-123.802384,46.1927533],[-123.8024543,46.1927522],[-123.8024501,46.1926316],[-123.8022742,46.1926346],[-123.802276,46.1926864],[-123.8022018,46.1926876],[-123.8022038,46.1927436],[-123.8022874,46.1927422],[-123.8022893,46.192798]]},
]
footprints.use(FOOTPRINTS, name='Young, Benjamin, House and Carriage House')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF='79002047'; AZ=31
# Young, Benjamin, House and Carriage House, Astoria — bespoke manual sculpt, tranche9
# Evidence read/viewed: Nomination: 3st Queen Anne frame 40x60ft central hip + gable sections, domed turret SW polygonal bay, Eastlake front porch, imbricated shingle gables bullseye window, Stick panels belt/frieze, carriage house separate; photos historic west+south, south porch/turret
b=B(REF,wall=(0.68, 0.62, 0.54),roof=(0.34, 0.32, 0.3),trim=(0.92, 0.9, 0.85),accent=(0.25, 0.3, 0.28))
EAVE=9.4; TOTAL=13.4; FRONT=4
b.walls(EAVE,mat='wall')
bcx=(min(p[0] for p in b.pts)+max(p[0] for p in b.pts))/2; bcy=(min(p[1] for p in b.pts)+max(p[1] for p in b.pts))/2
b.gable_roof(EAVE,TOTAL,hip=True)
panels(b,0,2,1.2,3.4,w=1.1,arch=False,door_at=None)  # edge 0 L=7.4m floor0
panels(b,0,2,5.0,7.4,w=1.1,arch=False,door_at=None)  # edge 0 L=7.4m floor1
panels(b,0,2,8.2,9.2,w=0.9,arch=False,door_at=None)  # edge 0 L=7.4m floor2
panels(b,1,1,1.2,3.4,w=1.1,arch=False,door_at=None)  # edge 1 L=4.8m floor0
panels(b,1,1,5.0,7.4,w=1.1,arch=False,door_at=None)  # edge 1 L=4.8m floor1
panels(b,1,1,8.2,9.2,w=0.9,arch=False,door_at=None)  # edge 1 L=4.8m floor2
panels(b,2,2,1.2,3.4,w=1.1,arch=False,door_at=None)  # edge 2 L=5.4m floor0
panels(b,2,2,5.0,7.4,w=1.1,arch=False,door_at=None)  # edge 2 L=5.4m floor1
panels(b,2,2,8.2,9.2,w=0.9,arch=False,door_at=None)  # edge 2 L=5.4m floor2
panels(b,3,4,1.2,3.4,w=1.1,arch=False,door_at=None)  # edge 3 L=13.3m floor0
panels(b,3,4,5.0,7.4,w=1.1,arch=False,door_at=None)  # edge 3 L=13.3m floor1
panels(b,3,4,8.2,9.2,w=0.9,arch=False,door_at=None)  # edge 3 L=13.3m floor2
panels(b,4,4,1.2,3.4,w=1.1,arch=False,door_at=2)  # edge 4 L=13.6m floor0
panels(b,4,4,5.0,7.4,w=1.1,arch=False,door_at=None)  # edge 4 L=13.6m floor1
panels(b,4,4,8.2,9.2,w=0.9,arch=False,door_at=None)  # edge 4 L=13.6m floor2
panels(b,5,2,1.2,3.4,w=1.1,arch=False,door_at=None)  # edge 5 L=5.7m floor0
panels(b,5,2,5.0,7.4,w=1.1,arch=False,door_at=None)  # edge 5 L=5.7m floor1
panels(b,5,2,8.2,9.2,w=0.9,arch=False,door_at=None)  # edge 5 L=5.7m floor2
panels(b,6,2,1.2,3.4,w=1.1,arch=False,door_at=None)  # edge 6 L=5.7m floor0
panels(b,6,2,5.0,7.4,w=1.1,arch=False,door_at=None)  # edge 6 L=5.7m floor1
panels(b,6,2,8.2,9.2,w=0.9,arch=False,door_at=None)  # edge 6 L=5.7m floor2
panels(b,7,2,1.2,3.4,w=1.1,arch=False,door_at=None)  # edge 7 L=6.2m floor0
panels(b,7,2,5.0,7.4,w=1.1,arch=False,door_at=None)  # edge 7 L=6.2m floor1
panels(b,7,2,8.2,9.2,w=0.9,arch=False,door_at=None)  # edge 7 L=6.2m floor2
panels(b,8,2,1.2,3.4,w=1.1,arch=False,door_at=None)  # edge 8 L=6.4m floor0
panels(b,8,2,5.0,7.4,w=1.1,arch=False,door_at=None)  # edge 8 L=6.4m floor1
panels(b,8,2,8.2,9.2,w=0.9,arch=False,door_at=None)  # edge 8 L=6.4m floor2
panels(b,9,2,1.2,3.4,w=1.1,arch=False,door_at=None)  # edge 9 L=6.2m floor0
panels(b,9,2,5.0,7.4,w=1.1,arch=False,door_at=None)  # edge 9 L=6.2m floor1
panels(b,9,2,8.2,9.2,w=0.9,arch=False,door_at=None)  # edge 9 L=6.2m floor2
prism(b,bcx-7.6,bcy-7.4,2.3,0,11.0,mat='wall',n=8); cone(b,bcx-7.6,bcy-7.4,2.8,11.0,13.4,mat='roof',n=8)
band(b,4.35,4.7,'trim',0.16); band(b,7.9,8.25,'trim',0.18)
b.porch(FRONT,width_frac=0.8,h=4.3,depth=2.2)
for dx in (-5,5): gable_prism(b,bcx+dx,bcy-5.8,5,4.4,7.6,11.6,axis='y',over=0.3)
# Independent review fix: central hip slab overshot the Queen Anne block and the domed turret cone rose to 15 m against a 13.4 m total; hip rebuilt footprint-following, turret cap seated at TOTAL.
finish(b,EAVE,TOTAL,['Nomination: 3st Queen Anne frame 40x60ft central hip + gable sections, domed turret SW polygonal bay, Eastlake front porch, imbricated shingle gables bullseye window, Stick panels belt/frieze, carriage house separate; photos historic west+south, south porch/turret', 'Queue footprint 252m2 height None floors None score 103.5 front edge 4'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Overture height adopted/checked vs nomination stories; see evidence')
