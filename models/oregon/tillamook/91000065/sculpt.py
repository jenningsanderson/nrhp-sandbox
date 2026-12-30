#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 91000065 Isom, Mary Frances, Cottage, Nehalem -- MANUAL bespoke sculpt, Oregon tranche29 (final29).
# Evidence read/viewed: Arts&Crafts 1.5st shingled cottage, jerkinhead roof shed dormer, projecting mullioned bay, large hip entry porch, rear gabled wing, stone fireplace; distant coastal photo
# Footprint-rooted on Overture GERS 8567c195-0ec1-4ef0-a51f-2877b03472c2 (queue area 354 m2, height None, floors None, score 34.6). Front edge 1 (13.9 m).
import sys,math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B,record,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'8567c195-0ec1-4ef0-a51f-2877b03472c2','version':1,
  'outline':[[-123.942631,45.728585],[-123.942653,45.728704],[-123.942831,45.728717],[-123.942844,45.72863],[-123.9428186,45.7286275],[-123.9428106,45.7285563],[-123.942768,45.728462],[-123.942705,45.728474],[-123.942701,45.728501],[-123.942606,45.728518],[-123.942631,45.728585]]},
]
footprints.use(FOOTPRINTS, name='Isom, Mary Frances, Cottage')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
from _oregon_review_helpers import porch_cols,bay,turret,arch_front,belvedere,monitor,chimney_at,gablet,band2,cap
REF='91000065'; AZ=144; EAVE=3.6; TOTAL=6.8; FRONT=1
b=B(REF,wall=(0.5, 0.42, 0.34),roof=(0.36, 0.3, 0.25),trim=(0.90,0.86,0.76),accent=(0.28,0.30,0.32)); b.colors['brick']=(0.56,0.34,0.28); b.colors['stone']=(0.62,0.60,0.55)
b.walls(EAVE,mat='wall')
band(b,0.0,0.55,'stone',0.10)  # foundation plinth from nomination
b.gable_roof(EAVE,TOTAL,hip=True)
panels(b,0,4,0.85,2.40,w=0.95,arch=False)  # edge 0 L=13.3m floor0
panels(b,1,4,0.85,2.40,w=0.95,arch=False,door_at=2)  # edge 1 L=13.9m floor0
panels(b,2,3,0.85,2.40,w=0.95,arch=False)  # edge 2 L=9.7m floor0
panels(b,4,2,0.85,2.40,w=0.95,arch=False)  # edge 4 L=7.9m floor0
panels(b,5,3,0.85,2.40,w=0.95,arch=False)  # edge 5 L=10.9m floor0
panels(b,6,1,0.85,2.40,w=0.95,arch=False)  # edge 6 L=5.1m floor0
panels(b,7,1,0.85,2.40,w=0.95,arch=False)  # edge 7 L=3.0m floor0
panels(b,8,2,0.85,2.40,w=0.95,arch=False)  # edge 8 L=7.6m floor0
panels(b,9,2,0.85,2.40,w=0.95,arch=False)  # edge 9 L=7.7m floor0
porch_cols(b,FRONT,width_frac=0.45,h=2.7,depth=2.2,ncols=4); bay(b,FRONT,t=0.5,w=3.4,depth=1.0,h0=0.3,h1=3.2)  # principal feature(s) from Section 7/photo
# render1 fix: compared vs nomination photo; added/emphasised chimney_at feature(s) from Section 7/photo; azimuth flipped to photo front (features were on far side in render1)
chimney_at(b,b.cx+2,b.cy,7.4,s=1.1); gablet(b,FRONT,t=0.5,w=4.4,h0=3.4,h=6.0)
# Independent reviewer fix (tranche29, separate agent): held confirmed; shed dormer widened, stone chimney emphasised
finish(b,EAVE,TOTAL,['Arts&Crafts 1.5st shingled cottage, jerkinhead roof shed dormer, projecting mullioned bay, large hip entry porch, rear gabled wing, stone fireplace; distant coastal photo','Queue footprint 354m2 height None floors None score 34.6 front edge 1'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW', 'Colours inferred where nomination photos are B&W', 'HELD: Footprint 354m2 vs 1307sqft cottage living area; merges decks/terraces or adjacent volume, needs rematch'],materials=None,held=True,held_reason='Footprint 354m2 vs 1307sqft cottage living area; merges decks/terraces or adjacent volume, needs rematch',mismatch='footprint-mismatch',az=AZ,height_note='Eave/total from nomination stories/form + photo, checked vs Overture height')
