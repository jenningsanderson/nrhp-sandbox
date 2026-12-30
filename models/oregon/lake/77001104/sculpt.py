#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 77001104 Post and King Saloon, Lakeview -- MANUAL bespoke sculpt, Oregon tranche29 (final29).
# Evidence read/viewed: Late Italianate 2st brick saloon, belt courses segmental 1/1 sash, arcaded front entrance flanked windows, brick parapet entablature; photo arcade front
# Footprint-rooted on Overture GERS f71db2ea-6ec4-4b40-8116-903b4551f3db (queue area 428 m2, height None, floors None, score 34.2). Front edge 1 (30.9 m).
import sys,math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B,record,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'f71db2ea-6ec4-4b40-8116-903b4551f3db','version':2,
  'outline':[[-120.3450699,42.1905187],[-120.3450712,42.1906431],[-120.3454462,42.1906408],[-120.3454449,42.1905165],[-120.3450956,42.1905186],[-120.3450837,42.1905186],[-120.3450699,42.1905187]]},
]
footprints.use(FOOTPRINTS, name='Post and King Saloon')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
from _oregon_review_helpers import porch_cols,bay,turret,arch_front,belvedere,monitor,chimney_at,gablet,band2,cap
REF='77001104'; AZ=60; EAVE=7.6; TOTAL=8.4; FRONT=1
b=B(REF,wall=(0.58, 0.36, 0.3),roof=(0.36, 0.33, 0.31),trim=(0.90,0.86,0.76),accent=(0.28,0.30,0.32)); b.colors['brick']=(0.56,0.34,0.28); b.colors['stone']=(0.62,0.60,0.55)
b.walls(EAVE,mat='wall')
band(b,0.0,0.55,'stone',0.10)  # foundation plinth from nomination
b.flat_roof(EAVE); cap(b,EAVE+0.02)
panels(b,0,4,0.85,2.40,w=0.95,arch=True)  # edge 0 L=13.8m floor0
panels(b,0,4,4.35,5.90,w=0.95,arch=True)  # edge 0 L=13.8m floor1
panels(b,1,9,0.85,2.40,w=1.15,arch=True,door_at=4)  # edge 1 L=30.9m floor0
panels(b,1,9,4.35,5.90,w=1.15,arch=True)  # edge 1 L=30.9m floor1
panels(b,2,4,0.85,2.40,w=0.95,arch=True)  # edge 2 L=13.7m floor0
panels(b,2,4,4.35,5.90,w=0.95,arch=True)  # edge 2 L=13.7m floor1
panels(b,3,8,0.85,2.40,w=1.15,arch=True)  # edge 3 L=28.8m floor0
panels(b,3,8,4.35,5.90,w=1.15,arch=True)  # edge 3 L=28.8m floor1
# reviewer: arch moved to east front; band2(b,7.1,7.7,'trim',0.18)  # principal feature(s) from Section 7/photo
# render1 fix: compared vs nomination photo; added/emphasised band2 feature(s) from Section 7/photo
band2(b,3.7,4.05,'trim',0.15); band2(b,6.7,7.0,'trim',0.15)
# Independent reviewer fix (tranche29, separate agent): arcaded front moved from north long side to east front edge0 (Sec7 symmetrically arcaded entrance flanked by windows), belt courses, azimuth to front
arch_front(b,0,t=0.5,w=2.2,h0=0.1,h1=3.6); arch_front(b,0,t=0.22,w=1.6,h0=0.1,h1=3.4); arch_front(b,0,t=0.78,w=1.6,h0=0.1,h1=3.4); band2(b,3.7,4.05,'accent',0.15); band2(b,6.9,7.3,'accent',0.15)
finish(b,EAVE,TOTAL,['Late Italianate 2st brick saloon, belt courses segmental 1/1 sash, arcaded front entrance flanked windows, brick parapet entablature; photo arcade front','Queue footprint 428m2 height None floors None score 34.2 front edge 1'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW', 'Colours inferred where nomination photos are B&W'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form + photo, checked vs Overture height')
