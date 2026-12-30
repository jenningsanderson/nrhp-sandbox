#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 03000420 Rosenfeld, Walter, Estate, Oregon City -- MANUAL bespoke sculpt, Oregon tranche25.
# Evidence read/viewed: English Arts & Crafts Rosenfeld estate house, roof-dominated upper stories, stucco, cedar shake steep roof, massive uncoursed stone chimney flanking recessed entry, half-timber brick entry; photo front
# Footprint-rooted on Overture GERS a44cccb8-30ad-4288-b0d1-8105364e38e8 (queue area 208 m2, height 10.6, floors None, score 60.8). Front edge 6 (S, 12.7 m).
import sys,math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B,record,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'a44cccb8-30ad-4288-b0d1-8105364e38e8','version':1,
  'outline':[[-122.5476159,45.3956456],[-122.5477013,45.3956786],[-122.5477154,45.3956605],[-122.5477585,45.3956771],[-122.5477948,45.3956304],[-122.5477542,45.3956147],[-122.5477652,45.3956005],[-122.5476225,45.3955455],[-122.5476128,45.395558],[-122.5475723,45.3955424],[-122.5474998,45.3956356],[-122.5475951,45.3956723],[-122.5476159,45.3956456]]},
]
footprints.use(FOOTPRINTS, name='Rosenfeld, Walter, Estate')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF='03000420'; AZ=10; EAVE=6.4; TOTAL=10.6; FRONT=6
b=B(REF,wall=(0.84, 0.8, 0.72),roof=(0.4, 0.34, 0.28),trim=(0.90,0.86,0.76),accent=(0.28,0.30,0.32)); b.colors['brick']=(0.56,0.34,0.28); b.colors['stone']=(0.62,0.60,0.55)
b.walls(EAVE,mat='wall')
band(b,0.0,0.55,'stone',0.10)  # foundation/basement plinth from nomination
b.gable_roof(EAVE,TOTAL,hip=False)  # footprint-rooted gable (render1 prism overhung on diagonal plans)
panels(b,0,2,0.85,2.09,w=0.95,arch=False,door_at=None)  # edge 0 L=7.6m floor0
panels(b,0,2,2.98,4.22,w=0.95,arch=False,door_at=None)  # edge 0 L=7.6m floor1
panels(b,0,2,5.12,6.05,w=0.95,arch=True,door_at=None)  # edge 0 L=7.6m floor2
panels(b,2,1,0.85,2.09,w=0.95,arch=False,door_at=None)  # edge 2 L=3.8m floor0
panels(b,2,1,2.98,4.22,w=0.95,arch=False,door_at=None)  # edge 2 L=3.8m floor1
panels(b,2,1,5.12,6.05,w=0.95,arch=True,door_at=None)  # edge 2 L=3.8m floor2
panels(b,3,2,0.85,2.09,w=0.95,arch=False,door_at=None)  # edge 3 L=5.9m floor0
panels(b,3,2,2.98,4.22,w=0.95,arch=False,door_at=None)  # edge 3 L=5.9m floor1
panels(b,3,2,5.12,6.05,w=0.95,arch=True,door_at=None)  # edge 3 L=5.9m floor2
panels(b,4,1,0.85,2.09,w=0.95,arch=False,door_at=None)  # edge 4 L=3.6m floor0
panels(b,4,1,2.98,4.22,w=0.95,arch=False,door_at=None)  # edge 4 L=3.6m floor1
panels(b,4,1,5.12,6.05,w=0.95,arch=True,door_at=None)  # edge 4 L=3.6m floor2
panels(b,6,4,0.85,2.09,w=0.95,arch=False,door_at=2)  # edge 6 L=12.7m floor0
panels(b,6,4,2.98,4.22,w=0.95,arch=False,door_at=None)  # edge 6 L=12.7m floor1
panels(b,6,4,5.12,6.05,w=0.95,arch=True,door_at=None)  # edge 6 L=12.7m floor2
panels(b,8,1,0.85,2.09,w=0.95,arch=False,door_at=None)  # edge 8 L=3.6m floor0
panels(b,8,1,2.98,4.22,w=0.95,arch=False,door_at=None)  # edge 8 L=3.6m floor1
panels(b,8,1,5.12,6.05,w=0.95,arch=True,door_at=None)  # edge 8 L=3.6m floor2
panels(b,9,3,0.85,2.09,w=0.95,arch=False,door_at=None)  # edge 9 L=11.8m floor0
panels(b,9,3,2.98,4.22,w=0.95,arch=False,door_at=None)  # edge 9 L=11.8m floor1
panels(b,9,3,5.12,6.05,w=0.95,arch=True,door_at=None)  # edge 9 L=11.8m floor2
panels(b,10,2,0.85,2.09,w=0.95,arch=False,door_at=None)  # edge 10 L=8.5m floor0
panels(b,10,2,2.98,4.22,w=0.95,arch=False,door_at=None)  # edge 10 L=8.5m floor1
panels(b,10,2,5.12,6.05,w=0.95,arch=True,door_at=None)  # edge 10 L=8.5m floor2
panels(b,11,1,0.85,2.09,w=0.95,arch=False,door_at=None)  # edge 11 L=3.4m floor0
panels(b,11,1,2.98,4.22,w=0.95,arch=False,door_at=None)  # edge 11 L=3.4m floor1
panels(b,11,1,5.12,6.05,w=0.95,arch=True,door_at=None)  # edge 11 L=3.4m floor2
# render1 fix: massive stone chimney absent; chimney, arch entry and gablet added
from _oregon_review_helpers import porch_cols,bay,turret,arch_front,belvedere,monitor,chimney_at,gablet,band2,cap
chimney_at(b,4.31,-0.20,11.30,mat='stone',s=1.60)  # reviewer: massive basalt chimney
arch_front(b,FRONT,t=0.5,w=2.20,h0=0.15,h1=3.40)
gablet(b,FRONT,t=0.5,w=3.60,h0=5.70,h=10.95)
dormer(b,-3.59,-1.97,5.85,w=1.25,d=1.35,h=1.25,yaw=1.072)
dormer(b,1.32,-4.65,5.85,w=1.25,d=1.35,h=1.25,yaw=1.072)
# Independent reviewer fix (tranche25, separate agent): massive stone chimney enlarged, recessed entry arch reduced, gable reduced, azimuth to front
finish(b,EAVE,TOTAL,['English Arts & Crafts Rosenfeld estate house, roof-dominated upper stories, stucco, cedar shake steep roof, massive uncoursed stone chimney flanking recessed entry, half-timber brick entry; photo front','Queue footprint 208m2 height 10.6 floors None score 60.8 front edge 6 (S)'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW', 'Colours inferred where nomination photos are B&W', 'Complex/estate: only matched building modelled, other contributing resources not in packet'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form + photo, checked vs Overture height')
