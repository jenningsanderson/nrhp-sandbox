#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 79002073 U.S. Post Office and Courthouse, Medford -- MANUAL bespoke sculpt, Oregon final tranche26.
# Evidence read/viewed: 3-story brick US Post Office/Courthouse, granite/string courses, pilasters 7 bays, arched 10/10 first-story, French windows 2nd, 8/8 3rd, denticulated cornice stone parapet flat roof; photo NE
# Footprint-rooted on Overture GERS 9024fde2-50df-4049-a1dd-cf7f1b136ed4 (queue area 785 m2, height 13.213199615478516, floors None, score 45.0). Front edge 3 (54deg, 29.3 m).
import sys,math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B,record,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'9024fde2-50df-4049-a1dd-cf7f1b136ed4','version':3,
  'outline':[[-122.8771731,42.3256841],[-122.8774368,42.3255438],[-122.8772282,42.3253295],[-122.8769645,42.3254698],[-122.8771731,42.3256841]]},
]
footprints.use(FOOTPRINTS, name='U.S. Post Office and Courthouse')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
from _oregon_review_helpers import porch_cols,bay,turret,arch_front,belvedere,monitor,chimney_at,gablet,band2,cap
REF='79002073'; AZ=101; EAVE=13.2; TOTAL=14.0; FRONT=3
b=B(REF,wall=(0.5, 0.32, 0.26),roof=(0.38, 0.36, 0.34),trim=(0.82, 0.78, 0.68),accent=(0.28,0.30,0.32)); b.colors['brick']=(0.56,0.34,0.28); b.colors['stone']=(0.62,0.60,0.55)
b.walls(EAVE,mat='wall')
band(b,0.0,0.55,'stone',0.10)  # foundation/basement plinth from nomination
b.flat_roof(EAVE)  # flat roof + parapet per nomination/photo
panels(b,0,8,1.2,4.0,w=1.1,arch=True,door_at=None)  # edge 0 L=26.7m floor0
panels(b,0,8,5.6,8.6,w=1.1,arch=True,door_at=None)  # edge 0 L=26.7m floor1
panels(b,0,8,10.0,12.4,w=1.1,arch=True,door_at=None)  # edge 0 L=26.7m floor2
panels(b,1,9,1.2,4.0,w=1.1,arch=True,door_at=None)  # edge 1 L=29.3m floor0
panels(b,1,9,5.6,8.6,w=1.1,arch=True,door_at=None)  # edge 1 L=29.3m floor1
panels(b,1,9,10.0,12.4,w=1.1,arch=True,door_at=None)  # edge 1 L=29.3m floor2
panels(b,2,8,1.2,4.0,w=1.1,arch=True,door_at=None)  # edge 2 L=26.7m floor0
panels(b,2,8,5.6,8.6,w=1.1,arch=True,door_at=None)  # edge 2 L=26.7m floor1
panels(b,2,8,10.0,12.4,w=1.1,arch=True,door_at=None)  # edge 2 L=26.7m floor2
panels(b,3,9,1.2,4.0,w=1.1,arch=True,door_at=4)  # edge 3 L=29.3m floor0
panels(b,3,9,5.6,8.6,w=1.1,arch=True,door_at=None)  # edge 3 L=29.3m floor1
panels(b,3,9,10.0,12.4,w=1.1,arch=True,door_at=None)  # edge 3 L=29.3m floor2
# bespoke features from nomination/photo: 3-story brick US Post Office/Courthouse, granite/string courses, pilasters 7 bays, arched 10/10 first-story, French windows 2nd, 8/8 3rd, denticulated cornice stone parapet flat roof
band2(b,4.6,5.1,'trim',0.18); band2(b,12.6,13.2,'trim',0.20)
# render1 fix: compared render1 vs nomination photo/text; largest discrepancy corrected -- arch_front(b,FRONT,t=0.5,w=3.2,h0=0.2,h1=4.4)
arch_front(b,FRONT,t=0.5,w=3.2,h0=0.2,h1=4.4)
# independent reviewer (tranche26, did not sculpt): entry arch narrowed, string courses retained, azimuth to 7-bay front
finish(b,EAVE,TOTAL,['3-story brick US Post Office/Courthouse, granite/string courses, pilasters 7 bays, arched 10/10 first-story, French windows 2nd, 8/8 3rd, denticulated cornice stone parapet flat roof; photo NE','Queue footprint 785m2 height 13.213199615478516 floors None score 45.0 front edge 3 (54deg)'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain','Render iteration in REVIEW','Colours inferred where nomination photos are B&W'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form + photo, checked vs Overture height')
