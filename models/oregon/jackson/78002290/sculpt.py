#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 78002290 Taverner, George, House, Ashland -- MANUAL bespoke sculpt, Oregon final tranche28.
# Evidence read/viewed: 1904 two-story house 36x40ft, round NW turret conical roof, clapboard ground/shingle upper, complex hip+gambrel roof, ashlar foundation, NW entry porch ashlar columns+deck, oriel, sleeping porch south; photos NW turret
# Footprint-rooted on Overture GERS d83b33a3-b4db-4730-bf9d-01ffd9bb5cf6 (queue area 146 m2, height None, floors None, score 45.0). Front edge 5 (NW, 13.9 m).
import sys,math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B,record,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'d83b33a3-b4db-4730-bf9d-01ffd9bb5cf6','version':3,
  'outline':[[-122.7003183,42.1893489],[-122.7003458,42.1893595],[-122.7003205,42.1893955],[-122.7003669,42.1894134],[-122.7003471,42.1894415],[-122.7004137,42.1894673],[-122.7004918,42.1893563],[-122.7003513,42.1893021],[-122.7003183,42.1893489]]},
]
footprints.use(FOOTPRINTS, name='Taverner, George, House')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
from _oregon_review_helpers import porch_cols,bay,turret,arch_front,belvedere,monitor,chimney_at,gablet,band2,cap
REF='78002290'; AZ=-105; EAVE=6.4; TOTAL=10.2; FRONT=5
b=B(REF,wall=(0.72, 0.62, 0.5),roof=(0.36, 0.33, 0.3),trim=(0.9, 0.86, 0.78),accent=(0.25,0.28,0.32)); b.colors['brick']=(0.56,0.34,0.28); b.colors['stone']=(0.62,0.60,0.55)
b.walls(EAVE,mat='wall')
band(b,0.0,0.55,'stone',0.10)  # foundation plinth
b.gable_roof(EAVE,TOTAL,hip=True)  # hipped roof, footprint-rooted
panels(b,1,1,0.90,2.62,w=0.95,arch=False,door_at=None)  # edge 1 L=4.5m floor0
panels(b,1,1,4.10,5.82,w=0.95,arch=False,door_at=None)  # edge 1 L=4.5m floor1
panels(b,2,1,0.90,2.62,w=0.95,arch=False,door_at=None)  # edge 2 L=4.3m floor0
panels(b,2,1,4.10,5.82,w=0.95,arch=False,door_at=None)  # edge 2 L=4.3m floor1
panels(b,3,1,0.90,2.62,w=0.95,arch=False,door_at=None)  # edge 3 L=3.5m floor0
panels(b,3,1,4.10,5.82,w=0.95,arch=False,door_at=None)  # edge 3 L=3.5m floor1
panels(b,4,2,0.90,2.62,w=0.95,arch=False,door_at=None)  # edge 4 L=6.2m floor0
panels(b,4,2,4.10,5.82,w=0.95,arch=False,door_at=None)  # edge 4 L=6.2m floor1
panels(b,5,4,0.90,2.62,w=0.95,arch=False,door_at=2)  # edge 5 L=13.9m floor0
panels(b,5,4,4.10,5.82,w=0.95,arch=False,door_at=None)  # edge 5 L=13.9m floor1
panels(b,6,4,0.90,2.62,w=0.95,arch=False,door_at=None)  # edge 6 L=13.0m floor0
panels(b,6,4,4.10,5.82,w=0.95,arch=False,door_at=None)  # edge 6 L=13.0m floor1
panels(b,7,2,0.90,2.62,w=0.95,arch=False,door_at=None)  # edge 7 L=5.8m floor0
panels(b,7,2,4.10,5.82,w=0.95,arch=False,door_at=None)  # edge 7 L=5.8m floor1
# render1 fix: turret cone too small; enlarged turret and porch deck
_a,_c=b.edges()[FRONT]; turret(b,_a[0],_a[1],r=2.13,h=7.20,spire=3.40,n=10)  # corner turret
porch_cols(b,FRONT,width_frac=0.55,h=3.10,depth=2.40,ncols=2)
bay(b,FRONT,t=0.72,w=1.20,depth=0.40,h0=3.40,h1=5.40)  # west oriel
chimney_at(b,b.cx+1.8,b.cy+0.8,10.70,s=0.90)
# independent review fix: azimuth to NW turret/porch corner; entry porch deck narrowed with ashlar-column scale, protruding bay reduced to west oriel window
finish(b,EAVE,TOTAL,['1904 two-story house 36x40ft, round NW turret conical roof, clapboard ground/shingle upper, complex hip+gambrel roof, ashlar foundation, NW entry porch ashlar columns+deck, oriel, sleeping porch south; photos NW turret', 'Queue footprint 146m2 height None floors None score 45.0 front edge 5 (NW)'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW', 'Colours inferred where nomination photos are B&W'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form + photo, checked vs Overture height')
