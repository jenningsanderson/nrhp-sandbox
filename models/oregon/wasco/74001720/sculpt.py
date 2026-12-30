#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 74001720 St. Peter's Roman Catholic Church, The Dalles -- MANUAL bespoke sculpt, Oregon final tranche26.
# Evidence read/viewed: Brick Gothic church 100x40ft, 4 side bays buttresses, lancet windows, louvered belfry steeple 176ft cross/weathervane; interior photo + text (exterior form from Sec7)
# Footprint-rooted on Overture GERS 60938c99-d6c2-453c-8f6a-808d1645a083 (queue area 422 m2, height 11.426918029785156, floors None, score 35.1). Front edge 1 (31deg, 25.4 m).
import sys,math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B,record,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'60938c99-d6c2-453c-8f6a-808d1645a083','version':2,
  'outline':[[-121.1874669,45.6027278],[-121.1874455,45.6027503],[-121.1877271,45.6028667],[-121.1877271,45.6028798],[-121.1877834,45.6028751],[-121.1878505,45.6028],[-121.1878344,45.6027653],[-121.1878143,45.6027672],[-121.187534,45.6026499],[-121.1875045,45.6026818],[-121.1874374,45.6026556],[-121.1873999,45.6026987],[-121.1874669,45.6027278]]},
]
footprints.use(FOOTPRINTS, name="St. Peter's Roman Catholic Church")
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
from _oregon_review_helpers import porch_cols,bay,turret,arch_front,belvedere,monitor,chimney_at,gablet,band2,cap
REF='74001720'; AZ=125; EAVE=9.0; TOTAL=53.6; FRONT=1
b=B(REF,wall=(0.56, 0.34, 0.28),roof=(0.36, 0.34, 0.32),trim=(0.84, 0.8, 0.72),accent=(0.28,0.30,0.32)); b.colors['brick']=(0.56,0.34,0.28); b.colors['stone']=(0.62,0.60,0.55)
b.walls(EAVE,mat='wall')
band(b,0.0,0.55,'stone',0.10)  # foundation/basement plinth from nomination
b.gable_roof(EAVE,14.0,hip=False)  # footprint-rooted gable per nomination/photo
panels(b,0,1,1.6,6.4,w=1.25,arch=True,door_at=None)  # edge 0 L=3.0m floor0
panels(b,1,7,1.6,6.4,w=1.1,arch=True,door_at=None)  # edge 1 L=25.4m floor0
panels(b,3,1,1.6,6.4,w=1.25,arch=True,door_at=None)  # edge 3 L=4.4m floor0
panels(b,4,3,1.6,6.4,w=1.25,arch=True,door_at=None)  # edge 4 L=9.8m floor0
panels(b,5,1,1.6,6.4,w=1.25,arch=True,door_at=None)  # edge 5 L=4.0m floor0
panels(b,7,7,1.6,6.4,w=1.1,arch=True,door_at=None)  # edge 7 L=25.4m floor0
panels(b,8,1,1.6,6.4,w=1.25,arch=True,door_at=None)  # edge 8 L=4.2m floor0
panels(b,9,2,1.6,6.4,w=1.25,arch=True,door_at=None)  # edge 9 L=6.0m floor0
panels(b,10,2,1.6,6.4,w=1.25,arch=True,door_at=None)  # edge 10 L=5.6m floor0
panels(b,11,2,1.6,6.4,w=1.25,arch=True,door_at=None)  # edge 11 L=6.1m floor0
# bespoke features from nomination/photo: Brick Gothic church 100x40ft, 4 side bays buttresses, lancet windows, louvered belfry steeple 176ft cross/weathervane
turret(b,13.0,-8.0,r=2.5,h=26.0,spire=27.6,n=8)
# render1 fix: compared render1 vs nomination photo/text; largest discrepancy corrected -- arch_front(b,10,t=0.5,w=2.4,h0=0.2,h1=6.4)
arch_front(b,10,t=0.5,w=2.4,h0=0.2,h1=6.4)
# independent reviewer (tranche26, did not sculpt): steeple moved from nave centre to tower protrusion at east end, totalM corrected to Sec7 176ft=53.6m (was 14.0), entry arch moved off long side to tower face, azimuth to NE side/tower
finish(b,EAVE,TOTAL,['Brick Gothic church 100x40ft, 4 side bays buttresses, lancet windows, louvered belfry steeple 176ft cross/weathervane; interior photo + text (exterior form from Sec7)','Queue footprint 422m2 height 11.426918029785156 floors None score 35.1 front edge 1 (31deg)'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain','Render iteration in REVIEW','Colours inferred where nomination photos are B&W'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form + photo, checked vs Overture height')
