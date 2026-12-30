#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 05001540 Miller, Fred O., House, Portland -- MANUAL bespoke sculpt, Oregon tranche29 (final29).
# Evidence read/viewed: Colonial Revival 2st+attic clapboard 48x43ft, shallow hip roof gable dormers, colossal Ionic portico double columns, brick chimney; photo white portico
# Footprint-rooted on Overture GERS 79e13f61-5898-4db3-a399-30116867894b (queue area 285 m2, height 4.1, floors None, score 34.4). Front edge 13 (10.9 m).
import sys,math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B,record,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'79e13f61-5898-4db3-a399-30116867894b','version':1,
  'outline':[[-122.6415342,45.5392917],[-122.6416051,45.5392912],[-122.6416041,45.5392154],[-122.6416652,45.539215],[-122.6416645,45.539167],[-122.6416056,45.5391673],[-122.6416052,45.539137],[-122.641555,45.5391373],[-122.6415547,45.5391168],[-122.6414749,45.5391173],[-122.6414751,45.5391365],[-122.6414186,45.5391369],[-122.6414187,45.5391494],[-122.6413878,45.5391496],[-122.6413891,45.5392479],[-122.641419,45.5392477],[-122.6414192,45.5392627],[-122.6415338,45.539262],[-122.6415342,45.5392917]]},
]
footprints.use(FOOTPRINTS, name='Miller, Fred O., House')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
from _oregon_review_helpers import porch_cols,bay,turret,arch_front,belvedere,monitor,chimney_at,gablet,band2,cap
REF='05001540'; AZ=-30; EAVE=7.4; TOTAL=10.6; FRONT=13
b=B(REF,wall=(0.92, 0.9, 0.85),roof=(0.34, 0.32, 0.3),trim=(0.90,0.86,0.76),accent=(0.28,0.30,0.32)); b.colors['brick']=(0.56,0.34,0.28); b.colors['stone']=(0.62,0.60,0.55)
b.walls(EAVE,mat='wall')
band(b,0.0,0.55,'stone',0.10)  # foundation plinth from nomination
b.gable_roof(EAVE,TOTAL,hip=True)
panels(b,0,2,0.85,2.40,w=0.95,arch=False)  # edge 0 L=5.5m floor0
panels(b,0,2,4.25,5.80,w=0.95,arch=False)  # edge 0 L=5.5m floor1
panels(b,1,2,0.85,2.40,w=0.95,arch=False)  # edge 1 L=8.4m floor0
panels(b,1,2,4.25,5.80,w=0.95,arch=False)  # edge 1 L=8.4m floor1
panels(b,2,1,0.85,2.40,w=0.95,arch=False)  # edge 2 L=4.8m floor0
panels(b,2,1,4.25,5.80,w=0.95,arch=False)  # edge 2 L=4.8m floor1
panels(b,3,2,0.85,2.40,w=0.95,arch=False)  # edge 3 L=5.3m floor0
panels(b,3,2,4.25,5.80,w=0.95,arch=False)  # edge 3 L=5.3m floor1
panels(b,4,1,0.85,2.40,w=0.95,arch=False)  # edge 4 L=4.6m floor0
panels(b,4,1,4.25,5.80,w=0.95,arch=False)  # edge 4 L=4.6m floor1
panels(b,5,1,0.85,2.40,w=0.95,arch=False)  # edge 5 L=3.3m floor0
panels(b,5,1,4.25,5.80,w=0.95,arch=False)  # edge 5 L=3.3m floor1
panels(b,6,1,0.85,2.40,w=0.95,arch=False)  # edge 6 L=3.9m floor0
panels(b,6,1,4.25,5.80,w=0.95,arch=False)  # edge 6 L=3.9m floor1
panels(b,8,2,0.85,2.40,w=0.95,arch=False)  # edge 8 L=6.2m floor0
panels(b,8,2,4.25,5.80,w=0.95,arch=False)  # edge 8 L=6.2m floor1
panels(b,10,1,0.85,2.40,w=0.95,arch=False)  # edge 10 L=4.4m floor0
panels(b,10,1,4.25,5.80,w=0.95,arch=False)  # edge 10 L=4.4m floor1
panels(b,13,3,0.85,2.40,w=0.95,arch=False,door_at=1)  # edge 13 L=10.9m floor0
panels(b,13,3,4.25,5.80,w=0.95,arch=False)  # edge 13 L=10.9m floor1
panels(b,16,3,0.85,2.40,w=0.95,arch=False)  # edge 16 L=8.9m floor0
panels(b,16,3,4.25,5.80,w=0.95,arch=False)  # edge 16 L=8.9m floor1
panels(b,17,1,0.85,2.40,w=0.95,arch=False)  # edge 17 L=3.3m floor0
panels(b,17,1,4.25,5.80,w=0.95,arch=False)  # edge 17 L=3.3m floor1
# reviewer: portico moved to south front  # principal feature(s) from Section 7/photo
# render1 fix: compared vs nomination photo; added/emphasised chimney_at feature(s) from Section 7/photo
chimney_at(b,b.cx+5,b.cy,11.2); band2(b,7.0,7.45,'trim',0.16)
# Independent reviewer fix (tranche29, separate agent): colossal Ionic portico + attic dormer moved from east side edge to south front edge8 (Sec7 south facade 48ft), azimuth to south front
porch_cols(b,8,width_frac=0.92,h=7.2,depth=2.6,ncols=4)
for _x in (-2.2,-0.7,0.8,2.3): b.box('trim',_x,-11.2,0.3,7.2,0.45,0.45)  # reviewer: colossal Ionic columns at photo scale
b.box('trim',0.05,-11.2,7.2,7.65,6.4,0.6)  # reviewer: portico entablature gablet(b,8,t=0.5,w=2.6,h0=7.2,h=10.2)
finish(b,EAVE,TOTAL,['Colonial Revival 2st+attic clapboard 48x43ft, shallow hip roof gable dormers, colossal Ionic portico double columns, brick chimney; photo white portico','Queue footprint 285m2 height 4.1 floors None score 34.4 front edge 13'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW', 'Colours inferred where nomination photos are B&W'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form + photo, checked vs Overture height')
