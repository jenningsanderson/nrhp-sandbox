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
 {'gersId':'7ecadc61-12f3-4134-8cc5-03637911bfa6','version':2,
  'outline':[[-123.01204,44.7174236],[-123.0121714,44.7174235],[-123.0121714,44.7173587],[-123.0121246,44.7173587],[-123.0121246,44.7173729],[-123.0118001,44.717373],[-123.0118001,44.7174351],[-123.0118511,44.7174351],[-123.0118511,44.7174732],[-123.0119852,44.7174731],[-123.0119852,44.7174522],[-123.01204,44.7174522],[-123.01204,44.7174236]]},
]
footprints.use(FOOTPRINTS, name='Witten, T.M., and Emma, Drug Store--House')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF='99001002'; AZ=30
# Witten, T.M., and Emma, Drug Store--House, Jefferson — bespoke manual sculpt, tranche9
# Evidence read/viewed: Nomination: Western Falsefront/Italianate wood store shiplap, false front overhanging bracketed cornice, 2/2 storefront windows bulkheads, setback bungalow residence front porch paired sash gabled dormer; photos front east store+house
b=B(REF,wall=(0.84, 0.82, 0.76),roof=(0.38, 0.36, 0.34),trim=(0.94, 0.92, 0.88),accent=(0.25, 0.3, 0.28))
EAVE=4.3; TOTAL=7.4; FRONT=4
b.walls(EAVE,mat='wall')
bcx=(min(p[0] for p in b.pts)+max(p[0] for p in b.pts))/2; bcy=(min(p[1] for p in b.pts)+max(p[1] for p in b.pts))/2
gable_prism(b,bcx,bcy,26,11,EAVE,TOTAL,axis='x',over=0.35,yaw=0)
panels(b,0,3,0.8,3.2,w=1.5,arch=False,door_at=None)  # edge 0 L=10.4m floor0
panels(b,1,2,0.8,3.2,w=1.5,arch=False,door_at=None)  # edge 1 L=7.2m floor0
panels(b,2,1,0.8,3.2,w=1.5,arch=False,door_at=None)  # edge 2 L=3.7m floor0
panels(b,4,7,0.8,3.2,w=1.5,arch=False,door_at=3)  # edge 4 L=25.7m floor0
panels(b,5,2,0.8,3.2,w=1.5,arch=False,door_at=None)  # edge 5 L=6.9m floor0
panels(b,6,1,0.8,3.2,w=1.5,arch=False,door_at=None)  # edge 6 L=4.0m floor0
panels(b,7,1,0.8,3.2,w=1.5,arch=False,door_at=None)  # edge 7 L=4.2m floor0
panels(b,8,3,0.8,3.2,w=1.5,arch=False,door_at=None)  # edge 8 L=10.6m floor0
panels(b,10,1,0.8,3.2,w=1.5,arch=False,door_at=None)  # edge 10 L=4.3m floor0
panels(b,11,1,0.8,3.2,w=1.5,arch=False,door_at=None)  # edge 11 L=3.2m floor0
b.box('wall',bcx-11.5,bcy-5.4,3.4,6.6,6.2,0.4)
b.box('trim',bcx-11.5,bcy-5.4,6.6,6.95,6.8,0.55)
b.porch(FRONT,width_frac=0.34,h=3.3,depth=1.9)
dormer(b,bcx+6,bcy-3.8,4.8,w=1.7,d=1.3,h=1.5,yaw=0)
finish(b,EAVE,TOTAL,['Nomination: Western Falsefront/Italianate wood store shiplap, false front overhanging bracketed cornice, 2/2 storefront windows bulkheads, setback bungalow residence front porch paired sash gabled dormer; photos front east store+house', 'Queue footprint 249m2 height 3.8024113178253174 floors None score 100.0 front edge 4'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Overture height adopted/checked vs nomination stories; see evidence')
