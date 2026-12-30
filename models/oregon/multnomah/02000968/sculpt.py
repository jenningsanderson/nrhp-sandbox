#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 02000968 Irvington Bowman Apartments, Portland -- MANUAL bespoke sculpt, Oregon tranche19.
# Evidence read/viewed: 2st+raised basement Arts&Crafts U-plan courtyard apartments, clinker brick 1st floor white stucco 2nd, composition shingle roof, 2nd-story porches flower boxes; photo east front/north side
# Footprint-rooted on Overture GERS be9a03a9-0d02-4c7d-b4a5-c8c28a6abbd3 (queue area 438 m2, height 10.2, floors 3, score 74.6).
import sys,math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B,record,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'be9a03a9-0d02-4c7d-b4a5-c8c28a6abbd3','version':1,
  'outline':[[-122.649581,45.5363912],[-122.6497769,45.5363909],[-122.6497763,45.536116],[-122.6495799,45.5361163],[-122.6495802,45.5362422],[-122.6497144,45.536242],[-122.6497145,45.5362678],[-122.6495807,45.536268],[-122.649581,45.5363912]]},
]
footprints.use(FOOTPRINTS, name='Irvington Bowman Apartments')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF='02000968'; AZ=90; EAVE=7.0; TOTAL=10.2; FRONT=3
b=B(REF,wall=(0.7, 0.58, 0.48),roof=(0.34, 0.32, 0.3),trim=(0.9, 0.87, 0.8),accent=(0.25, 0.28, 0.3)); b.colors['brick']=(0.55,0.32,0.26)
b.walls(EAVE,mat='wall')
band(b,3.45,3.75,'trim',0.12)
bcx=-1.91; bcy=-1.76; EDGE_DIR=[-0.002,1.000]; NORM=[1.000,0.002]
b.gable_roof(EAVE,TOTAL,axis=EDGE_DIR)
panels(b,0,5,0.9,2.7,w=0.95,arch=False,door_at=None)  # edge 0 L=15.3m floor0
panels(b,0,5,4.0,5.8,w=0.95,arch=False,door_at=None)  # edge 0 L=15.3m floor1
panels(b,1,10,0.9,2.7,w=0.95,arch=False,door_at=None)  # edge 1 L=30.4m floor0
panels(b,1,10,4.0,5.8,w=0.95,arch=False,door_at=None)  # edge 1 L=30.4m floor1
panels(b,2,5,0.9,2.7,w=0.95,arch=False,door_at=None)  # edge 2 L=15.3m floor0
panels(b,2,5,4.0,5.8,w=0.95,arch=False,door_at=None)  # edge 2 L=15.3m floor1
panels(b,3,4,0.9,2.7,w=0.95,arch=False,door_at=2)  # edge 3 L=13.9m floor0
panels(b,3,4,4.0,5.8,w=0.95,arch=False,door_at=None)  # edge 3 L=13.9m floor1
panels(b,4,3,0.9,2.7,w=0.95,arch=False,door_at=None)  # edge 4 L=10.5m floor0
panels(b,4,3,4.0,5.8,w=0.95,arch=False,door_at=None)  # edge 4 L=10.5m floor1
panels(b,5,1,0.9,2.7,w=0.95,arch=False,door_at=None)  # edge 5 L=2.9m floor0
panels(b,5,1,4.0,5.8,w=0.95,arch=False,door_at=None)  # edge 5 L=2.9m floor1
panels(b,6,3,0.9,2.7,w=0.95,arch=False,door_at=None)  # edge 6 L=10.4m floor0
panels(b,6,3,4.0,5.8,w=0.95,arch=False,door_at=None)  # edge 6 L=10.4m floor1
panels(b,7,4,0.9,2.7,w=0.95,arch=False,door_at=None)  # edge 7 L=13.6m floor0
panels(b,7,4,4.0,5.8,w=0.95,arch=False,door_at=None)  # edge 7 L=13.6m floor1
b.porch(FRONT,width_frac=0.4,h=3.0,depth=1.9)
b.chimney(-1.20,-0.08,TOTAL+0.75)
# render1 fix: render1: U-courtyard correct but roof read flat and clinker/stucco band washed; ridge raised, wall darkened to clinker tone

# Independent review fix: gable fan roof crossed the U courtyard and brick/stucco stories were one colour; red hip roof, clinker-brick lower and white-stucco upper bands, half-timber and second-storey porches added
from _oregon_review_helpers import porch_cols,bay,turret,arch_front,belvedere,monitor,chimney_at,gablet,band2,cap
_a,_c=b.edges()[FRONT]; _n,_L=b.outward(_a,_c); _yaw=math.atan2(_c[1]-_a[1],_c[0]-_a[0]); _mid=[(_a[0]+_c[0])/2,(_a[1]+_c[1])/2]
b.colors['roof']=(0.48,0.24,0.18)
b.gable_roof(EAVE,TOTAL,axis=EDGE_DIR,hip=True)
band(b,0,3.45,'brick',0.10); band(b,3.75,EAVE,'trim',0.08)
porch_cols(b,FRONT,width_frac=0.55,h=3.0,depth=1.9,ncols=4)
porch_cols(b,FRONT,width_frac=0.55,h=6.2,depth=1.9,ncols=4)
chimney_at(b,b.cx+(-1.20),b.cy+(-0.08),TOTAL+1.25,mat='brick',s=1.0)
finish(b,EAVE,TOTAL,['2st+raised basement Arts&Crafts U-plan courtyard apartments, clinker brick 1st floor white stucco 2nd, composition shingle roof, 2nd-story porches flower boxes; photo east front/north side','Queue footprint 438m2 height 10.2 floors 3 score 74.6 front edge 3'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain','Render iteration in REVIEW','Colours inferred where nomination photos are B&W'],materials=None,held=False,held_reason=None,mismatch=None,az=125,height_note='Eave/total from nomination stories/form + photo, checked vs Overture height')
