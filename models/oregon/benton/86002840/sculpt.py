#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 86002840 Starr, Edwin and Anna, House, Monroe -- MANUAL bespoke sculpt, Oregon tranche19.
# Evidence read/viewed: 1.5st vernacular Gothic T-plan 49ft, steep gable, Italianate bay window, plank/box construction brick pier foundation; photo north elevation distant
# Footprint-rooted on Overture GERS 9808a9c3-8656-4275-a6fc-51acb3607a18 (queue area 215 m2, height 4.367208957672119, floors None, score 74.3).
import sys,math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B,record,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'9808a9c3-8656-4275-a6fc-51acb3607a18','version':4,
  'outline':[[-123.320912,44.3686074],[-123.3207756,44.3686121],[-123.3207876,44.36879],[-123.320924,44.3687853],[-123.320912,44.3686074]]},
]
footprints.use(FOOTPRINTS, name='Starr, Edwin and Anna, House')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF='86002840'; AZ=0; EAVE=4.4; TOTAL=7.0; FRONT=2
b=B(REF,wall=(0.85, 0.82, 0.75),roof=(0.35, 0.33, 0.3),trim=(0.93, 0.91, 0.86),accent=(0.25, 0.28, 0.3)); b.colors['brick']=(0.55,0.32,0.26)
b.walls(EAVE,mat='wall')
bcx=0.99; bcy=2.02; EDGE_DIR=[-0.999,-0.048]; NORM=[-0.048,0.999]
gable_prism(b,bcx,bcy,10.9,19.7,EAVE,TOTAL,axis='x',over=0.4,yaw=-3.094)
panels(b,0,4,0.9,2.7,w=0.95,arch=False,door_at=None)  # edge 0 L=10.9m floor0
panels(b,1,6,0.9,2.7,w=0.95,arch=False,door_at=None)  # edge 1 L=19.7m floor0
panels(b,2,4,0.9,2.7,w=0.95,arch=False,door_at=2)  # edge 2 L=10.9m floor0
panels(b,3,6,0.9,2.7,w=0.95,arch=False,door_at=None)  # edge 3 L=19.7m floor0
b.porch(FRONT,width_frac=0.4,h=2.6,depth=1.9)
b.chimney(0.00,0.00,TOTAL+0.75)
# render1 fix: render1: roof slope over full 20m depth confirmed footprint oversize vs 49ft house; held flag set, ridge lowered

# Independent review fix: held T-plan steep Gothic gable, north Italianate bay and twin gable-peak chimneys missing; bay and peak chimneys added (still held, oversize footprint)
from _oregon_review_helpers import porch_cols,bay,turret,arch_front,belvedere,monitor,chimney_at,gablet,band2,cap
_a,_c=b.edges()[FRONT]; _n,_L=b.outward(_a,_c); _yaw=math.atan2(_c[1]-_a[1],_c[0]-_a[0]); _mid=[(_a[0]+_c[0])/2,(_a[1]+_c[1])/2]
bay(b,FRONT,t=0.5,w=3.0,depth=1.0,h0=0.3,h1=3.6)
b.box('brick',_a[0]+(b.cx-_a[0])*0.14,_a[1]+(b.cy-_a[1])*0.14,EAVE-1.2,TOTAL+0.8,0.75,0.75); b.box('brick',_c[0]+(b.cx-_c[0])*0.14,_c[1]+(b.cy-_c[1])*0.14,EAVE-1.2,TOTAL+0.8,0.75,0.75)
gablet(b,FRONT,t=0.5,w=3.4,h0=EAVE-1.2,h=TOTAL+0.6)
finish(b,EAVE,TOTAL,['1.5st vernacular Gothic T-plan 49ft, steep gable, Italianate bay window, plank/box construction brick pier foundation; photo north elevation distant','Queue footprint 215m2 height 4.367208957672119 floors None score 74.3 front edge 2'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain','Render iteration in REVIEW','Colours inferred where nomination photos are B&W'],materials=None,held=True,held_reason='Footprint 215m2/12x20m oversize vs 49ft T-plan house (~110m2); merges extra mass, modelled on footprint, needs rematch',mismatch='footprint-oversize-merged',az=215,height_note='Eave/total from nomination stories/form + photo, checked vs Overture height')
