#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 78002297 Adolph, Samuel, House, Salem -- MANUAL bespoke sculpt, Oregon tranche19.
# Evidence read/viewed: 2st Italian Bracketed T-plan gable south front 3-bay projecting block, clapboard segmental-arch sash hooded lintels, round-arch attic window front gable, bracketed cornice; photo south face
# Footprint-rooted on Overture GERS f9eb3850-d2c7-4805-8047-360ab5252560 (queue area 162 m2, height 7.041380882263184, floors None, score 74.0).
import sys,math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B,record,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'f9eb3850-d2c7-4805-8047-360ab5252560','version':2,
  'outline':[[-123.0103458,44.93297],[-123.01037,44.9329189],[-123.0103058,44.9329037],[-123.010318,44.932878],[-123.0102054,44.9328513],[-123.0101527,44.9329628],[-123.0102869,44.9329947],[-123.0103034,44.9329599],[-123.0103458,44.93297]]},
]
footprints.use(FOOTPRINTS, name='Adolph, Samuel, House')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF='78002297'; AZ=180; EAVE=6.8; TOTAL=9.8; FRONT=3
b=B(REF,wall=(0.87, 0.84, 0.77),roof=(0.35, 0.33, 0.31),trim=(0.93, 0.91, 0.86),accent=(0.25, 0.28, 0.3)); b.colors['brick']=(0.55,0.32,0.26)
b.walls(EAVE,mat='wall')
bcx=2.47; bcy=-1.26; EDGE_DIR=[0.949,-0.316]; NORM=[-0.316,-0.949]
b.gable_roof(EAVE,TOTAL,axis=NORM)
panels(b,0,2,0.9,2.8,w=0.95,arch=True,door_at=None)  # edge 0 L=6.0m floor0
panels(b,0,2,4.0,5.9,w=0.95,arch=True,door_at=None)  # edge 0 L=6.0m floor1
panels(b,1,2,0.9,2.8,w=0.95,arch=True,door_at=None)  # edge 1 L=5.3m floor0
panels(b,1,2,4.0,5.9,w=0.95,arch=True,door_at=None)  # edge 1 L=5.3m floor1
panels(b,2,1,0.9,2.8,w=0.95,arch=True,door_at=None)  # edge 2 L=3.0m floor0
panels(b,2,1,4.0,5.9,w=0.95,arch=True,door_at=None)  # edge 2 L=3.0m floor1
panels(b,3,3,0.9,2.8,w=0.95,arch=True,door_at=1)  # edge 3 L=9.4m floor0
panels(b,3,3,4.0,5.9,w=0.95,arch=True,door_at=None)  # edge 3 L=9.4m floor1
panels(b,4,5,0.9,2.8,w=0.95,arch=True,door_at=None)  # edge 4 L=13.0m floor0
panels(b,4,5,4.0,5.9,w=0.95,arch=True,door_at=None)  # edge 4 L=13.0m floor1
panels(b,5,4,0.9,2.8,w=0.95,arch=True,door_at=None)  # edge 5 L=11.1m floor0
panels(b,5,4,4.0,5.9,w=0.95,arch=True,door_at=None)  # edge 5 L=11.1m floor1
panels(b,6,2,0.9,2.8,w=0.95,arch=True,door_at=None)  # edge 6 L=4.1m floor0
panels(b,6,2,4.0,5.9,w=0.95,arch=True,door_at=None)  # edge 6 L=4.1m floor1
panels(b,7,1,0.9,2.8,w=0.95,arch=True,door_at=None)  # edge 7 L=3.5m floor0
panels(b,7,1,4.0,5.9,w=0.95,arch=True,door_at=None)  # edge 7 L=3.5m floor1
b.porch(FRONT,width_frac=0.4,h=2.9,depth=1.9)
b.chimney(1.94,-0.76,TOTAL+0.75)
# render1 fix: render1: south 3-bay front sparse; bay spacing tightened to segmental-arch rhythm

# Independent review fix: south projecting gable block, round-arch attic window and wrap veranda missing; front gablet with arch, columned veranda and bracketed cornice band added
from _oregon_review_helpers import porch_cols,bay,turret,arch_front,belvedere,monitor,chimney_at,gablet,band2,cap
_a,_c=b.edges()[FRONT]; _n,_L=b.outward(_a,_c); _yaw=math.atan2(_c[1]-_a[1],_c[0]-_a[0]); _mid=[(_a[0]+_c[0])/2,(_a[1]+_c[1])/2]
gablet(b,FRONT,t=0.5,w=4.4,h0=EAVE-1.8,h=TOTAL+0.4); arch_front(b,FRONT,t=0.5,w=1.6,h0=EAVE-0.6,h1=TOTAL-0.7)
porch_cols(b,FRONT,width_frac=0.85,h=2.9,depth=2.0,ncols=6)
band2(b,EAVE-0.5,EAVE-0.1,'trim',0.24)
chimney_at(b,b.cx+(1.94),b.cy+(-0.76),TOTAL+1.25,mat='brick',s=1.0)
finish(b,EAVE,TOTAL,['2st Italian Bracketed T-plan gable south front 3-bay projecting block, clapboard segmental-arch sash hooded lintels, round-arch attic window front gable, bracketed cornice; photo south face','Queue footprint 162m2 height 7.041380882263184 floors None score 74.0 front edge 3'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain','Render iteration in REVIEW','Colours inferred where nomination photos are B&W'],materials=None,held=False,held_reason=None,mismatch=None,az=35,height_note='Eave/total from nomination stories/form + photo, checked vs Overture height')
