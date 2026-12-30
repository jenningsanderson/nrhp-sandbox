#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 83002160 Cooley, George C., House, Brownsville -- MANUAL bespoke sculpt, Oregon tranche29 (final29).
# Evidence read/viewed: 1.5st gable box-construction house 20x42ft, full-length hip porch chamfered posts, weatherboard wood shingle roof; photo gable front porch
# Footprint-rooted on Overture GERS 2752302a-aa5b-430b-b76d-d5e0bf3e874a (queue area 149 m2, height 4.002435207366943, floors None, score 34.0). Front edge 2 (15.2 m).
import sys,math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B,record,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'2752302a-aa5b-430b-b76d-d5e0bf3e874a','version':2,
  'outline':[[-122.9827156,44.3849821],[-122.9829071,44.3849843],[-122.9829091,44.3848962],[-122.9827176,44.3848939],[-122.9827156,44.3849821]]},
]
footprints.use(FOOTPRINTS, name='Cooley, George C., House')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
from _oregon_review_helpers import porch_cols,bay,turret,arch_front,belvedere,monitor,chimney_at,gablet,band2,cap
REF='83002160'; AZ=-31; EAVE=4.0; TOTAL=7.4; FRONT=2
b=B(REF,wall=(0.9, 0.88, 0.82),roof=(0.38, 0.35, 0.32),trim=(0.90,0.86,0.76),accent=(0.28,0.30,0.32)); b.colors['brick']=(0.56,0.34,0.28); b.colors['stone']=(0.62,0.60,0.55)
b.walls(EAVE,mat='wall')
band(b,0.0,0.55,'stone',0.10)  # foundation plinth from nomination
b.gable_roof(EAVE,TOTAL,hip=False)
panels(b,0,4,0.85,2.40,w=0.95,arch=False)  # edge 0 L=15.2m floor0
panels(b,1,3,0.85,2.40,w=0.95,arch=False)  # edge 1 L=9.7m floor0
panels(b,2,4,0.85,2.40,w=0.95,arch=False,door_at=2)  # edge 2 L=15.2m floor0
panels(b,3,3,0.85,2.40,w=0.95,arch=False)  # edge 3 L=9.8m floor0
porch_cols(b,FRONT,width_frac=0.9,h=2.7,depth=2.0,ncols=5)  # principal feature(s) from Section 7/photo
# render1 fix: compared vs nomination photo; added/emphasised gablet feature(s) from Section 7/photo; azimuth flipped to photo front (features were on far side in render1)
# reviewer: gablet removed; chimney_at(b,b.cx,b.cy-3,8.0)
# Independent reviewer fix (tranche29, separate agent): held confirmed; invented dormer gablet removed (photo plain gable + full hip porch), azimuth 3/4
finish(b,EAVE,TOTAL,['1.5st gable box-construction house 20x42ft, full-length hip porch chamfered posts, weatherboard wood shingle roof; photo gable front porch','Queue footprint 149m2 height 4.002435207366943 floors None score 34.0 front edge 2'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW', 'Colours inferred where nomination photos are B&W', 'HELD: Footprint 149m2 vs 20x42ft (78m2) house; merges sheds/additions, needs rematch'],materials=None,held=True,held_reason='Footprint 149m2 vs 20x42ft (78m2) house; merges sheds/additions, needs rematch',mismatch='footprint-mismatch',az=AZ,height_note='Eave/total from nomination stories/form + photo, checked vs Overture height')
