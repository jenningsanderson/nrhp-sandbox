#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 99000942 Spencer, Arthur Champlin, and Margaret Fenton Spencer House, Portland -- MANUAL bespoke sculpt, Oregon tranche29 (final29).
# Evidence read/viewed: Colonial Revival 2.5st wood frame 45ft wide, hip roof dormers, full porch columns, brick chimney; photo hilltop porch front
# Footprint-rooted on Overture GERS 49784c1b-12a7-4217-91aa-d75da6793fc2 (queue area 207 m2, height 7.9, floors 2, score 34.3). Front edge 4 (13.6 m).
import sys,math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B,record,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'49784c1b-12a7-4217-91aa-d75da6793fc2','version':1,
  'outline':[[-122.6966273,45.5106874],[-122.696613,45.5107131],[-122.696665,45.5107258],[-122.6966741,45.510709],[-122.696736,45.5107245],[-122.6967955,45.5106088],[-122.6967435,45.5105951],[-122.6967357,45.5106109],[-122.6966767,45.5105954],[-122.6966689,45.5106112],[-122.696562,45.5105839],[-122.6965232,45.510661],[-122.6966273,45.5106874]]},
]
footprints.use(FOOTPRINTS, name='Spencer, Arthur Champlin, and Margaret Fenton Spencer House')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
from _oregon_review_helpers import porch_cols,bay,turret,arch_front,belvedere,monitor,chimney_at,gablet,band2,cap
REF='99000942'; AZ=-140; EAVE=6.8; TOTAL=10.2; FRONT=4
b=B(REF,wall=(0.9, 0.88, 0.82),roof=(0.34, 0.32, 0.3),trim=(0.90,0.86,0.76),accent=(0.28,0.30,0.32)); b.colors['brick']=(0.56,0.34,0.28); b.colors['stone']=(0.62,0.60,0.55)
b.walls(EAVE,mat='wall')
band(b,0.0,0.55,'stone',0.10)  # foundation plinth from nomination
b.gable_roof(EAVE,TOTAL,hip=True)
panels(b,0,1,0.85,2.40,w=0.95,arch=False)  # edge 0 L=3.1m floor0
panels(b,0,1,3.95,5.50,w=0.95,arch=False)  # edge 0 L=3.1m floor1
panels(b,1,1,0.85,2.40,w=0.95,arch=False)  # edge 1 L=4.3m floor0
panels(b,1,1,3.95,5.50,w=0.95,arch=False)  # edge 1 L=4.3m floor1
panels(b,3,2,0.85,2.40,w=0.95,arch=False)  # edge 3 L=5.1m floor0
panels(b,3,2,3.95,5.50,w=0.95,arch=False)  # edge 3 L=5.1m floor1
panels(b,4,4,0.85,2.40,w=0.95,arch=False,door_at=2)  # edge 4 L=13.6m floor0
panels(b,4,4,3.95,5.50,w=0.95,arch=False)  # edge 4 L=13.6m floor1
panels(b,5,1,0.85,2.40,w=0.95,arch=False)  # edge 5 L=4.3m floor0
panels(b,5,1,3.95,5.50,w=0.95,arch=False)  # edge 5 L=4.3m floor1
panels(b,7,1,0.85,2.40,w=0.95,arch=False)  # edge 7 L=4.9m floor0
panels(b,7,1,3.95,5.50,w=0.95,arch=False)  # edge 7 L=4.9m floor1
panels(b,9,3,0.85,2.40,w=0.95,arch=False)  # edge 9 L=8.9m floor0
panels(b,9,3,3.95,5.50,w=0.95,arch=False)  # edge 9 L=8.9m floor1
panels(b,10,3,0.85,2.40,w=0.95,arch=False)  # edge 10 L=9.0m floor0
panels(b,10,3,3.95,5.50,w=0.95,arch=False)  # edge 10 L=9.0m floor1
panels(b,11,3,0.85,2.40,w=0.95,arch=False)  # edge 11 L=8.6m floor0
panels(b,11,3,3.95,5.50,w=0.95,arch=False)  # edge 11 L=8.6m floor1
porch_cols(b,FRONT,width_frac=0.85,h=3.1,depth=2.2,ncols=6); chimney_at(b,b.cx-4,b.cy,10.8)  # principal feature(s) from Section 7/photo
# render1 fix: compared vs nomination photo; added/emphasised gablet feature(s) from Section 7/photo; azimuth flipped to photo front (features were on far side in render1)
gablet(b,FRONT,t=0.35,w=2.2,h0=6.6,h=9.4); gablet(b,FRONT,t=0.65,w=2.2,h0=6.6,h=9.4)
# Independent reviewer fix (tranche29, separate agent): azimuth flipped to east colonnaded porch front (render2 showed rear), dormers kept
finish(b,EAVE,TOTAL,['Colonial Revival 2.5st wood frame 45ft wide, hip roof dormers, full porch columns, brick chimney; photo hilltop porch front','Queue footprint 207m2 height 7.9 floors 2 score 34.3 front edge 4'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW', 'Colours inferred where nomination photos are B&W'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form + photo, checked vs Overture height')
