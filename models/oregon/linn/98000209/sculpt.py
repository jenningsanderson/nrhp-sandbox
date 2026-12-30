#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 98000209 United Presbyterian Church of Shedd, Shedd -- MANUAL bespoke sculpt, Oregon final tranche26.
# Evidence read/viewed: Cruciform Gothic church ~40ft square, intersecting gables wood shingles, drop siding, NW entry tower open belfry pyramidal steeple 45ft, lancet stained glass, decorative bargeboards; photo west
# Footprint-rooted on Overture GERS 74431d78-a9b0-4951-b0d3-6a2cef61a52e (queue area 178 m2, height 4.802867412567139, floors None, score 34.6). Front edge 1 (270deg, 13.2 m).
import sys,math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B,record,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'74431d78-a9b0-4951-b0d3-6a2cef61a52e','version':2,
  'outline':[[-123.10995,44.460526],[-123.110119,44.460526],[-123.110119,44.460407],[-123.10995,44.460407],[-123.10995,44.460526]]},
]
footprints.use(FOOTPRINTS, name='United Presbyterian Church of Shedd')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
from _oregon_review_helpers import porch_cols,bay,turret,arch_front,belvedere,monitor,chimney_at,gablet,band2,cap
REF='98000209'; AZ=245; EAVE=4.8; TOTAL=13.8; FRONT=1
b=B(REF,wall=(0.9, 0.88, 0.84),roof=(0.46, 0.42, 0.38),trim=(0.94, 0.92, 0.88),accent=(0.28,0.30,0.32)); b.colors['brick']=(0.56,0.34,0.28); b.colors['stone']=(0.62,0.60,0.55)
b.walls(EAVE,mat='wall')
band(b,0.0,0.55,'stone',0.10)  # foundation/basement plinth from nomination
b.gable_roof(EAVE,8.6,hip=False)  # footprint-rooted gable per nomination/photo
panels(b,0,4,1.3,3.8,w=1.25,arch=True,door_at=None)  # edge 0 L=13.4m floor0
panels(b,1,4,1.3,3.8,w=1.25,arch=True,door_at=2)  # edge 1 L=13.2m floor0
panels(b,2,4,1.3,3.8,w=1.25,arch=True,door_at=None)  # edge 2 L=13.4m floor0
panels(b,3,4,1.3,3.8,w=1.25,arch=True,door_at=None)  # edge 3 L=13.2m floor0
# bespoke features from nomination/photo: Cruciform Gothic church ~40ft square, intersecting gables wood shingles, drop siding, NW entry tower open belfry pyramidal steeple 45ft, lancet stained glass, decorative bargeboards
turret(b,b.cx-4.5,b.cy+4.5,r=2.0,h=9.2,spire=4.6,n=4)
# render1 fix: compared render1 vs nomination photo/text; largest discrepancy corrected -- gablet(b,FRONT,t=0.55,w=4.2,h0=4.6,h=8.8)
gablet(b,FRONT,t=0.55,w=4.2,h0=4.6,h=8.8)
# independent reviewer (tranche26, did not sculpt): steeple total corrected to Sec7 45ft=13.7m (13.8 modelled; was 8.6), NW tower retained, azimuth to west front
finish(b,EAVE,TOTAL,['Cruciform Gothic church ~40ft square, intersecting gables wood shingles, drop siding, NW entry tower open belfry pyramidal steeple 45ft, lancet stained glass, decorative bargeboards; photo west','Queue footprint 178m2 height 4.802867412567139 floors None score 34.6 front edge 1 (270deg)'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain','Render iteration in REVIEW','Colours inferred where nomination photos are B&W'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form + photo, checked vs Overture height')
