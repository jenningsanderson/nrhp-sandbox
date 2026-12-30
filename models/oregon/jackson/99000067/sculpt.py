#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 99000067 Beeson--Foss Ranch, Talent -- MANUAL bespoke sculpt, Oregon tranche25.
# Evidence read/viewed: Beeson-Foss ranch house, Queen Anne/Italianate vernacular weatherboard, cross gables, porch, bay; historic photo front, model matched house only in ranch complex
# Footprint-rooted on Overture GERS b433bcfd-0b7b-48d0-8575-5108877d6aa5 (queue area 124 m2, height 5.5459675788879395, floors None, score 77.4). Front edge 1 (S, 13.5 m).
import sys,math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B,record,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'b433bcfd-0b7b-48d0-8575-5108877d6aa5','version':2,
  'outline':[[-122.7930051,42.2342285],[-122.7929672,42.2341505],[-122.7928136,42.2341918],[-122.7928515,42.2342697],[-122.7930051,42.2342285]]},
]
footprints.use(FOOTPRINTS, name='Beeson--Foss Ranch')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF='99000067'; AZ=35; EAVE=6.2; TOTAL=9.6; FRONT=1
b=B(REF,wall=(0.84, 0.8, 0.7),roof=(0.34, 0.31, 0.28),trim=(0.90,0.86,0.76),accent=(0.28,0.30,0.32)); b.colors['brick']=(0.56,0.34,0.28); b.colors['stone']=(0.62,0.60,0.55)
b.walls(EAVE,mat='wall')
band(b,0.0,0.55,'stone',0.10)  # foundation/basement plinth from nomination
b.gable_roof(EAVE,TOTAL,hip=False)  # footprint-rooted gable (render1 prism overhung on diagonal plans)
panels(b,0,3,0.85,2.65,w=0.95,arch=False,door_at=None)  # edge 0 L=9.2m floor0
panels(b,0,3,3.95,5.75,w=0.95,arch=False,door_at=None)  # edge 0 L=9.2m floor1
panels(b,1,4,0.85,2.65,w=0.95,arch=False,door_at=2)  # edge 1 L=13.5m floor0
panels(b,1,4,3.95,5.75,w=0.95,arch=False,door_at=None)  # edge 1 L=13.5m floor1
panels(b,2,3,0.85,2.65,w=0.95,arch=False,door_at=None)  # edge 2 L=9.2m floor0
panels(b,2,3,3.95,5.75,w=0.95,arch=False,door_at=None)  # edge 2 L=9.2m floor1
panels(b,3,4,0.85,2.65,w=0.95,arch=False,door_at=None)  # edge 3 L=13.5m floor0
panels(b,3,4,3.95,5.75,w=0.95,arch=False,door_at=None)  # edge 3 L=13.5m floor1
# render1 fix: cross-gable/porch weak; gablet, porch and bay added, complex caveat in gaps
from _oregon_review_helpers import porch_cols,bay,turret,arch_front,belvedere,monitor,chimney_at,gablet,band2,cap
porch_cols(b,FRONT,width_frac=0.62,h=2.90,depth=2.0,ncols=4)
bay(b,FRONT,t=0.72,w=2.8,depth=1.0,h0=0.3,h1=3.40)
gablet(b,FRONT,t=0.5,w=3.60,h0=5.50,h=9.95)
# Independent reviewer fix (tranche25, separate agent): porch narrowed, bay lowered to 1-story box window, cross-gable reduced
finish(b,EAVE,TOTAL,['Beeson-Foss ranch house, Queen Anne/Italianate vernacular weatherboard, cross gables, porch, bay; historic photo front, model matched house only in ranch complex','Queue footprint 124m2 height 5.5459675788879395 floors None score 77.4 front edge 1 (S)'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW', 'Colours inferred where nomination photos are B&W', 'Complex/estate: only matched building modelled, other contributing resources not in packet'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form + photo, checked vs Overture height')
