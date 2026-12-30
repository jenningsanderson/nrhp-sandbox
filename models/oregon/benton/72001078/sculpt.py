#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 72001078 Philomath College, Philomath -- MANUAL bespoke sculpt, Oregon final tranche28.
# Evidence read/viewed: 1866 Philomath College brick central pavilion 40x60ft 2-story stone foundation, gable roof box cornice lunettes, 3 bays brick pilasters, hooded lintels many-pane sash, 1905/07 wings cruciform segmental-arch coupled windows, octagonal louvered belfry shallow dome forward of center; photo front
# Footprint-rooted on Overture GERS 8289af05-00d9-44cf-92ce-596b11215b06 (queue area 445 m2, height 6.262899875640869, floors None, score 37.2). Front edge 7 (S, 13.9 m).
import sys,math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B,record,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'8289af05-00d9-44cf-92ce-596b11215b06','version':2,
  'outline':[[-123.370534,44.541276],[-123.370535,44.541331],[-123.370712,44.54133],[-123.370711,44.541275],[-123.370843,44.541274],[-123.370842,44.541202],[-123.370711,44.541203],[-123.370711,44.541155],[-123.370536,44.541156],[-123.370537,44.541185],[-123.370423,44.541185],[-123.370424,44.541277],[-123.370534,44.541276]]},
]
footprints.use(FOOTPRINTS, name='Philomath College')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
from _oregon_review_helpers import porch_cols,bay,turret,arch_front,belvedere,monitor,chimney_at,gablet,band2,cap
REF='72001078'; AZ=0; EAVE=8.0; TOTAL=12.4; FRONT=7
b=B(REF,wall=(0.66, 0.4, 0.32),roof=(0.4, 0.37, 0.34),trim=(0.88, 0.84, 0.76),accent=(0.25,0.28,0.32)); b.colors['brick']=(0.56,0.34,0.28); b.colors['stone']=(0.62,0.60,0.55)
b.walls(EAVE,mat='wall')
band(b,0.0,0.55,'stone',0.10)  # foundation plinth
b.gable_roof(EAVE,TOTAL,hip=False)  # gable roof, footprint-rooted
panels(b,0,2,1.12,3.28,w=0.95,arch=False,door_at=None)  # edge 0 L=6.1m floor0
panels(b,0,2,5.12,7.28,w=0.95,arch=False,door_at=None)  # edge 0 L=6.1m floor1
panels(b,1,4,1.12,3.28,w=0.95,arch=False,door_at=None)  # edge 1 L=14.0m floor0
panels(b,1,4,5.12,7.28,w=0.95,arch=False,door_at=None)  # edge 1 L=14.0m floor1
panels(b,2,2,1.12,3.28,w=0.95,arch=False,door_at=None)  # edge 2 L=6.1m floor0
panels(b,2,2,5.12,7.28,w=0.95,arch=False,door_at=None)  # edge 2 L=6.1m floor1
panels(b,3,3,1.12,3.28,w=0.95,arch=False,door_at=None)  # edge 3 L=10.5m floor0
panels(b,3,3,5.12,7.28,w=0.95,arch=False,door_at=None)  # edge 3 L=10.5m floor1
panels(b,4,2,1.12,3.28,w=0.95,arch=False,door_at=None)  # edge 4 L=8.0m floor0
panels(b,4,2,5.12,7.28,w=0.95,arch=False,door_at=None)  # edge 4 L=8.0m floor1
panels(b,5,3,1.12,3.28,w=0.95,arch=False,door_at=None)  # edge 5 L=10.4m floor0
panels(b,5,3,5.12,7.28,w=0.95,arch=False,door_at=None)  # edge 5 L=10.4m floor1
panels(b,6,2,1.12,3.28,w=0.95,arch=False,door_at=None)  # edge 6 L=5.3m floor0
panels(b,6,2,5.12,7.28,w=0.95,arch=False,door_at=None)  # edge 6 L=5.3m floor1
panels(b,7,4,1.12,3.28,w=0.95,arch=False,door_at=2)  # edge 7 L=13.9m floor0
panels(b,7,4,5.12,7.28,w=0.95,arch=False,door_at=None)  # edge 7 L=13.9m floor1
panels(b,8,1,1.12,3.28,w=0.95,arch=False,door_at=None)  # edge 8 L=3.2m floor0
panels(b,8,1,5.12,7.28,w=0.95,arch=False,door_at=None)  # edge 8 L=3.2m floor1
panels(b,9,3,1.12,3.28,w=0.95,arch=False,door_at=None)  # edge 9 L=9.0m floor0
panels(b,9,3,5.12,7.28,w=0.95,arch=False,door_at=None)  # edge 9 L=9.0m floor1
panels(b,10,3,1.12,3.28,w=0.95,arch=False,door_at=None)  # edge 10 L=10.2m floor0
panels(b,10,3,5.12,7.28,w=0.95,arch=False,door_at=None)  # edge 10 L=10.2m floor1
panels(b,11,3,1.12,3.28,w=0.95,arch=False,door_at=None)  # edge 11 L=8.7m floor0
panels(b,11,3,5.12,7.28,w=0.95,arch=False,door_at=None)  # edge 11 L=8.7m floor1
# render1 fix: belfry underscaled; enlarged belvedere
belvedere(b,b.cx,b.cy-2.2,w=2.40,d=2.40,h0=11.20,h=13.50)  # belfry/cupola
gablet(b,FRONT,t=0.5,w=4.60,h0=7.60,h=11.90)  # front cross-gable
band2(b,7.45,7.95,'trim',off=0.18)  # cornice/belt course
# independent review fix: azimuth to south front (render2 showed rear); octagonal belfry shrunk, lowered and moved forward of center with shallow dome, central pediment gable widened/lowered
finish(b,EAVE,TOTAL,['1866 Philomath College brick central pavilion 40x60ft 2-story stone foundation, gable roof box cornice lunettes, 3 bays brick pilasters, hooded lintels many-pane sash, 1905/07 wings cruciform segmental-arch coupled windows, octagonal louvered belfry shallow dome forward of center; photo front', 'Queue footprint 445m2 height 6.262899875640869 floors None score 37.2 front edge 7 (S)'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW', 'Colours inferred where nomination photos are B&W'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form + photo, checked vs Overture height')
