#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 74001722 Tualatin Academy, Forest Grove -- MANUAL bespoke sculpt, Oregon final tranche28.
# Evidence read/viewed: 1850 Old College Hall 20x45ft 2-story frame, clapboard, hipped roof, octagonal louvered belfry bracketed cornice, regular 12/12 sash 2 bays ends, open porches east/west; photos front/side
# Footprint-rooted on Overture GERS d266e9de-3e87-4f60-81da-fe1f073e5e55 (queue area 897 m2, height 11.582905769348145, floors None, score 45.0). Front edge 3 (W, 15.6 m).
# HELD: Footprint 897m2 bbox22x43m vs 20x45ft hall (84m2); merges campus buildings, needs rematch
import sys,math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B,record,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'d266e9de-3e87-4f60-81da-fe1f073e5e55','version':3,
  'outline':[[-123.1093292,45.5211272],[-123.109581,45.52113],[-123.109581,45.5209972],[-123.1096047,45.5209972],[-123.1096047,45.5208561],[-123.109585,45.5208561],[-123.109581,45.5207399],[-123.1093213,45.5207371],[-123.1093292,45.5211272]]},
]
footprints.use(FOOTPRINTS, name='Tualatin Academy')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
from _oregon_review_helpers import porch_cols,bay,turret,arch_front,belvedere,monitor,chimney_at,gablet,band2,cap
REF='74001722'; AZ=-70; EAVE=6.6; TOTAL=11.6; FRONT=3
b=B(REF,wall=(0.9, 0.88, 0.83),roof=(0.38, 0.35, 0.32),trim=(0.96, 0.95, 0.92),accent=(0.25,0.28,0.32)); b.colors['brick']=(0.56,0.34,0.28); b.colors['stone']=(0.62,0.60,0.55)
b.walls(EAVE,mat='wall')
band(b,0.0,0.55,'stone',0.10)  # foundation plinth
b.gable_roof(EAVE,TOTAL,hip=True)  # hipped roof, footprint-rooted
panels(b,0,6,0.92,2.71,w=0.95,arch=False,door_at=None)  # edge 0 L=19.6m floor0
panels(b,0,6,4.22,6.01,w=0.95,arch=False,door_at=None)  # edge 0 L=19.6m floor1
panels(b,1,4,0.92,2.71,w=0.95,arch=False,door_at=None)  # edge 1 L=14.7m floor0
panels(b,1,4,4.22,6.01,w=0.95,arch=False,door_at=None)  # edge 1 L=14.7m floor1
panels(b,3,5,0.92,2.71,w=0.95,arch=False,door_at=2)  # edge 3 L=15.6m floor0
panels(b,3,5,4.22,6.01,w=0.95,arch=False,door_at=None)  # edge 3 L=15.6m floor1
panels(b,5,4,0.92,2.71,w=0.95,arch=False,door_at=None)  # edge 5 L=12.8m floor0
panels(b,5,4,4.22,6.01,w=0.95,arch=False,door_at=None)  # edge 5 L=12.8m floor1
panels(b,6,6,0.92,2.71,w=0.95,arch=False,door_at=None)  # edge 6 L=20.3m floor0
panels(b,6,6,4.22,6.01,w=0.95,arch=False,door_at=None)  # edge 6 L=20.3m floor1
panels(b,7,13,0.92,2.71,w=0.95,arch=False,door_at=None)  # edge 7 L=43.1m floor0
panels(b,7,13,4.22,6.01,w=0.95,arch=False,door_at=None)  # edge 7 L=43.1m floor1
# render1 fix: belfry underscaled vs photo; enlarged belvedere
belvedere(b,b.cx,b.cy,w=2.60,d=2.60,h0=10.20,h=12.30)  # belfry/cupola
porch_cols(b,FRONT,width_frac=0.45,h=3.00,depth=1.90,ncols=4)
band2(b,6.05,6.55,'trim',off=0.18)  # cornice/belt course
# independent review fix: octagonal belfry enlarged/lowered onto hip ridge (was floating underscaled), west porch narrowed; held confirmed (campus merged footprint vs 30x60ft hall)
finish(b,EAVE,TOTAL,['1850 Old College Hall 20x45ft 2-story frame, clapboard, hipped roof, octagonal louvered belfry bracketed cornice, regular 12/12 sash 2 bays ends, open porches east/west; photos front/side', 'Queue footprint 897m2 height 11.582905769348145 floors None score 45.0 front edge 3 (W)'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW', 'Colours inferred where nomination photos are B&W'],materials=None,held=True,held_reason='Footprint 897m2 bbox22x43m vs 20x45ft hall (84m2); merges campus buildings, needs rematch',mismatch='footprint-mismatch',az=AZ,height_note='Eave/total from nomination stories/form + photo, checked vs Overture height')
