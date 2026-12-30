#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 01001402 Psi Alpha Chapter, Chi Omega House, Eugene -- MANUAL bespoke sculpt, Oregon final tranche26.
# Evidence read/viewed: Jacobethan/Tudor brick sorority, steep gables parapets cast-stone trim, Tudor-arch entry, 2-story 3-sided bay, leaded casements gothic hoods; photo west front
# Footprint-rooted on Overture GERS 456d4b10-f6a4-40c7-a3f4-4fcbba404426 (queue area 347 m2, height 6.458467483520508, floors None, score 55.0). Front edge 1 (260deg, 23.2 m).
import sys,math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B,record,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'456d4b10-f6a4-40c7-a3f4-4fcbba404426','version':2,
  'outline':[[-123.0817599,44.043638],[-123.0819463,44.0436373],[-123.0819448,44.0434271],[-123.0817609,44.0434277],[-123.0817597,44.0435394],[-123.0817594,44.0436195],[-123.0817599,44.043638]]},
]
footprints.use(FOOTPRINTS, name='Psi Alpha Chapter, Chi Omega House')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
from _oregon_review_helpers import porch_cols,bay,turret,arch_front,belvedere,monitor,chimney_at,gablet,band2,cap
REF='01001402'; AZ=245; EAVE=9.0; TOTAL=14.0; FRONT=1
b=B(REF,wall=(0.52, 0.32, 0.26),roof=(0.32, 0.3, 0.28),trim=(0.82, 0.78, 0.7),accent=(0.28,0.30,0.32)); b.colors['brick']=(0.56,0.34,0.28); b.colors['stone']=(0.62,0.60,0.55)
b.walls(EAVE,mat='wall')
band(b,0.0,0.55,'stone',0.10)  # foundation/basement plinth from nomination
b.gable_roof(EAVE,13.5,hip=False)  # footprint-rooted gable per nomination/photo
panels(b,0,4,0.9,2.5,w=1.25,arch=True,door_at=None)  # edge 0 L=14.9m floor0
panels(b,0,4,3.9,5.5,w=1.25,arch=True,door_at=None)  # edge 0 L=14.9m floor1
panels(b,0,4,6.9,8.5,w=1.25,arch=True,door_at=None)  # edge 0 L=14.9m floor2
panels(b,1,7,0.9,2.5,w=1.25,arch=True,door_at=3)  # edge 1 L=23.2m floor0
panels(b,1,7,3.9,5.5,w=1.25,arch=True,door_at=None)  # edge 1 L=23.2m floor1
panels(b,1,7,6.9,8.5,w=1.25,arch=True,door_at=None)  # edge 1 L=23.2m floor2
panels(b,2,4,0.9,2.5,w=1.25,arch=True,door_at=None)  # edge 2 L=14.7m floor0
panels(b,2,4,3.9,5.5,w=1.25,arch=True,door_at=None)  # edge 2 L=14.7m floor1
panels(b,2,4,6.9,8.5,w=1.25,arch=True,door_at=None)  # edge 2 L=14.7m floor2
panels(b,3,4,0.9,2.5,w=1.25,arch=True,door_at=None)  # edge 3 L=12.3m floor0
panels(b,3,4,3.9,5.5,w=1.25,arch=True,door_at=None)  # edge 3 L=12.3m floor1
panels(b,3,4,6.9,8.5,w=1.25,arch=True,door_at=None)  # edge 3 L=12.3m floor2
panels(b,4,3,0.9,2.5,w=1.25,arch=True,door_at=None)  # edge 4 L=8.9m floor0
panels(b,4,3,3.9,5.5,w=1.25,arch=True,door_at=None)  # edge 4 L=8.9m floor1
panels(b,4,3,6.9,8.5,w=1.25,arch=True,door_at=None)  # edge 4 L=8.9m floor2
# bespoke features from nomination/photo: Jacobethan/Tudor brick sorority, steep gables parapets cast-stone trim, Tudor-arch entry, 2-story 3-sided bay, leaded casements gothic hoods
bay(b,FRONT,t=0.68,w=3.0,depth=1.0,h0=0.3,h1=3.2); bay(b,FRONT,t=0.68,w=3.0,depth=1.0,h0=3.55,h1=6.4); arch_front(b,FRONT,t=0.35,w=1.7,h0=0.1,h1=3.2)
# render1 fix: compared render1 vs nomination photo/text; largest discrepancy corrected -- gablet(b,FRONT,t=0.68,w=3.6,h0=8.6,h=13.2); chimney_at(b,b.cx+3,b.cy-4,14.0)
gablet(b,FRONT,t=0.68,w=3.6,h0=8.6,h=13.2); chimney_at(b,b.cx+3,b.cy-4,14.0)
# independent reviewer (tranche26, did not sculpt): Tudor-arch entry and 2-storey bay narrowed to photo scale (oversize glass panel reduced), azimuth to west front, total to chimney
finish(b,EAVE,TOTAL,['Jacobethan/Tudor brick sorority, steep gables parapets cast-stone trim, Tudor-arch entry, 2-story 3-sided bay, leaded casements gothic hoods; photo west front','Queue footprint 347m2 height 6.458467483520508 floors None score 55.0 front edge 1 (260deg)'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain','Render iteration in REVIEW','Colours inferred where nomination photos are B&W'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form + photo, checked vs Overture height')
