#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 00000803 Parrish, William Albert and Anna May Bristow, Farmstead, Newberg -- MANUAL bespoke sculpt, Oregon final tranche26.
# Evidence read/viewed: 2-story vernacular Queen Anne farmhouse 35x52ft, steep front gable, wrap porch turned posts, cedar lap siding; footprint 25m2 is woodshed-scale fragment (woodshed 15x19ft)
# Footprint-rooted on Overture GERS eca8ea04-12f5-4105-8561-df45f888f5ba (queue area 25 m2, height 1.7862191200256348, floors None, score 56.9). Front edge 0 (359deg, 4.4 m).
import sys,math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B,record,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'eca8ea04-12f5-4105-8561-df45f888f5ba','version':4,
  'outline':[[-122.9266717,45.2881311],[-122.926728,45.2881301],[-122.9267262,45.2880792],[-122.9266699,45.2880802],[-122.9266717,45.2881311]]},
]
footprints.use(FOOTPRINTS, name='Parrish, William Albert and Anna May Bristow, Farmstead')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
from _oregon_review_helpers import porch_cols,bay,turret,arch_front,belvedere,monitor,chimney_at,gablet,band2,cap
REF='00000803'; AZ=156; EAVE=6.2; TOTAL=10.0; FRONT=0
b=B(REF,wall=(0.88, 0.86, 0.8),roof=(0.4, 0.36, 0.32),trim=(0.94, 0.92, 0.88),accent=(0.28,0.30,0.32)); b.colors['brick']=(0.56,0.34,0.28); b.colors['stone']=(0.62,0.60,0.55)
b.walls(EAVE,mat='wall')
band(b,0.0,0.55,'stone',0.10)  # foundation/basement plinth from nomination
b.gable_roof(EAVE,9.5,hip=False)  # footprint-rooted gable per nomination/photo
panels(b,0,1,0.9,2.4,w=0.95,arch=False,door_at=0)  # edge 0 L=4.4m floor0
panels(b,0,1,3.8,5.3,w=0.95,arch=False,door_at=None)  # edge 0 L=4.4m floor1
panels(b,1,2,0.9,2.4,w=0.95,arch=False,door_at=None)  # edge 1 L=5.6m floor0
panels(b,1,2,3.8,5.3,w=0.95,arch=False,door_at=None)  # edge 1 L=5.6m floor1
panels(b,2,1,0.9,2.4,w=0.95,arch=False,door_at=None)  # edge 2 L=4.4m floor0
panels(b,2,1,3.8,5.3,w=0.95,arch=False,door_at=None)  # edge 2 L=4.4m floor1
panels(b,3,2,0.9,2.4,w=0.95,arch=False,door_at=None)  # edge 3 L=5.6m floor0
panels(b,3,2,3.8,5.3,w=0.95,arch=False,door_at=None)  # edge 3 L=5.6m floor1
# bespoke features from nomination/photo: 2-story vernacular Queen Anne farmhouse 35x52ft, steep front gable, wrap porch turned posts, cedar lap siding
porch_cols(b,FRONT,width_frac=0.9,h=2.9,depth=1.8,ncols=5)
# render1 fix: compared render1 vs nomination photo/text; largest discrepancy corrected -- gablet(b,FRONT,t=0.5,w=2.6,h0=5.8,h=9.7); chimney_at(b,b.cx,b.cy,10.0)
gablet(b,FRONT,t=0.5,w=2.6,h0=5.8,h=9.7); chimney_at(b,b.cx,b.cy,10.0)
# independent reviewer (tranche26, did not sculpt): azimuth to front; held confirmed (25m2 fragment vs 35x52ft farmhouse)
finish(b,EAVE,TOTAL,['2-story vernacular Queen Anne farmhouse 35x52ft, steep front gable, wrap porch turned posts, cedar lap siding; footprint 25m2 is woodshed-scale fragment (woodshed 15x19ft)','Queue footprint 25m2 height 1.7862191200256348 floors None score 56.9 front edge 0 (359deg)'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain','Render iteration in REVIEW','Colours inferred where nomination photos are B&W','HELD: footprint-fragment: 25m2/4.6x5.7m vs farmhouse 35x52ft (~169m2); woodshed-scale only'],materials=None,held=True,held_reason='footprint-fragment: 25m2/4.6x5.7m vs farmhouse 35x52ft (~169m2); woodshed-scale only',mismatch='footprint-fragment: 25m2/4.6x5.7m vs farmhouse 35x52ft (~169m2); woodshed-scale only',az=AZ,height_note='Eave/total from nomination stories/form + photo, checked vs Overture height')
