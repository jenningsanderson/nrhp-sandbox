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
 {'gersId':'07899b04-5271-4f15-83d7-1b2187bbacf7','version':1,
  'outline':[[-123.0396089,44.9400417],[-123.0397043,44.9400655],[-123.0398813,44.9397112],[-123.0397859,44.9396873],[-123.0396089,44.9400417]]},
]
footprints.use(FOOTPRINTS, name='Gill, J. K., Building')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
from _oregon_review_helpers import *
REF='80003351'; AZ=170
# Gill, J. K., Building, Salem — bespoke manual sculpt, tranche17
# Evidence read/viewed: Italianate 1868, 2st brick 24x80ft, north facade 3 bays tripartite arcade cast-iron columns ground shops, elongated 2nd sash hooded corbelled lintels, belt course brick panels corbelled parapet crest (removed, bracket cornice added), painted face brick, rear addition. Photos north arcade/3 windows, historic books sign
b=B(REF,wall=(0.66, 0.48, 0.38),roof=(0.36, 0.34, 0.32),trim=(0.85, 0.78, 0.68),accent=(0.25, 0.3, 0.28))
EAVE=7.6; TOTAL=8.2; FRONT=0  # front edge outward normal [0.33, 0.94], L=8.0m
b.walls(EAVE,mat='wall')
b.flat_roof(EAVE)
panels(b,0,3,0.35,2.90,w=1.91,arch=True,door_at=1)  # edge 0 L=8.0m floor0
panels(b,0,3,4.65,6.65,w=1.00,arch=True,door_at=None)  # edge 0 L=8.0m floor1
panels(b,1,9,0.85,2.85,w=1.00,arch=True,door_at=None)  # edge 1 L=41.6m floor0
panels(b,1,9,4.65,6.65,w=1.00,arch=True,door_at=None)  # edge 1 L=41.6m floor1
panels(b,2,2,0.85,2.85,w=1.00,arch=True,door_at=None)  # edge 2 L=8.0m floor0
panels(b,2,2,4.65,6.65,w=1.00,arch=True,door_at=None)  # edge 2 L=8.0m floor1
panels(b,3,9,0.85,2.85,w=1.00,arch=True,door_at=None)  # edge 3 L=41.6m floor0
panels(b,3,9,4.65,6.65,w=1.00,arch=True,door_at=None)  # edge 3 L=41.6m floor1
band(b,3.9,4.2,'trim',0.14); band(b,EAVE-0.45,EAVE+0.15,'trim',0.18)  # belt course + corbelled parapet/cornice
# Independent review fix (tranche17): tripartite ground-story arcade and central parapet crest were absent; added three arched shopfronts and crest. Still held for rematch/split.
arch_front(b,FRONT,t=0.22,w=2.0,h0=0.2,h1=3.8); arch_front(b,FRONT,t=0.5,w=2.0,h0=0.2,h1=3.8); arch_front(b,FRONT,t=0.78,w=2.0,h0=0.2,h1=3.8); a,c=b.edges()[FRONT]; n,L=b.outward(a,c); b.box('trim',(a[0]+c[0])/2+n[0]*0.15,(a[1]+c[1])/2+n[1]*0.15,EAVE+0.1,EAVE+0.9,2.6,0.35,yaw=math.atan2(c[1]-a[1],c[0]-a[0]))
finish(b,EAVE,TOTAL,['Italianate 1868, 2st brick 24x80ft, north facade 3 bays tripartite arcade cast-iron columns ground shops, elongated 2nd sash hooded corbelled lintels, belt course brick panels corbelled parapet crest (removed, bracket cornice added), painted face brick, rear addition. Photos north arcade/3 windows, historic books sign', 'Queue footprint 333m2 height None floors 2 score 77.0 front edge 0 extents 41.6x8.0m'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW'],materials=None,held=True,held_reason='Footprint 333m2/8x41.6m vs 24x80ft (178m2) building+rear addition; length merges adjoining Adolph Block/rear mass, needs rematch/split',mismatch='footprint-merged-adjacent',az=AZ,height_note='Nomination stories/form checked vs Overture height; see evidence')
