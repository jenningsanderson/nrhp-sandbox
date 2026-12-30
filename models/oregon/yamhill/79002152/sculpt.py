#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 79002152 Bunn, John Marion, House, Yamhill -- MANUAL bespoke sculpt, Oregon tranche29 (final29).
# Evidence read/viewed: Mansard-roof 2st shiplap house, dormers, corner turret-like bay, side porch decks; photo east facade mansard+dormers
# Footprint-rooted on Overture GERS 62d9ce3d-cbe8-4330-b646-86f5f5d607c5 (queue area 55 m2, height 2.8321385383605957, floors None, score 34.5). Front edge 1 (8.9 m).
import sys,math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B,record,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'62d9ce3d-cbe8-4330-b646-86f5f5d607c5','version':2,
  'outline':[[-123.1893638,45.3390192],[-123.189443,45.339019],[-123.1894425,45.3389387],[-123.1893634,45.338939],[-123.1893638,45.3390192]]},
]
footprints.use(FOOTPRINTS, name='Bunn, John Marion, House')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
from _oregon_review_helpers import porch_cols,bay,turret,arch_front,belvedere,monitor,chimney_at,gablet,band2,cap
REF='79002152'; AZ=-120; EAVE=3.4; TOTAL=7.6; FRONT=1
b=B(REF,wall=(0.9, 0.88, 0.82),roof=(0.26, 0.24, 0.26),trim=(0.90,0.86,0.76),accent=(0.28,0.30,0.32)); b.colors['brick']=(0.56,0.34,0.28); b.colors['stone']=(0.62,0.60,0.55)
b.walls(EAVE,mat='wall')
band(b,0.0,0.55,'stone',0.10)  # foundation plinth from nomination
b.gable_roof(EAVE,TOTAL,hip=True)
panels(b,0,2,0.85,2.40,w=0.95,arch=False)  # edge 0 L=6.2m floor0
panels(b,1,3,0.85,2.40,w=0.95,arch=False,door_at=1)  # edge 1 L=8.9m floor0
panels(b,2,2,0.85,2.40,w=0.95,arch=False)  # edge 2 L=6.2m floor0
panels(b,3,3,0.85,2.40,w=0.95,arch=False)  # edge 3 L=8.9m floor0
turret(b,b.cx+2.2,b.cy+2.2,r=1.4,h=6.0,spire=2.0); porch_cols(b,FRONT,width_frac=0.55,h=2.7,depth=1.8,ncols=4)  # principal feature(s) from Section 7/photo
# render1 fix: compared vs nomination photo; added/emphasised gablet feature(s) from Section 7/photo
gablet(b,FRONT,t=0.3,w=1.6,h0=3.4,h=6.0); gablet(b,FRONT,t=0.7,w=1.6,h0=3.4,h=6.0)
# Independent reviewer fix (tranche29, separate agent): held confirmed; turret spire lowered to mansard scale, azimuth to east facade
finish(b,EAVE,TOTAL,['Mansard-roof 2st shiplap house, dormers, corner turret-like bay, side porch decks; photo east facade mansard+dormers','Queue footprint 55m2 height 2.8321385383605957 floors None score 34.5 front edge 1'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW', 'Colours inferred where nomination photos are B&W', 'HELD: Footprint 55m2 6x9m fragment vs large mansard house in photo/text; fragment only, needs rematch'],materials=None,held=True,held_reason='Footprint 55m2 6x9m fragment vs large mansard house in photo/text; fragment only, needs rematch',mismatch='footprint-mismatch',az=AZ,height_note='Eave/total from nomination stories/form + photo, checked vs Overture height')
