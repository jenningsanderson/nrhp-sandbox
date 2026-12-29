#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 92001378 Crumpacker, Maurice, House, Portland -- MANUAL bespoke sculpt, Oregon tranche29 (final29).
# Evidence read/viewed: Tudor Revival stucco 2st long rectangle+L garage wing, steep gables bays projections, roughcast plaster chimneys, wood shake roof casements; photo white gabled front
# Footprint-rooted on Overture GERS 2f202189-555e-47ba-9015-e5e96b243c65 (queue area 353 m2, height 6.2, floors 2, score 34.3). Front edge 9 (9.2 m).
import sys,math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from _oregon_builder import B,record,ROOT
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
from _oregon_review_helpers import porch_cols,bay,turret,arch_front,belvedere,monitor,chimney_at,gablet,band2,cap
REF='92001378'; AZ=-135; EAVE=6.0; TOTAL=10.2; FRONT=9
b=B(REF,wall=(0.9, 0.87, 0.8),roof=(0.3, 0.26, 0.22),trim=(0.90,0.86,0.76),accent=(0.28,0.30,0.32)); b.colors['brick']=(0.56,0.34,0.28); b.colors['stone']=(0.62,0.60,0.55)
b.walls(EAVE,mat='wall')
band(b,0.0,0.55,'stone',0.10)  # foundation plinth from nomination
b.gable_roof(EAVE,TOTAL,hip=False)
panels(b,0,1,0.85,2.40,w=0.95,arch=True)  # edge 0 L=4.2m floor0
panels(b,0,1,3.55,5.10,w=0.95,arch=True)  # edge 0 L=4.2m floor1
panels(b,1,2,0.85,2.40,w=0.95,arch=True)  # edge 1 L=7.5m floor0
panels(b,1,2,3.55,5.10,w=0.95,arch=True)  # edge 1 L=7.5m floor1
panels(b,2,1,0.85,2.40,w=0.95,arch=True)  # edge 2 L=4.5m floor0
panels(b,2,1,3.55,5.10,w=0.95,arch=True)  # edge 2 L=4.5m floor1
panels(b,6,1,0.85,2.40,w=0.95,arch=True)  # edge 6 L=3.8m floor0
panels(b,6,1,3.55,5.10,w=0.95,arch=True)  # edge 6 L=3.8m floor1
panels(b,7,2,0.85,2.40,w=0.95,arch=True)  # edge 7 L=7.1m floor0
panels(b,7,2,3.55,5.10,w=0.95,arch=True)  # edge 7 L=7.1m floor1
panels(b,8,2,0.85,2.40,w=0.95,arch=True)  # edge 8 L=8.0m floor0
panels(b,8,2,3.55,5.10,w=0.95,arch=True)  # edge 8 L=8.0m floor1
panels(b,9,3,0.85,2.40,w=0.95,arch=True,door_at=1)  # edge 9 L=9.2m floor0
panels(b,9,3,3.55,5.10,w=0.95,arch=True)  # edge 9 L=9.2m floor1
panels(b,10,2,0.85,2.40,w=0.95,arch=True)  # edge 10 L=6.6m floor0
panels(b,10,2,3.55,5.10,w=0.95,arch=True)  # edge 10 L=6.6m floor1
panels(b,12,1,0.85,2.40,w=0.95,arch=True)  # edge 12 L=4.4m floor0
panels(b,12,1,3.55,5.10,w=0.95,arch=True)  # edge 12 L=4.4m floor1
panels(b,14,2,0.85,2.40,w=0.95,arch=True)  # edge 14 L=5.6m floor0
panels(b,14,2,3.55,5.10,w=0.95,arch=True)  # edge 14 L=5.6m floor1
panels(b,15,2,0.85,2.40,w=0.95,arch=True)  # edge 15 L=8.4m floor0
panels(b,15,2,3.55,5.10,w=0.95,arch=True)  # edge 15 L=8.4m floor1
panels(b,16,1,0.85,2.40,w=0.95,arch=True)  # edge 16 L=5.0m floor0
panels(b,16,1,3.55,5.10,w=0.95,arch=True)  # edge 16 L=5.0m floor1
panels(b,17,1,0.85,2.40,w=0.95,arch=True)  # edge 17 L=3.7m floor0
panels(b,17,1,3.55,5.10,w=0.95,arch=True)  # edge 17 L=3.7m floor1
panels(b,18,2,0.85,2.40,w=0.95,arch=True)  # edge 18 L=5.2m floor0
panels(b,18,2,3.55,5.10,w=0.95,arch=True)  # edge 18 L=5.2m floor1
panels(b,20,2,0.85,2.40,w=0.95,arch=True)  # edge 20 L=7.5m floor0
panels(b,20,2,3.55,5.10,w=0.95,arch=True)  # edge 20 L=7.5m floor1
panels(b,22,2,0.85,2.40,w=0.95,arch=True)  # edge 22 L=5.8m floor0
panels(b,22,2,3.55,5.10,w=0.95,arch=True)  # edge 22 L=5.8m floor1
panels(b,23,1,0.85,2.40,w=0.95,arch=True)  # edge 23 L=3.1m floor0
panels(b,23,1,3.55,5.10,w=0.95,arch=True)  # edge 23 L=3.1m floor1
# reviewer: gables moved to west front; arch_front(b,FRONT,t=0.52,w=2.2,h0=0.1,h1=3.4)  # principal feature(s) from Section 7/photo
# render1 fix: compared vs nomination photo; added/emphasised chimney_at feature(s) from Section 7/photo; azimuth flipped to photo front (features were on far side in render1)
chimney_at(b,b.cx-6,b.cy,10.8,s=1.0); chimney_at(b,b.cx+6,b.cy,10.8,s=1.0); bay(b,FRONT,t=0.85,w=2.8,depth=0.9,h0=0.3,h1=2.60); bay(b,FRONT,t=0.85,w=2.8,depth=0.9,h0=3.10,h1=5.4)  # reviewer: bay glass slab split per story
# Independent reviewer fix (tranche29, separate agent): steep gables + arched entry moved from north edge to west front edges10/14 (photo west elevation), bay glass split, azimuth to west front
gablet(b,10,t=0.5,w=3.4,h0=4.8,h=10.0); gablet(b,14,t=0.5,w=3.4,h0=4.8,h=10.0); arch_front(b,10,t=0.5,w=1.8,h0=0.1,h1=3.2)
finish(b,EAVE,TOTAL,['Tudor Revival stucco 2st long rectangle+L garage wing, steep gables bays projections, roughcast plaster chimneys, wood shake roof casements; photo white gabled front','Queue footprint 353m2 height 6.2 floors 2 score 34.3 front edge 9'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW', 'Colours inferred where nomination photos are B&W'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form + photo, checked vs Overture height')
