#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 92000662 US Coast Guard Station--Umpqua River, Administration and Equipment Buildings, Winchester Bay -- MANUAL bespoke sculpt, Oregon final tranche26.
# Evidence read/viewed: Colonial Revival Administration/Crew Quarters 2.5-story +1-story wings, shingled, gable roofs red wood shingles dormers arched multi-pane, shutters, front portico balcony; equipment building separate south (not in this footprint, caveat)
# Footprint-rooted on Overture GERS fb454b96-371c-4e32-8171-b2764101a6f6 (queue area 240 m2, height 5.9843034744262695, floors None, score 35.0). Front edge 2 (268deg, 9.5 m).
import sys,math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B,record,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'fb454b96-371c-4e32-8171-b2764101a6f6','version':3,
  'outline':[[-124.1980363,43.6638715],[-124.1980683,43.6638784],[-124.1980862,43.6638339],[-124.1981205,43.6637515],[-124.1981102,43.6637493],[-124.1980982,43.6637467],[-124.1981142,43.6637078],[-124.19804,43.6636919],[-124.1980229,43.6637336],[-124.1979847,43.6637253],[-124.1979739,43.6637515],[-124.197954,43.6637472],[-124.1979411,43.6637781],[-124.1979283,43.6638097],[-124.1979435,43.6638129],[-124.1979303,43.6638449],[-124.1979632,43.6638519],[-124.1979428,43.6639016],[-124.1980173,43.6639177],[-124.1980363,43.6638715]]},
]
footprints.use(FOOTPRINTS, name='US Coast Guard Station--Umpqua River, Administration and Equipment Buildings')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
from _oregon_review_helpers import porch_cols,bay,turret,arch_front,belvedere,monitor,chimney_at,gablet,band2,cap
REF='92000662'; AZ=228; EAVE=6.8; TOTAL=11.0; FRONT=2
b=B(REF,wall=(0.86, 0.84, 0.78),roof=(0.58, 0.34, 0.28),trim=(0.92, 0.9, 0.84),accent=(0.28,0.30,0.32)); b.colors['brick']=(0.56,0.34,0.28); b.colors['stone']=(0.62,0.60,0.55)
b.walls(EAVE,mat='wall')
band(b,0.0,0.55,'stone',0.10)  # foundation/basement plinth from nomination
b.gable_roof(EAVE,10.4,hip=False)  # footprint-rooted gable per nomination/photo
panels(b,0,1,0.9,2.4,w=1.25,arch=True,door_at=None)  # edge 0 L=2.7m floor0
panels(b,0,1,3.8,5.4,w=1.25,arch=True,door_at=None)  # edge 0 L=2.7m floor1
panels(b,1,2,0.9,2.4,w=1.25,arch=True,door_at=None)  # edge 1 L=5.1m floor0
panels(b,1,2,3.8,5.4,w=1.25,arch=True,door_at=None)  # edge 1 L=5.1m floor1
panels(b,2,3,0.9,2.4,w=1.25,arch=True,door_at=1)  # edge 2 L=9.5m floor0
panels(b,2,3,3.8,5.4,w=1.25,arch=True,door_at=None)  # edge 2 L=9.5m floor1
panels(b,5,1,0.9,2.4,w=1.25,arch=True,door_at=None)  # edge 5 L=4.5m floor0
panels(b,5,1,3.8,5.4,w=1.25,arch=True,door_at=None)  # edge 5 L=4.5m floor1
panels(b,6,2,0.9,2.4,w=1.25,arch=True,door_at=None)  # edge 6 L=6.2m floor0
panels(b,6,2,3.8,5.4,w=1.25,arch=True,door_at=None)  # edge 6 L=6.2m floor1
panels(b,7,1,0.9,2.4,w=1.25,arch=True,door_at=None)  # edge 7 L=4.8m floor0
panels(b,7,1,3.8,5.4,w=1.25,arch=True,door_at=None)  # edge 7 L=4.8m floor1
panels(b,8,1,0.9,2.4,w=1.25,arch=True,door_at=None)  # edge 8 L=3.2m floor0
panels(b,8,1,3.8,5.4,w=1.25,arch=True,door_at=None)  # edge 8 L=3.2m floor1
panels(b,9,1,0.9,2.4,w=1.25,arch=True,door_at=None)  # edge 9 L=3.0m floor0
panels(b,9,1,3.8,5.4,w=1.25,arch=True,door_at=None)  # edge 9 L=3.0m floor1
panels(b,11,1,0.9,2.4,w=1.25,arch=True,door_at=None)  # edge 11 L=3.6m floor0
panels(b,11,1,3.8,5.4,w=1.25,arch=True,door_at=None)  # edge 11 L=3.6m floor1
panels(b,12,1,0.9,2.4,w=1.25,arch=True,door_at=None)  # edge 12 L=3.6m floor0
panels(b,12,1,3.8,5.4,w=1.25,arch=True,door_at=None)  # edge 12 L=3.6m floor1
panels(b,14,1,0.9,2.4,w=1.25,arch=True,door_at=None)  # edge 14 L=3.7m floor0
panels(b,14,1,3.8,5.4,w=1.25,arch=True,door_at=None)  # edge 14 L=3.7m floor1
panels(b,15,1,0.9,2.4,w=1.25,arch=True,door_at=None)  # edge 15 L=2.8m floor0
panels(b,15,1,3.8,5.4,w=1.25,arch=True,door_at=None)  # edge 15 L=2.8m floor1
panels(b,16,2,0.9,2.4,w=1.25,arch=True,door_at=None)  # edge 16 L=5.7m floor0
panels(b,16,2,3.8,5.4,w=1.25,arch=True,door_at=None)  # edge 16 L=5.7m floor1
panels(b,17,2,0.9,2.4,w=1.25,arch=True,door_at=None)  # edge 17 L=6.3m floor0
panels(b,17,2,3.8,5.4,w=1.25,arch=True,door_at=None)  # edge 17 L=6.3m floor1
panels(b,18,2,0.9,2.4,w=1.25,arch=True,door_at=None)  # edge 18 L=5.3m floor0
panels(b,18,2,3.8,5.4,w=1.25,arch=True,door_at=None)  # edge 18 L=5.3m floor1
# bespoke features from nomination/photo: Colonial Revival Administration/Crew Quarters 2.5-story +1-story wings, shingled, gable roofs red wood shingles dormers arched multi-pane, shutters, front portico balcony
porch_cols(b,FRONT,width_frac=0.5,h=3.2,depth=2.0,ncols=4)
# render1 fix: compared render1 vs nomination photo/text; largest discrepancy corrected -- dormer(b,b.cx-3,b.cy+3,7.4,w=1.3,d=1.2,h=1.1,yaw=3.14159); dormer(b,b.cx+3,b.cy+3,7.4,w=1.3,d=1.2,h=1.1,yaw=3.14159); chimney_at(b,b.cx-5,b.cy,11.0)
dormer(b,b.cx-3,b.cy+3,7.4,w=1.3,d=1.2,h=1.1,yaw=3.14159); dormer(b,b.cx+3,b.cy+3,7.4,w=1.3,d=1.2,h=1.1,yaw=3.14159); chimney_at(b,b.cx-5,b.cy,11.0)
# independent reviewer (tranche26, did not sculpt): front dormer raised into roof slope (was buried), portico retained, azimuth to front; equipment building separate south, not in footprint (caveat retained)
dormer(b,b.cx,b.cy+4.5,7.6,w=1.3,d=1.2,h=1.1,yaw=3.14159)
finish(b,EAVE,TOTAL,['Colonial Revival Administration/Crew Quarters 2.5-story +1-story wings, shingled, gable roofs red wood shingles dormers arched multi-pane, shutters, front portico balcony; equipment building separate south (not in this footprint, caveat)','Queue footprint 240m2 height 5.9843034744262695 floors None score 35.0 front edge 2 (268deg)'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain','Render iteration in REVIEW','Colours inferred where nomination photos are B&W'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form + photo, checked vs Overture height')
