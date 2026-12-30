#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 13000396 Moser, Joseph Henry, Barn, Silverton -- MANUAL bespoke sculpt, Oregon tranche27 (final27).
# Evidence read/viewed: 1910 Moser front-gabled balloon-frame 3-level bank barn 54x32ft, corrugated metal roof horizontal Dutch-lap siding, stone retaining/stacked foundation, N+S shed additions, E hayloft pentagon door in gable peak + level doors; photo red gable end hayloft opening
# Footprint-rooted on Overture GERS 17111cc5-19dd-4314-8e9f-cc2a55ec52f1 (queue area 134 m2, height 4.429647445678711, floors None, score 45.0). Front edge 2 (E, 9.3 m).
import sys,math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B,record,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'17111cc5-19dd-4314-8e9f-cc2a55ec52f1','version':2,
  'outline':[[-122.7774311,45.0033939],[-122.7773694,45.0033217],[-122.7772142,45.0033881],[-122.777276,45.0034603],[-122.7774311,45.0033939]]},
]
footprints.use(FOOTPRINTS, name='Moser, Joseph Henry, Barn')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF='13000396'; AZ=90; EAVE=5.6; TOTAL=9.2; FRONT=2
b=B(REF,wall=(0.62, 0.34, 0.26),roof=(0.55, 0.52, 0.48),trim=(0.88, 0.84, 0.76),accent=(0.28,0.30,0.32)); b.colors['brick']=(0.56,0.34,0.28); b.colors['stone']=(0.62,0.60,0.55)
b.walls(EAVE,mat='wall')
band(b,0.0,0.55,'stone',0.10)  # foundation/basement plinth from nomination
b.gable_roof(EAVE,TOTAL,hip=False)  # footprint-rooted gable roof
panels(b,0,3,0.85,2.31,w=0.95,arch=False,door_at=None)  # edge 0 L=9.3m floor0
panels(b,0,3,3.65,5.11,w=0.95,arch=False,door_at=None)  # edge 0 L=9.3m floor1
panels(b,1,4,0.85,2.31,w=0.95,arch=False,door_at=None)  # edge 1 L=14.3m floor0
panels(b,1,4,3.65,5.11,w=0.95,arch=False,door_at=None)  # edge 1 L=14.3m floor1
panels(b,2,3,0.85,2.31,w=0.95,arch=False,door_at=1)  # edge 2 L=9.3m floor0
panels(b,2,3,3.65,5.11,w=0.95,arch=False,door_at=None)  # edge 2 L=9.3m floor1
panels(b,3,4,0.85,2.31,w=0.95,arch=False,door_at=None)  # edge 3 L=14.2m floor0
panels(b,3,4,3.65,5.11,w=0.95,arch=False,door_at=None)  # edge 3 L=14.2m floor1
from _oregon_review_helpers import porch_cols,bay,turret,arch_front,belvedere,monitor,chimney_at,gablet,band2,cap
bay(b,FRONT,t=0.5,w=2.2,depth=0.6,h0=6.2,h1=8.2,mat='wall')
arch_front(b,FRONT,t=0.5,w=2.6,h0=0.1,h1=3.3)
band2(b,0.0,0.8,'stone',0.14)
shed(b,b.cx,b.cy-4.6,10.0,2.8,4.6,3.6,0,-1)  # render1 fix: south shed-roof addition mass
# Independent reviewer fix (tranche27, separate agent): hayloft opening reduced to pentagon-door scale, ground door narrowed, shed-addition eave line added
band2(b,4.6,4.85,'roof',0.35)  # reviewer: shed-addition eave line N+S (Sec7/photo)
finish(b,EAVE,TOTAL,['1910 Moser front-gabled balloon-frame 3-level bank barn 54x32ft, corrugated metal roof horizontal Dutch-lap siding, stone retaining/stacked foundation, N+S shed additions, E hayloft pentagon door in gable peak + level doors; photo red gable end hayloft opening','Queue footprint 134m2 height 4.429647445678711 floors None score 45.0 front edge 2 (E)'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW', 'Colours inferred where nomination photos are B&W'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form + photo, checked vs Overture height')
