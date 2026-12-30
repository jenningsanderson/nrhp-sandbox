#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 80003305 Foster, Philip, Farm, Eagle Creek -- MANUAL bespoke sculpt, Oregon tranche29 (final29).
# Evidence read/viewed: Philip Foster Farm: T-plan house 2st 17x19ft block+1st 14x24ft wing, novelty siding gable roof, hip front porch, 2 brick chimneys, 5 contributing farm buildings; photo T house porch
# Footprint-rooted on Overture GERS 28b9789f-d75d-4e89-a76b-19b875378175 (queue area 153 m2, height 5.5734758377075195, floors None, score 34.0). Front edge 4 (13.6 m).
import sys,math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B,record,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'28b9789f-d75d-4e89-a76b-19b875378175','version':2,
  'outline':[[-122.3553171,45.3584842],[-122.3553617,45.3585323],[-122.355441,45.3584958],[-122.3554675,45.3585265],[-122.3555518,45.3584904],[-122.3554614,45.3583855],[-122.3553771,45.3584216],[-122.3553987,45.3584466],[-122.3553171,45.3584842]]},
]
footprints.use(FOOTPRINTS, name='Foster, Philip, Farm')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
from _oregon_review_helpers import porch_cols,bay,turret,arch_front,belvedere,monitor,chimney_at,gablet,band2,cap
REF='80003305'; AZ=-89; EAVE=5.8; TOTAL=8.6; FRONT=4
b=B(REF,wall=(0.9, 0.88, 0.82),roof=(0.36, 0.33, 0.3),trim=(0.90,0.86,0.76),accent=(0.28,0.30,0.32)); b.colors['brick']=(0.56,0.34,0.28); b.colors['stone']=(0.62,0.60,0.55)
b.walls(EAVE,mat='wall')
band(b,0.0,0.55,'stone',0.10)  # foundation plinth from nomination
b.gable_roof(EAVE,TOTAL,hip=False)
panels(b,0,2,0.85,2.40,w=0.95,arch=False)  # edge 0 L=6.4m floor0
panels(b,0,2,3.45,5.00,w=0.95,arch=False)  # edge 0 L=6.4m floor1
panels(b,1,2,0.85,2.40,w=0.95,arch=False)  # edge 1 L=7.4m floor0
panels(b,1,2,3.45,5.00,w=0.95,arch=False)  # edge 1 L=7.4m floor1
panels(b,2,1,0.85,2.40,w=0.95,arch=False)  # edge 2 L=4.0m floor0
panels(b,2,1,3.45,5.00,w=0.95,arch=False)  # edge 2 L=4.0m floor1
panels(b,3,2,0.85,2.40,w=0.95,arch=False)  # edge 3 L=7.7m floor0
panels(b,3,2,3.45,5.00,w=0.95,arch=False)  # edge 3 L=7.7m floor1
panels(b,4,4,0.85,2.40,w=0.95,arch=False,door_at=2)  # edge 4 L=13.6m floor0
panels(b,4,4,3.45,5.00,w=0.95,arch=False)  # edge 4 L=13.6m floor1
panels(b,5,2,0.85,2.40,w=0.95,arch=False)  # edge 5 L=7.7m floor0
panels(b,5,2,3.45,5.00,w=0.95,arch=False)  # edge 5 L=7.7m floor1
panels(b,6,1,0.85,2.40,w=0.95,arch=False)  # edge 6 L=3.2m floor0
panels(b,6,1,3.45,5.00,w=0.95,arch=False)  # edge 6 L=3.2m floor1
panels(b,7,2,0.85,2.40,w=0.95,arch=False)  # edge 7 L=7.6m floor0
panels(b,7,2,3.45,5.00,w=0.95,arch=False)  # edge 7 L=7.6m floor1
porch_cols(b,FRONT,width_frac=0.5,h=2.8,depth=2.0,ncols=5)  # principal feature(s) from Section 7/photo
# render1 fix: compared vs nomination photo; added/emphasised chimney_at feature(s) from Section 7/photo
chimney_at(b,b.cx-3,b.cy,9.2); chimney_at(b,b.cx+3,b.cy,9.2); gablet(b,FRONT,t=0.7,w=3.0,h0=5.4,h=8.4)
# Independent reviewer fix (tranche29, separate agent): held confirmed (5-building farm, one footprint); porch narrowed, azimuth to house front
finish(b,EAVE,TOTAL,['Philip Foster Farm: T-plan house 2st 17x19ft block+1st 14x24ft wing, novelty siding gable roof, hip front porch, 2 brick chimneys, 5 contributing farm buildings; photo T house porch','Queue footprint 153m2 height 5.5734758377075195 floors None score 34.0 front edge 4'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW', 'Colours inferred where nomination photos are B&W', 'HELD: Farm with 5 contributing buildings on single 153m2 footprint vs T house ~57m2; merges farm complex, needs split/rematch'],materials=None,held=True,held_reason='Farm with 5 contributing buildings on single 153m2 footprint vs T house ~57m2; merges farm complex, needs split/rematch',mismatch='footprint-mismatch',az=AZ,height_note='Eave/total from nomination stories/form + photo, checked vs Overture height')
