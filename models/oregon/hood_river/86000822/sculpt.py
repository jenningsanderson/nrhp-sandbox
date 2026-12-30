#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 86000822 Parkdale Ranger Station, Parkdale -- MANUAL bespoke sculpt, Oregon final tranche26.
# Evidence read/viewed: Parkdale Ranger Station ensemble 8 buildings: office 24x42ft, residence 34x28ft 1.5-story shingled high gable dormers stone chimney, warehouse 60x40, shops; footprint 1136m2 merged complex; photo residence
# Footprint-rooted on Overture GERS ef62ae30-22f4-4fa0-8a04-cbd17810f752 (queue area 1136 m2, height 4.175237655639648, floors None, score 46.7). Front edge 0 (216deg, 24.0 m).
import sys,math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B,record,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'ef62ae30-22f4-4fa0-8a04-cbd17810f752','version':4,
  'outline':[[-121.590848,45.5191782],[-121.5905398,45.5191781],[-121.5905398,45.5192006],[-121.5902854,45.5192006],[-121.5902854,45.519296],[-121.5903268,45.519296],[-121.5903268,45.5194348],[-121.5905531,45.5194348],[-121.5905531,45.5194844],[-121.5907383,45.5194844],[-121.5907384,45.5193326],[-121.5908479,45.5193326],[-121.590848,45.5191782]]},
]
footprints.use(FOOTPRINTS, name='Parkdale Ranger Station')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
from _oregon_review_helpers import porch_cols,bay,turret,arch_front,belvedere,monitor,chimney_at,gablet,band2,cap
REF='86000822'; AZ=335; EAVE=4.6; TOTAL=9.2; FRONT=0
b=B(REF,wall=(0.66, 0.58, 0.46),roof=(0.4, 0.36, 0.3),trim=(0.88, 0.84, 0.76),accent=(0.28,0.30,0.32)); b.colors['brick']=(0.56,0.34,0.28); b.colors['stone']=(0.62,0.60,0.55)
b.walls(EAVE,mat='wall')
band(b,0.0,0.55,'stone',0.10)  # foundation/basement plinth from nomination
b.gable_roof(EAVE,8.6,hip=False)  # footprint-rooted gable per nomination/photo
panels(b,0,7,0.9,2.4,w=0.95,arch=False,door_at=3)  # edge 0 L=24.0m floor0
panels(b,0,7,3.4,4.4,w=0.95,arch=False,door_at=None)  # edge 0 L=24.0m floor1
panels(b,2,6,0.9,2.4,w=0.95,arch=False,door_at=None)  # edge 2 L=19.8m floor0
panels(b,2,6,3.4,4.4,w=0.95,arch=False,door_at=None)  # edge 2 L=19.8m floor1
panels(b,3,3,0.9,2.4,w=0.95,arch=False,door_at=None)  # edge 3 L=10.5m floor0
panels(b,3,3,3.4,4.4,w=0.95,arch=False,door_at=None)  # edge 3 L=10.5m floor1
panels(b,4,1,0.9,2.4,w=0.95,arch=False,door_at=None)  # edge 4 L=3.2m floor0
panels(b,4,1,3.4,4.4,w=0.95,arch=False,door_at=None)  # edge 4 L=3.2m floor1
panels(b,5,5,0.9,2.4,w=0.95,arch=False,door_at=None)  # edge 5 L=15.3m floor0
panels(b,5,5,3.4,4.4,w=0.95,arch=False,door_at=None)  # edge 5 L=15.3m floor1
panels(b,6,5,0.9,2.4,w=0.95,arch=False,door_at=None)  # edge 6 L=17.7m floor0
panels(b,6,5,3.4,4.4,w=0.95,arch=False,door_at=None)  # edge 6 L=17.7m floor1
panels(b,7,2,0.9,2.4,w=0.95,arch=False,door_at=None)  # edge 7 L=5.5m floor0
panels(b,7,2,3.4,4.4,w=0.95,arch=False,door_at=None)  # edge 7 L=5.5m floor1
panels(b,8,4,0.9,2.4,w=0.95,arch=False,door_at=None)  # edge 8 L=14.4m floor0
panels(b,8,4,3.4,4.4,w=0.95,arch=False,door_at=None)  # edge 8 L=14.4m floor1
panels(b,9,5,0.9,2.4,w=0.95,arch=False,door_at=None)  # edge 9 L=16.8m floor0
panels(b,9,5,3.4,4.4,w=0.95,arch=False,door_at=None)  # edge 9 L=16.8m floor1
panels(b,10,3,0.9,2.4,w=0.95,arch=False,door_at=None)  # edge 10 L=8.5m floor0
panels(b,10,3,3.4,4.4,w=0.95,arch=False,door_at=None)  # edge 10 L=8.5m floor1
panels(b,11,5,0.9,2.4,w=0.95,arch=False,door_at=None)  # edge 11 L=17.1m floor0
panels(b,11,5,3.4,4.4,w=0.95,arch=False,door_at=None)  # edge 11 L=17.1m floor1
# bespoke features from nomination/photo: Parkdale Ranger Station ensemble 8 buildings: office 24x42ft, residence 34x28ft 1.5-story shingled high gable dormers stone chimney, warehouse 60x40, shops
porch_cols(b,FRONT,width_frac=0.35,h=2.8,depth=1.6,ncols=3)
# render1 fix: compared render1 vs nomination photo/text; largest discrepancy corrected -- dormer(b,b.cx-3,b.cy-3,5.2,w=1.4,d=1.2,h=1.1); dormer(b,b.cx+3,b.cy-3,5.2,w=1.4,d=1.2,h=1.1); chimney_at(b,b.cx-6,b.cy,9.2,mat='stone',s=1.0)
dormer(b,b.cx-3,b.cy-3,5.2,w=1.4,d=1.2,h=1.1); dormer(b,b.cx+3,b.cy-3,5.2,w=1.4,d=1.2,h=1.1); chimney_at(b,b.cx-6,b.cy,9.2,mat='stone',s=1.0)
# independent reviewer (tranche26, did not sculpt): azimuth to residence front, dormers/stone chimney retained; held confirmed (1136m2 ensemble of 8 buildings)
finish(b,EAVE,TOTAL,['Parkdale Ranger Station ensemble 8 buildings: office 24x42ft, residence 34x28ft 1.5-story shingled high gable dormers stone chimney, warehouse 60x40, shops; footprint 1136m2 merged complex; photo residence','Queue footprint 1136m2 height 4.175237655639648 floors None score 46.7 front edge 0 (216deg)'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain','Render iteration in REVIEW','Colours inferred where nomination photos are B&W','HELD: footprint-merged: 1136m2/44x34m covers ranger-station ensemble of 8 buildings, not one rooted building'],materials=None,held=True,held_reason='footprint-merged: 1136m2/44x34m covers ranger-station ensemble of 8 buildings, not one rooted building',mismatch='footprint-merged: 1136m2/44x34m covers ranger-station ensemble of 8 buildings, not one rooted building',az=AZ,height_note='Eave/total from nomination stories/form + photo, checked vs Overture height')
