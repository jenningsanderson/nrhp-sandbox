#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 90000845 Anderson, Thomas N., House, Gold Hill -- MANUAL bespoke sculpt, Oregon tranche29 (final29).
# Evidence read/viewed: Queen Anne vernacular brick house, shed wall dormers granite quoins/lintels, south porch spindles beveled posts, octagon vent shingled gable; distant photo brick gable
# Footprint-rooted on Overture GERS 8766b60f-4565-4757-ac58-5d8350f23920 (queue area 202 m2, height 4.305844783782959, floors None, score 34.2). Front edge 5 (22.6 m).
import sys,math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B,record,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'8766b60f-4565-4757-ac58-5d8350f23920','version':3,
  'outline':[[-123.0529742,42.4321255],[-123.0530076,42.4321308],[-123.0529868,42.4322027],[-123.0530048,42.4322055],[-123.0529927,42.4322472],[-123.0530825,42.4322613],[-123.0531403,42.4320615],[-123.0530428,42.4320462],[-123.0530261,42.432104],[-123.0529825,42.4320971],[-123.0529742,42.4321255]]},
]
footprints.use(FOOTPRINTS, name='Anderson, Thomas N., House')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
from _oregon_review_helpers import porch_cols,bay,turret,arch_front,belvedere,monitor,chimney_at,gablet,band2,cap
REF='90000845'; AZ=-42; EAVE=5.8; TOTAL=9.0; FRONT=5
b=B(REF,wall=(0.58, 0.36, 0.3),roof=(0.34, 0.31, 0.29),trim=(0.90,0.86,0.76),accent=(0.28,0.30,0.32)); b.colors['brick']=(0.56,0.34,0.28); b.colors['stone']=(0.62,0.60,0.55)
b.walls(EAVE,mat='wall')
band(b,0.0,0.55,'stone',0.10)  # foundation plinth from nomination
b.gable_roof(EAVE,TOTAL,hip=False)
panels(b,0,1,0.85,2.40,w=0.95,arch=False)  # edge 0 L=2.8m floor0
panels(b,0,1,3.45,5.00,w=0.95,arch=False)  # edge 0 L=2.8m floor1
panels(b,1,2,0.85,2.40,w=0.95,arch=False)  # edge 1 L=8.1m floor0
panels(b,1,2,3.45,5.00,w=0.95,arch=False)  # edge 1 L=8.1m floor1
panels(b,3,1,0.85,2.40,w=0.95,arch=False)  # edge 3 L=4.7m floor0
panels(b,3,1,3.45,5.00,w=0.95,arch=False)  # edge 3 L=4.7m floor1
panels(b,4,2,0.85,2.40,w=0.95,arch=False)  # edge 4 L=7.5m floor0
panels(b,4,2,3.45,5.00,w=0.95,arch=False)  # edge 4 L=7.5m floor1
panels(b,5,7,0.85,2.40,w=1.15,arch=False,door_at=3)  # edge 5 L=22.6m floor0
panels(b,5,7,3.45,5.00,w=1.15,arch=False)  # edge 5 L=22.6m floor1
panels(b,6,2,0.85,2.40,w=0.95,arch=False)  # edge 6 L=8.2m floor0
panels(b,6,2,3.45,5.00,w=0.95,arch=False)  # edge 6 L=8.2m floor1
panels(b,7,2,0.85,2.40,w=0.95,arch=False)  # edge 7 L=6.5m floor0
panels(b,7,2,3.45,5.00,w=0.95,arch=False)  # edge 7 L=6.5m floor1
panels(b,8,1,0.85,2.40,w=0.95,arch=False)  # edge 8 L=3.7m floor0
panels(b,8,1,3.45,5.00,w=0.95,arch=False)  # edge 8 L=3.7m floor1
panels(b,9,1,0.85,2.40,w=0.95,arch=False)  # edge 9 L=3.2m floor0
panels(b,9,1,3.45,5.00,w=0.95,arch=False)  # edge 9 L=3.2m floor1
# reviewer: porch/gable moved to south front  # principal feature(s) from Section 7/photo
# render1 fix: compared vs nomination photo; added/emphasised band2 feature(s) from Section 7/photo
band2(b,0.0,0.6,'stone',0.16); chimney_at(b,b.cx+3,b.cy-3,9.6)
# Independent reviewer fix (tranche29, separate agent): porch + gable moved from west long side to south front edge6 (Sec7 south elevation, 67x28ft T-plan), shed wall dormers added, azimuth to south front
porch_cols(b,6,width_frac=0.62,h=2.8,depth=1.9,ncols=4); gablet(b,6,t=0.5,w=2.4,h0=5.2,h=8.6); bay(b,6,t=0.25,w=1.8,depth=0.6,h0=4.2,h1=5.4,mat='wall'); bay(b,6,t=0.75,w=1.8,depth=0.6,h0=4.2,h1=5.4,mat='wall')
finish(b,EAVE,TOTAL,['Queen Anne vernacular brick house, shed wall dormers granite quoins/lintels, south porch spindles beveled posts, octagon vent shingled gable; distant photo brick gable','Queue footprint 202m2 height 4.305844783782959 floors None score 34.2 front edge 5'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW', 'Colours inferred where nomination photos are B&W'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form + photo, checked vs Overture height')
