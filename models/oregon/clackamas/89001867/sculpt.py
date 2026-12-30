#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 89001867 Shindler, William, House, Milwaukie -- MANUAL bespoke sculpt, Oregon tranche19.
# Evidence read/viewed: Vernacular Italianate L-plan 25x48ft, steep gable main volume N-S + lower east wing, weatherboard elongated sash architrave, polygonal bay flat roof eave brackets; photo south elevation
# Footprint-rooted on Overture GERS 6832b773-71d6-4c70-a518-ffddada4cc6b (queue area 161 m2, height 8.0, floors None, score 73.5).
import sys,math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B,record,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'6832b773-71d6-4c70-a518-ffddada4cc6b','version':1,
  'outline':[[-122.6289704,45.4469266],[-122.6289709,45.4468426],[-122.6287502,45.4468419],[-122.6287496,45.4469258],[-122.6289704,45.4469266]]},
]
footprints.use(FOOTPRINTS, name='Shindler, William, House')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF='89001867'; AZ=180; EAVE=6.6; TOTAL=10.4; FRONT=1
b=B(REF,wall=(0.87, 0.84, 0.78),roof=(0.35, 0.33, 0.31),trim=(0.94, 0.92, 0.88),accent=(0.25, 0.28, 0.3)); b.colors['brick']=(0.55,0.32,0.26)
b.walls(EAVE,mat='wall')
bcx=1.72; bcy=-0.93; EDGE_DIR=[1.000,-0.004]; NORM=[-0.004,-1.000]
gable_prism(b,bcx,bcy,17.2,9.3,EAVE,TOTAL,axis='y',over=0.4,yaw=-0.004)
panels(b,0,3,0.9,2.8,w=0.95,arch=False,door_at=None)  # edge 0 L=9.3m floor0
panels(b,0,3,4.0,5.9,w=0.95,arch=False,door_at=None)  # edge 0 L=9.3m floor1
panels(b,1,6,0.9,2.8,w=0.95,arch=False,door_at=3)  # edge 1 L=17.2m floor0
panels(b,1,6,4.0,5.9,w=0.95,arch=False,door_at=None)  # edge 1 L=17.2m floor1
panels(b,2,3,0.9,2.8,w=0.95,arch=False,door_at=None)  # edge 2 L=9.3m floor0
panels(b,2,3,4.0,5.9,w=0.95,arch=False,door_at=None)  # edge 2 L=9.3m floor1
panels(b,3,6,0.9,2.8,w=0.95,arch=False,door_at=None)  # edge 3 L=17.2m floor0
panels(b,3,6,4.0,5.9,w=0.95,arch=False,door_at=None)  # edge 3 L=17.2m floor1
b.porch(FRONT,width_frac=0.6,h=2.9,depth=1.9)
b.chimney(0.00,0.00,TOTAL+0.75)
# render1 fix: render1: steep main gable shallow; ridge raised

# Independent review fix: polygonal Italianate bay and wraparound battered-column porch missing; bay, columned porch and lower east-wing roof band added
from _oregon_review_helpers import porch_cols,bay,turret,arch_front,belvedere,monitor,chimney_at,gablet,band2,cap
_a,_c=b.edges()[FRONT]; _n,_L=b.outward(_a,_c); _yaw=math.atan2(_c[1]-_a[1],_c[0]-_a[0]); _mid=[(_a[0]+_c[0])/2,(_a[1]+_c[1])/2]
bay(b,FRONT,t=0.68,w=3.0,depth=1.0,h0=0.3,h1=5.9)
porch_cols(b,FRONT,width_frac=0.75,h=2.9,depth=2.0,ncols=6)
gablet(b,FRONT,t=0.35,w=3.4,h0=EAVE-1.6,h=TOTAL+0.3)
chimney_at(b,b.cx+(0.00),b.cy+(0.00),TOTAL+1.25,mat='brick',s=1.0)
finish(b,EAVE,TOTAL,['Vernacular Italianate L-plan 25x48ft, steep gable main volume N-S + lower east wing, weatherboard elongated sash architrave, polygonal bay flat roof eave brackets; photo south elevation','Queue footprint 161m2 height 8.0 floors None score 73.5 front edge 1'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain','Render iteration in REVIEW','Colours inferred where nomination photos are B&W'],materials=None,held=False,held_reason=None,mismatch=None,az=35,height_note='Eave/total from nomination stories/form + photo, checked vs Overture height')
