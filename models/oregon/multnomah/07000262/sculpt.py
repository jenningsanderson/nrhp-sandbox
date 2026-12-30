#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 07000262 Lane--Miles Standish Company Printing Plant, Portland -- MANUAL bespoke sculpt, Oregon tranche27 (final27).
# Evidence read/viewed: 1929 Lane-Miles Standish Castellated Gothic Revival printing plant 1st rectangle 88x136ft concrete, octagonal 2st office NE corner crenellated, clerestory roof, Gothic arched entrance/windows, berm steps; photo octagonal castellated corner tower
# Footprint-rooted on Overture GERS 1fc921bb-8cb2-4eea-a7c5-095f3782a57e (queue area 1135 m2, height 5.6, floors None, score 45.0). Front edge 3 (E, 33.2 m).
import sys,math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B,record,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'1fc921bb-8cb2-4eea-a7c5-095f3782a57e','version':1,
  'outline':[[-122.6911666,45.5340974],[-122.6911574,45.5338557],[-122.6911511,45.5337219],[-122.690809,45.5337298],[-122.6908231,45.5340301],[-122.6908004,45.5340443],[-122.6908026,45.5340927],[-122.6908415,45.5341185],[-122.6909022,45.5341189],[-122.6909296,45.5341018],[-122.6911666,45.5340974]]},
]
footprints.use(FOOTPRINTS, name='Lane--Miles Standish Company Printing Plant')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF='07000262'; AZ=90; EAVE=5.8; TOTAL=8.8; FRONT=3
b=B(REF,wall=(0.9, 0.88, 0.82),roof=(0.42, 0.4, 0.38),trim=(0.9, 0.88, 0.82),accent=(0.28,0.30,0.32)); b.colors['brick']=(0.56,0.34,0.28); b.colors['stone']=(0.62,0.60,0.55)
b.walls(EAVE,mat='wall')
band(b,0.0,0.55,'stone',0.10)  # foundation/basement plinth from nomination
b.flat_roof(EAVE)  # footprint-rooted flat roof + parapet/fascia
cap(b,EAVE-0.05) if False else None
panels(b,0,8,0.85,3.87,w=0.95,arch=False,door_at=None)  # edge 0 L=26.7m floor0
panels(b,1,4,0.85,3.87,w=0.95,arch=False,door_at=None)  # edge 1 L=14.8m floor0
panels(b,2,8,0.85,3.87,w=0.95,arch=False,door_at=None)  # edge 2 L=26.7m floor0
panels(b,3,9,0.85,3.87,w=0.95,arch=False,door_at=4)  # edge 3 L=33.2m floor0
panels(b,5,2,0.85,3.87,w=0.95,arch=False,door_at=None)  # edge 5 L=5.4m floor0
panels(b,6,1,0.85,3.87,w=0.95,arch=False,door_at=None)  # edge 6 L=4.2m floor0
panels(b,7,1,0.85,3.87,w=1.25,arch=False,door_at=None)  # edge 7 L=4.7m floor0
panels(b,8,1,0.85,3.87,w=0.95,arch=False,door_at=None)  # edge 8 L=2.9m floor0
panels(b,9,5,0.85,3.87,w=0.95,arch=False,door_at=None)  # edge 9 L=18.5m floor0
from _oregon_review_helpers import porch_cols,bay,turret,arch_front,belvedere,monitor,chimney_at,gablet,band2,cap
turret(b,b.cx+9,b.cy+16,r=4.2,h=8.6,spire=0.0,n=8)
arch_front(b,FRONT,t=0.88,w=2.8,h0=0.2,h1=5.2)
monitor(b,b.cx-2,b.cy,w=7.0,d=26.0,h0=6.0,h=7.0)
band2(b,5.5,5.85,'trim',0.16)  # render1 fix: castellated parapet band (crenellation simplified)
# Independent reviewer fix (tranche27, separate agent): floating band ring above eave lowered to parapet band, wall whitened to photo concrete, octagonal tower narrowed/raised, Gothic entry heightened
finish(b,EAVE,TOTAL,['1929 Lane-Miles Standish Castellated Gothic Revival printing plant 1st rectangle 88x136ft concrete, octagonal 2st office NE corner crenellated, clerestory roof, Gothic arched entrance/windows, berm steps; photo octagonal castellated corner tower','Queue footprint 1135m2 height 5.6 floors None score 45.0 front edge 3 (E)'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW', 'Colours inferred where nomination photos are B&W'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form + photo, checked vs Overture height')
