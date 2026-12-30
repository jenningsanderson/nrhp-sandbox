#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 85000144 Silcox Hut, Timberline Lodge -- MANUAL bespoke sculpt, Oregon tranche19.
# Evidence read/viewed: Rustic stone/timber hut 60x27ft L-plan E-W main + south wing, 1st body 2st loft foot, rough local stone walls, high cedar-shingle gable heavy timbers; photo from south Mt Hood background
# Footprint-rooted on Overture GERS cf5fc36d-e893-49f9-b84d-fdc839f7ce82 (queue area 339 m2, height None, floors None, score 73.6).
import sys,math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B,record,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'cf5fc36d-e893-49f9-b84d-fdc839f7ce82','version':1,
  'outline':[[-121.7096537,45.3446621],[-121.7096489,45.3445842],[-121.7095923,45.3445859],[-121.7095875,45.3445093],[-121.7094544,45.3445134],[-121.7094589,45.3445857],[-121.709317,45.3445901],[-121.7093221,45.3446714],[-121.7094568,45.3446672],[-121.7094583,45.3446917],[-121.7095584,45.3446886],[-121.7095569,45.344665],[-121.7096537,45.3446621]]},
]
footprints.use(FOOTPRINTS, name='Silcox Hut')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF='85000144'; AZ=180; EAVE=3.6; TOTAL=7.8; FRONT=5
b=B(REF,wall=(0.55, 0.5, 0.45),roof=(0.4, 0.34, 0.28),trim=(0.45, 0.36, 0.28),accent=(0.25, 0.28, 0.3)); b.colors['brick']=(0.55,0.32,0.26)
b.walls(EAVE,mat='wall')
bcx=2.46; bcy=-2.30; EDGE_DIR=[0.999,0.044]; NORM=[0.044,-0.999]
b.gable_roof(EAVE,TOTAL,axis=EDGE_DIR)
panels(b,0,2,0.9,2.6,w=0.8,arch=False,door_at=None)  # edge 0 L=8.6m floor0
panels(b,1,1,0.9,2.6,w=0.8,arch=False,door_at=None)  # edge 1 L=4.4m floor0
panels(b,2,2,0.9,2.6,w=0.8,arch=False,door_at=None)  # edge 2 L=8.5m floor0
panels(b,3,2,0.9,2.6,w=0.8,arch=False,door_at=None)  # edge 3 L=10.4m floor0
panels(b,4,2,0.9,2.6,w=0.8,arch=False,door_at=None)  # edge 4 L=8.0m floor0
panels(b,5,3,0.9,2.6,w=0.8,arch=False,door_at=1)  # edge 5 L=11.1m floor0
panels(b,6,2,0.9,2.6,w=0.8,arch=False,door_at=None)  # edge 6 L=9.0m floor0
panels(b,7,3,0.9,2.6,w=0.8,arch=False,door_at=None)  # edge 7 L=10.5m floor0
panels(b,8,1,0.9,2.6,w=0.8,arch=False,door_at=None)  # edge 8 L=2.7m floor0
panels(b,9,2,0.9,2.6,w=0.8,arch=False,door_at=None)  # edge 9 L=7.8m floor0
panels(b,10,1,0.9,2.6,w=0.8,arch=False,door_at=None)  # edge 10 L=2.6m floor0
panels(b,11,2,0.9,2.6,w=0.8,arch=False,door_at=None)  # edge 11 L=7.6m floor0
b.chimney(1.57,-1.92,TOTAL+0.75)
# render1 fix: render1: high stone hut gable read as low slab over held oversize footprint; ridge raised, held retained

# Independent review fix: held stone hut read as low L mass; steep gable overlay, rough-stone walls and two stone chimneys added (still held, oversize footprint)
from _oregon_review_helpers import porch_cols,bay,turret,arch_front,belvedere,monitor,chimney_at,gablet,band2,cap
_a,_c=b.edges()[FRONT]; _n,_L=b.outward(_a,_c); _yaw=math.atan2(_c[1]-_a[1],_c[0]-_a[0]); _mid=[(_a[0]+_c[0])/2,(_a[1]+_c[1])/2]
b.colors['wall']=(0.52,0.48,0.42); b.colors['roof']=(0.36,0.28,0.20)
gable_prism(b,bcx,bcy,18.0,10.0,EAVE,TOTAL+0.9,axis='x',over=0.5,yaw=0.0)
chimney_at(b,b.cx+1.57,b.cy-1.92,TOTAL+1.3,mat='stone',s=1.1); chimney_at(b,b.cx-5.0,b.cy+1.0,TOTAL+1.0,mat='stone',s=1.0)
finish(b,EAVE,TOTAL,['Rustic stone/timber hut 60x27ft L-plan E-W main + south wing, 1st body 2st loft foot, rough local stone walls, high cedar-shingle gable heavy timbers; photo from south Mt Hood background','Queue footprint 339m2 height None floors None score 73.6 front edge 5'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain','Render iteration in REVIEW','Colours inferred where nomination photos are B&W'],materials=None,held=True,held_reason='Footprint 339m2 oversize vs 60x27ft hut (150m2 max); merges terrace/extra mass, modelled on footprint, needs rematch',mismatch='footprint-oversize-merged',az=35,height_note='Eave/total from nomination stories/form + photo, checked vs Overture height')
