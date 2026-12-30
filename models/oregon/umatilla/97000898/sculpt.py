#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 97000898 Cunha, Joseph, Farmstead, Echo -- MANUAL bespoke sculpt, Oregon final tranche26.
# Evidence read/viewed: Cunha farmstead 14 contributing: main 2-story Queen Anne house hip+intersecting gables corbelled branded chimney, wrap porch balcony, boxed bay, cook house/garages/water tower/outbuildings; footprint 504m2 merged complex
# Footprint-rooted on Overture GERS d41beb04-1dbb-4af0-848e-adcce68cd2fd (queue area 504 m2, height 4.1892008781433105, floors None, score 48.6). Front edge 4 (73deg, 5.3 m).
import sys,math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B,record,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'d41beb04-1dbb-4af0-848e-adcce68cd2fd','version':4,
  'outline':[[-119.202667,45.741232],[-119.202383,45.741205],[-119.202363,45.741306],[-119.202551,45.741324],[-119.202538,45.741392],[-119.202471,45.741385],[-119.202459,45.741446],[-119.202525,45.741452],[-119.20252,45.741477],[-119.20261,45.741485],[-119.202622,45.741424],[-119.202754,45.741436],[-119.202769,45.741355],[-119.202645,45.741344],[-119.202667,45.741232]]},
]
footprints.use(FOOTPRINTS, name='Cunha, Joseph, Farmstead')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
from _oregon_review_helpers import porch_cols,bay,turret,arch_front,belvedere,monitor,chimney_at,gablet,band2,cap
REF='97000898'; AZ=147; EAVE=6.6; TOTAL=11.0; FRONT=4
b=B(REF,wall=(0.86, 0.82, 0.74),roof=(0.42, 0.38, 0.34),trim=(0.92, 0.89, 0.82),accent=(0.28,0.30,0.32)); b.colors['brick']=(0.56,0.34,0.28); b.colors['stone']=(0.62,0.60,0.55)
b.walls(EAVE,mat='wall')
band(b,0.0,0.55,'stone',0.10)  # foundation/basement plinth from nomination
b.gable_roof(EAVE,10.0,hip=True)  # footprint-rooted hipped roof per nomination/photo
panels(b,0,7,0.9,2.5,w=0.95,arch=False,door_at=None)  # edge 0 L=22.3m floor0
panels(b,0,7,3.9,5.5,w=0.95,arch=False,door_at=None)  # edge 0 L=22.3m floor1
panels(b,1,3,0.9,2.5,w=0.95,arch=False,door_at=None)  # edge 1 L=11.3m floor0
panels(b,1,3,3.9,5.5,w=0.95,arch=False,door_at=None)  # edge 1 L=11.3m floor1
panels(b,2,4,0.9,2.5,w=0.95,arch=False,door_at=None)  # edge 2 L=14.7m floor0
panels(b,2,4,3.9,5.5,w=0.95,arch=False,door_at=None)  # edge 2 L=14.7m floor1
panels(b,3,2,0.9,2.5,w=0.95,arch=False,door_at=None)  # edge 3 L=7.6m floor0
panels(b,3,2,3.9,5.5,w=0.95,arch=False,door_at=None)  # edge 3 L=7.6m floor1
panels(b,4,2,0.9,2.5,w=0.95,arch=False,door_at=1)  # edge 4 L=5.3m floor0
panels(b,4,2,3.9,5.5,w=0.95,arch=False,door_at=None)  # edge 4 L=5.3m floor1
panels(b,5,2,0.9,2.5,w=0.95,arch=False,door_at=None)  # edge 5 L=6.8m floor0
panels(b,5,2,3.9,5.5,w=0.95,arch=False,door_at=None)  # edge 5 L=6.8m floor1
panels(b,6,2,0.9,2.5,w=0.95,arch=False,door_at=None)  # edge 6 L=5.2m floor0
panels(b,6,2,3.9,5.5,w=0.95,arch=False,door_at=None)  # edge 6 L=5.2m floor1
panels(b,7,1,0.9,2.5,w=0.95,arch=False,door_at=None)  # edge 7 L=2.8m floor0
panels(b,7,1,3.9,5.5,w=0.95,arch=False,door_at=None)  # edge 7 L=2.8m floor1
panels(b,8,2,0.9,2.5,w=0.95,arch=False,door_at=None)  # edge 8 L=7.0m floor0
panels(b,8,2,3.9,5.5,w=0.95,arch=False,door_at=None)  # edge 8 L=7.0m floor1
panels(b,9,2,0.9,2.5,w=0.95,arch=False,door_at=None)  # edge 9 L=6.8m floor0
panels(b,9,2,3.9,5.5,w=0.95,arch=False,door_at=None)  # edge 9 L=6.8m floor1
panels(b,10,3,0.9,2.5,w=0.95,arch=False,door_at=None)  # edge 10 L=10.3m floor0
panels(b,10,3,3.9,5.5,w=0.95,arch=False,door_at=None)  # edge 10 L=10.3m floor1
panels(b,11,3,0.9,2.5,w=0.95,arch=False,door_at=None)  # edge 11 L=9.0m floor0
panels(b,11,3,3.9,5.5,w=0.95,arch=False,door_at=None)  # edge 11 L=9.0m floor1
panels(b,12,3,0.9,2.5,w=0.95,arch=False,door_at=None)  # edge 12 L=9.7m floor0
panels(b,12,3,3.9,5.5,w=0.95,arch=False,door_at=None)  # edge 12 L=9.7m floor1
panels(b,13,4,0.9,2.5,w=0.95,arch=False,door_at=None)  # edge 13 L=12.5m floor0
panels(b,13,4,3.9,5.5,w=0.95,arch=False,door_at=None)  # edge 13 L=12.5m floor1
# bespoke features from nomination/photo: Cunha farmstead 14 contributing: main 2-story Queen Anne house hip+intersecting gables corbelled branded chimney, wrap porch balcony, boxed bay, cook house/garages/water tower/outbuildings
porch_cols(b,FRONT,width_frac=0.6,h=3.0,depth=1.8,ncols=5); bay(b,FRONT,t=0.7,w=2.6,depth=0.95,h0=0.3,h1=3.2); bay(b,FRONT,t=0.7,w=2.6,depth=0.95,h0=3.55,h1=6.2)
# render1 fix: compared render1 vs nomination photo/text; largest discrepancy corrected -- gablet(b,FRONT,t=0.5,w=3.4,h0=6.2,h=10.0); chimney_at(b,b.cx+4,b.cy,11.0,s=1.0)
gablet(b,FRONT,t=0.5,w=3.4,h0=6.2,h=10.0); chimney_at(b,b.cx+4,b.cy,11.0,s=1.0)
# independent reviewer (tranche26, did not sculpt): wrap porch/bay narrowed, chimney total corrected, azimuth to front; held confirmed (504m2 farmstead complex)
finish(b,EAVE,TOTAL,['Cunha farmstead 14 contributing: main 2-story Queen Anne house hip+intersecting gables corbelled branded chimney, wrap porch balcony, boxed bay, cook house/garages/water tower/outbuildings; footprint 504m2 merged complex','Queue footprint 504m2 height 4.1892008781433105 floors None score 48.6 front edge 4 (73deg)'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain','Render iteration in REVIEW','Colours inferred where nomination photos are B&W','HELD: footprint-merged: 504m2/31x31m covers farmstead complex of 14 contributing buildings'],materials=None,held=True,held_reason='footprint-merged: 504m2/31x31m covers farmstead complex of 14 contributing buildings',mismatch='footprint-merged: 504m2/31x31m covers farmstead complex of 14 contributing buildings',az=AZ,height_note='Eave/total from nomination stories/form + photo, checked vs Overture height')
