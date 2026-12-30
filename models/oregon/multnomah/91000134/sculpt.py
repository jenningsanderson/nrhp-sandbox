#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 91000134 Swigert, Ernest G., House, Portland -- MANUAL bespoke sculpt, Oregon tranche29 (final29).
# Evidence read/viewed: Colonial Revival 2.5st weatherboard, bilateral symmetry, gable roof+dormers, fanlight, brick chimneys, shutters, central portico; photo west front+garage wing
# Footprint-rooted on Overture GERS 6ff6efce-ee2d-483b-87b5-a18321882fb4 (queue area 246 m2, height 6.5, floors 2, score 34.7). Front edge 9 (14.2 m).
import sys,math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B,record,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'6ff6efce-ee2d-483b-87b5-a18321882fb4','version':1,
  'outline':[[-122.7133997,45.5280553],[-122.7134013,45.5280971],[-122.7133342,45.5280984],[-122.7133338,45.5281361],[-122.7133453,45.5281373],[-122.713344,45.5281521],[-122.7133464,45.5281642],[-122.7133675,45.5281652],[-122.7133705,45.5281934],[-122.7135241,45.5281945],[-122.7135249,45.5280664],[-122.7134999,45.5280668],[-122.7134973,45.5279981],[-122.7133879,45.5279989],[-122.7133863,45.5280556],[-122.7133997,45.5280553]]},
]
footprints.use(FOOTPRINTS, name='Swigert, Ernest G., House')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
from _oregon_review_helpers import porch_cols,bay,turret,arch_front,belvedere,monitor,chimney_at,gablet,band2,cap
REF='91000134'; AZ=-120; EAVE=6.2; TOTAL=9.4; FRONT=9
b=B(REF,wall=(0.82, 0.8, 0.72),roof=(0.36, 0.33, 0.3),trim=(0.90,0.86,0.76),accent=(0.28,0.30,0.32)); b.colors['brick']=(0.56,0.34,0.28); b.colors['stone']=(0.62,0.60,0.55)
b.walls(EAVE,mat='wall')
band(b,0.0,0.55,'stone',0.10)  # foundation plinth from nomination
b.gable_roof(EAVE,TOTAL,hip=False)
panels(b,0,1,0.85,2.40,w=0.95,arch=False)  # edge 0 L=4.6m floor0
panels(b,0,1,3.65,5.20,w=0.95,arch=False)  # edge 0 L=4.6m floor1
panels(b,1,2,0.85,2.40,w=0.95,arch=False)  # edge 1 L=5.2m floor0
panels(b,1,2,3.65,5.20,w=0.95,arch=False)  # edge 1 L=5.2m floor1
panels(b,2,1,0.85,2.40,w=0.95,arch=False)  # edge 2 L=4.2m floor0
panels(b,2,1,3.65,5.20,w=0.95,arch=False)  # edge 2 L=4.2m floor1
panels(b,7,1,0.85,2.40,w=0.95,arch=False)  # edge 7 L=3.1m floor0
panels(b,7,1,3.65,5.20,w=0.95,arch=False)  # edge 7 L=3.1m floor1
panels(b,8,4,0.85,2.40,w=0.95,arch=False)  # edge 8 L=12.0m floor0
panels(b,8,4,3.65,5.20,w=0.95,arch=False)  # edge 8 L=12.0m floor1
panels(b,9,4,0.85,2.40,w=0.95,arch=False,door_at=2)  # edge 9 L=14.2m floor0
panels(b,9,4,3.65,5.20,w=0.95,arch=False)  # edge 9 L=14.2m floor1
panels(b,11,2,0.85,2.40,w=0.95,arch=False)  # edge 11 L=7.6m floor0
panels(b,11,2,3.65,5.20,w=0.95,arch=False)  # edge 11 L=7.6m floor1
panels(b,12,3,0.85,2.40,w=0.95,arch=False)  # edge 12 L=8.5m floor0
panels(b,12,3,3.65,5.20,w=0.95,arch=False)  # edge 12 L=8.5m floor1
panels(b,13,2,0.85,2.40,w=0.95,arch=False)  # edge 13 L=6.3m floor0
panels(b,13,2,3.65,5.20,w=0.95,arch=False)  # edge 13 L=6.3m floor1
porch_cols(b,FRONT,width_frac=0.24,h=3.1,depth=1.9,ncols=2); chimney_at(b,b.cx-4,b.cy,10.0)  # principal feature(s) from Section 7/photo
# render1 fix: compared vs nomination photo; added/emphasised gablet feature(s) from Section 7/photo
gablet(b,FRONT,t=0.35,w=1.8,h0=6.0,h=8.4); gablet(b,FRONT,t=0.65,w=1.8,h0=6.0,h=8.4)
# Independent reviewer fix (tranche29, separate agent): azimuth to west front 3/4; second brick chimney, portico emphasised
chimney_at(b,b.cx+4,b.cy,10.0)
finish(b,EAVE,TOTAL,['Colonial Revival 2.5st weatherboard, bilateral symmetry, gable roof+dormers, fanlight, brick chimneys, shutters, central portico; photo west front+garage wing','Queue footprint 246m2 height 6.5 floors 2 score 34.7 front edge 9'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW', 'Colours inferred where nomination photos are B&W'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form + photo, checked vs Overture height')
