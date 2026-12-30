#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 87000405 Rippey House, Dayton -- MANUAL bespoke sculpt, Oregon tranche29 (final29).
# Evidence read/viewed: Queen Anne T-plan 2st 3-bay, beveled/shiplap siding gable boxed eaves, 2 interior brick chimneys, 2st front bay bellcast roof, enclosed porches; photo bay front
# Footprint-rooted on Overture GERS 086608f3-4735-48e0-9091-7a414ce70dd3 (queue area 116 m2, height 4.400000095367432, floors None, score 34.0). Front edge 3 (13.2 m).
import sys,math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B,record,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'086608f3-4735-48e0-9091-7a414ce70dd3','version':2,
  'outline':[[-123.08194,45.222294],[-123.081881,45.222227],[-123.081738,45.22229],[-123.081797,45.222357],[-123.08194,45.222294]]},
]
footprints.use(FOOTPRINTS, name='Rippey House')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
from _oregon_review_helpers import porch_cols,bay,turret,arch_front,belvedere,monitor,chimney_at,gablet,band2,cap
REF='87000405'; AZ=-178; EAVE=6.0; TOTAL=9.0; FRONT=3
b=B(REF,wall=(0.88, 0.84, 0.76),roof=(0.34, 0.31, 0.29),trim=(0.90,0.86,0.76),accent=(0.28,0.30,0.32)); b.colors['brick']=(0.56,0.34,0.28); b.colors['stone']=(0.62,0.60,0.55)
b.walls(EAVE,mat='wall')
band(b,0.0,0.55,'stone',0.10)  # foundation plinth from nomination
b.gable_roof(EAVE,TOTAL,hip=False)
panels(b,0,3,0.85,2.40,w=0.95,arch=False)  # edge 0 L=8.7m floor0
panels(b,0,3,3.55,5.10,w=0.95,arch=False)  # edge 0 L=8.7m floor1
panels(b,1,4,0.85,2.40,w=0.95,arch=False)  # edge 1 L=13.2m floor0
panels(b,1,4,3.55,5.10,w=0.95,arch=False)  # edge 1 L=13.2m floor1
panels(b,2,3,0.85,2.40,w=0.95,arch=False)  # edge 2 L=8.7m floor0
panels(b,2,3,3.55,5.10,w=0.95,arch=False)  # edge 2 L=8.7m floor1
panels(b,3,4,0.85,2.40,w=0.95,arch=False,door_at=2)  # edge 3 L=13.2m floor0
panels(b,3,4,3.55,5.10,w=0.95,arch=False)  # edge 3 L=13.2m floor1
bay(b,FRONT,t=0.62,w=3.0,depth=1.0,h0=0.3,h1=3.00); bay(b,FRONT,t=0.62,w=3.0,depth=1.0,h0=3.50,h1=6.2)  # reviewer: bay glass slab split per story; porch_cols(b,FRONT,width_frac=0.4,h=2.8,depth=1.8,ncols=3,t_off=-0.18)  # principal feature(s) from Section 7/photo
# render1 fix: compared vs nomination photo; added/emphasised chimney_at feature(s) from Section 7/photo; azimuth flipped to photo front (features were on far side in render1)
chimney_at(b,b.cx-3,b.cy,9.6); chimney_at(b,b.cx+3,b.cy,9.6); gablet(b,FRONT,t=0.62,w=3.2,h0=6.0,h=8.8)
# Independent reviewer fix (tranche29, separate agent): bay glass slab split per story, azimuth to front
finish(b,EAVE,TOTAL,['Queen Anne T-plan 2st 3-bay, beveled/shiplap siding gable boxed eaves, 2 interior brick chimneys, 2st front bay bellcast roof, enclosed porches; photo bay front','Queue footprint 116m2 height 4.400000095367432 floors None score 34.0 front edge 3'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW', 'Colours inferred where nomination photos are B&W'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form + photo, checked vs Overture height')
