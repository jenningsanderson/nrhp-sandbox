#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 90000276 DeHart, Edward J., House, Hood River -- MANUAL bespoke sculpt, Oregon tranche27 (final27).
# Evidence read/viewed: 1907-08 Lakecliff Shingle Style 2.5st T-plan 68x40ft + E extension, jerkinhead roof intersecting front/rear gables wood shingle cladding, multi-pane + leaded front window, massive basalt W chimney, enclosed sun porch + porte-cochere timber poles; photo shingled gables porch
# Footprint-rooted on Overture GERS c85d2ba4-a59e-42fa-b495-81101dfdd612 (queue area 260 m2, height None, floors None, score 45.0). Front edge 2 (S, 20.3 m).
import sys,math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B,record,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'c85d2ba4-a59e-42fa-b495-81101dfdd612','version':1,
  'outline':[[-121.547242,45.713042],[-121.547495,45.712996],[-121.547454,45.712885],[-121.547201,45.71293],[-121.547242,45.713042]]},
]
footprints.use(FOOTPRINTS, name='DeHart, Edward J., House')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF='90000276'; AZ=0; EAVE=6.6; TOTAL=10.6; FRONT=2
b=B(REF,wall=(0.52, 0.44, 0.36),roof=(0.42, 0.36, 0.3),trim=(0.86, 0.8, 0.68),accent=(0.28,0.30,0.32)); b.colors['brick']=(0.56,0.34,0.28); b.colors['stone']=(0.62,0.60,0.55)
b.walls(EAVE,mat='wall')
band(b,0.0,0.55,'stone',0.10)  # foundation/basement plinth from nomination
b.gable_roof(EAVE,TOTAL,hip=False)  # footprint-rooted gable roof
panels(b,0,6,0.85,2.57,w=0.95,arch=False,door_at=None)  # edge 0 L=20.3m floor0
panels(b,0,6,4.15,5.87,w=0.95,arch=False,door_at=None)  # edge 0 L=20.3m floor1
panels(b,1,4,0.85,2.57,w=0.95,arch=False,door_at=None)  # edge 1 L=12.7m floor0
panels(b,1,4,4.15,5.87,w=0.95,arch=False,door_at=None)  # edge 1 L=12.7m floor1
panels(b,2,6,0.85,2.57,w=0.95,arch=False,door_at=3)  # edge 2 L=20.3m floor0
panels(b,2,6,4.15,5.87,w=0.95,arch=False,door_at=None)  # edge 2 L=20.3m floor1
panels(b,3,4,0.85,2.57,w=0.95,arch=False,door_at=None)  # edge 3 L=12.8m floor0
panels(b,3,4,4.15,5.87,w=0.95,arch=False,door_at=None)  # edge 3 L=12.8m floor1
from _oregon_review_helpers import porch_cols,bay,turret,arch_front,belvedere,monitor,chimney_at,gablet,band2,cap
porch_cols(b,FRONT,width_frac=0.55,h=3.0,depth=2.2,ncols=4)
gablet(b,FRONT,t=0.42,w=4.0,h0=6.4,h=10.3)
bay(b,FRONT,t=0.75,w=2.8,depth=1.1,h0=0.3,h1=3.2)
chimney_at(b,-8.5,0.0,11.5,s=1.45)  # render1 fix: massive basalt west chimney
# Independent reviewer fix (tranche27, separate agent): shingle wall darkened, sun-porch glass slab broken by transom rail, massive basalt chimney enlarged, porte-cochere porch widened
bay(b,FRONT,t=0.75,w=2.9,depth=1.2,h0=1.7,h1=1.95,mat='trim')  # reviewer: sun-porch transom rail breaking glass slab
finish(b,EAVE,TOTAL,['1907-08 Lakecliff Shingle Style 2.5st T-plan 68x40ft + E extension, jerkinhead roof intersecting front/rear gables wood shingle cladding, multi-pane + leaded front window, massive basalt W chimney, enclosed sun porch + porte-cochere timber poles; photo shingled gables porch','Queue footprint 260m2 height None floors None score 45.0 front edge 2 (S)'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW', 'Colours inferred where nomination photos are B&W'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form + photo, checked vs Overture height')
