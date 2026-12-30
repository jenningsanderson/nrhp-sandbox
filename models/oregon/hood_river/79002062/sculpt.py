#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 79002062 Oak Grove Schoolhouse, Hood River -- MANUAL bespoke sculpt, Oregon final tranche26.
# Evidence read/viewed: 2-story school 50x100ft, hipped roof, cornice 25ft, bell-tower cupola 50ft, arched brick lintels, large window walls; photo side/front
# Footprint-rooted on Overture GERS 1c726033-26cb-44aa-9226-38b7222d39f3 (queue area 538 m2, height 7.8724751472473145, floors None, score 45.0). Front edge 0 (93deg, 31.3 m).
import sys,math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B,record,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'1c726033-26cb-44aa-9226-38b7222d39f3','version':2,
  'outline':[[-121.586382,45.660613],[-121.586364,45.660896],[-121.586583,45.660903],[-121.586601,45.66062],[-121.586382,45.660613]]},
]
footprints.use(FOOTPRINTS, name='Oak Grove Schoolhouse')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
from _oregon_review_helpers import porch_cols,bay,turret,arch_front,belvedere,monitor,chimney_at,gablet,band2,cap
REF='79002062'; AZ=62; EAVE=7.6; TOTAL=15.2; FRONT=0
b=B(REF,wall=(0.82, 0.78, 0.7),roof=(0.4, 0.36, 0.32),trim=(0.9, 0.87, 0.8),accent=(0.28,0.30,0.32)); b.colors['brick']=(0.56,0.34,0.28); b.colors['stone']=(0.62,0.60,0.55)
b.walls(EAVE,mat='wall')
band(b,0.0,0.55,'stone',0.10)  # foundation/basement plinth from nomination
b.gable_roof(EAVE,10.5,hip=True)  # footprint-rooted hipped roof per nomination/photo
panels(b,0,9,1.0,3.0,w=1.1,arch=True,door_at=4)  # edge 0 L=31.3m floor0
panels(b,0,9,4.6,6.8,w=1.1,arch=True,door_at=None)  # edge 0 L=31.3m floor1
panels(b,1,5,1.0,3.0,w=1.25,arch=True,door_at=None)  # edge 1 L=17.1m floor0
panels(b,1,5,4.6,6.8,w=1.25,arch=True,door_at=None)  # edge 1 L=17.1m floor1
panels(b,2,9,1.0,3.0,w=1.1,arch=True,door_at=None)  # edge 2 L=31.3m floor0
panels(b,2,9,4.6,6.8,w=1.1,arch=True,door_at=None)  # edge 2 L=31.3m floor1
panels(b,3,5,1.0,3.0,w=1.25,arch=True,door_at=None)  # edge 3 L=17.1m floor0
panels(b,3,5,4.6,6.8,w=1.25,arch=True,door_at=None)  # edge 3 L=17.1m floor1
# bespoke features from nomination/photo: 2-story school 50x100ft, hipped roof, cornice 25ft, bell-tower cupola 50ft, arched brick lintels, large window walls
belvedere(b,b.cx,b.cy,w=3.0,d=3.0,h0=10.4,h=13.6)
# render1 fix: compared render1 vs nomination photo/text; largest discrepancy corrected -- band2(b,3.6,4.0,'brick',0.14); band2(b,7.25,7.65,'trim',0.18)
band2(b,3.6,4.0,'brick',0.14); band2(b,7.25,7.65,'trim',0.18)
# independent reviewer (tranche26, did not sculpt): bell-tower cupola raised to Sec7 50ft (15.2m total; cornice 25ft eave retained), spurious chimney removed, cornice band added, azimuth to front
finish(b,EAVE,TOTAL,['2-story school 50x100ft, hipped roof, cornice 25ft, bell-tower cupola 50ft, arched brick lintels, large window walls; photo side/front','Queue footprint 538m2 height 7.8724751472473145 floors None score 45.0 front edge 0 (93deg)'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain','Render iteration in REVIEW','Colours inferred where nomination photos are B&W'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form + photo, checked vs Overture height')
