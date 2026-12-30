#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 84002940 Astoria City Hall, Astoria -- MANUAL bespoke sculpt, Oregon tranche25.
# Evidence read/viewed: 2st Colonial Revival Astoria City Hall 87x67ft, stone base, weatherboard, truncated hip roof barrel dormers, 5-bay west front corner pavilions pilasters, entablature parapet, columned porch; photo west front
# Footprint-rooted on Overture GERS 1d0acf9d-6330-4d1d-938c-bc4ac98e57ba (queue area 597 m2, height 11.079014778137207, floors None, score 75.0). Front edge 10 (W, 12.9 m).
import sys,math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B,record,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'1d0acf9d-6330-4d1d-938c-bc4ac98e57ba','version':2,
  'outline':[[-123.8252481,46.1882432],[-123.8252537,46.1883031],[-123.825267,46.188443],[-123.8252719,46.188495],[-123.8253662,46.1884907],[-123.8253652,46.1884797],[-123.8254683,46.188475],[-123.8254694,46.188486],[-123.8255619,46.1884818],[-123.8255548,46.1884068],[-123.8255391,46.1884075],[-123.8255281,46.1882912],[-123.8255437,46.1882905],[-123.825538,46.18823],[-123.8254387,46.1882345],[-123.8254396,46.1882433],[-123.8253493,46.1882474],[-123.8253485,46.1882386],[-123.8252481,46.1882432]]},
]
footprints.use(FOOTPRINTS, name='Astoria City Hall')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF='84002940'; AZ=305; EAVE=8.8; TOTAL=11.6; FRONT=10
b=B(REF,wall=(0.8, 0.74, 0.62),roof=(0.38, 0.36, 0.34),trim=(0.90,0.86,0.76),accent=(0.28,0.30,0.32)); b.colors['brick']=(0.56,0.34,0.28); b.colors['stone']=(0.62,0.60,0.55)
b.walls(EAVE,mat='wall')
band(b,0.0,0.55,'stone',0.10)  # foundation/basement plinth from nomination
b.gable_roof(EAVE,TOTAL,hip=True)  # footprint-rooted hip (render1 prism overhung on diagonal plans)
panels(b,0,2,0.85,2.75,w=0.95,arch=False,door_at=None)  # edge 0 L=6.6m floor0
panels(b,0,2,5.25,7.15,w=0.95,arch=False,door_at=None)  # edge 0 L=6.6m floor1
panels(b,1,5,0.85,2.75,w=0.95,arch=False,door_at=None)  # edge 1 L=15.5m floor0
panels(b,1,5,5.25,7.15,w=0.95,arch=False,door_at=None)  # edge 1 L=15.5m floor1
panels(b,2,2,0.85,2.75,w=0.95,arch=False,door_at=None)  # edge 2 L=5.8m floor0
panels(b,2,2,5.25,7.15,w=0.95,arch=False,door_at=None)  # edge 2 L=5.8m floor1
panels(b,3,2,0.85,2.75,w=0.95,arch=False,door_at=None)  # edge 3 L=7.3m floor0
panels(b,3,2,5.25,7.15,w=0.95,arch=False,door_at=None)  # edge 3 L=7.3m floor1
panels(b,5,2,0.85,2.75,w=0.95,arch=False,door_at=None)  # edge 5 L=8.0m floor0
panels(b,5,2,5.25,7.15,w=0.95,arch=False,door_at=None)  # edge 5 L=8.0m floor1
panels(b,7,2,0.85,2.75,w=0.95,arch=False,door_at=None)  # edge 7 L=7.1m floor0
panels(b,7,2,5.25,7.15,w=0.95,arch=False,door_at=None)  # edge 7 L=7.1m floor1
panels(b,8,2,0.85,2.75,w=0.95,arch=False,door_at=None)  # edge 8 L=8.3m floor0
panels(b,8,2,5.25,7.15,w=0.95,arch=False,door_at=None)  # edge 8 L=8.3m floor1
panels(b,10,4,0.85,2.75,w=0.95,arch=False,door_at=2)  # edge 10 L=12.9m floor0
panels(b,10,4,5.25,7.15,w=0.95,arch=False,door_at=None)  # edge 10 L=12.9m floor1
panels(b,12,2,0.85,2.75,w=0.95,arch=False,door_at=None)  # edge 12 L=6.7m floor0
panels(b,12,2,5.25,7.15,w=0.95,arch=False,door_at=None)  # edge 12 L=6.7m floor1
panels(b,13,2,0.85,2.75,w=0.95,arch=False,door_at=None)  # edge 13 L=7.7m floor0
panels(b,13,2,5.25,7.15,w=0.95,arch=False,door_at=None)  # edge 13 L=7.7m floor1
panels(b,15,2,0.85,2.75,w=0.95,arch=False,door_at=None)  # edge 15 L=7.0m floor0
panels(b,15,2,5.25,7.15,w=0.95,arch=False,door_at=None)  # edge 15 L=7.0m floor1
panels(b,17,2,0.85,2.75,w=0.95,arch=False,door_at=None)  # edge 17 L=7.8m floor0
panels(b,17,2,5.25,7.15,w=0.95,arch=False,door_at=None)  # edge 17 L=7.8m floor1
# render1 fix: portico/entablature weak; columns, bands and dormer added
from _oregon_review_helpers import porch_cols,bay,turret,arch_front,belvedere,monitor,chimney_at,gablet,band2,cap
porch_cols(b,FRONT,width_frac=0.40,h=3.60,depth=2.2,ncols=4)  # reviewer: entry porch, not 2-story colonnade
band2(b,8.25,8.68,'trim',0.20)
band2(b,4.22,4.58,'accent',0.16)
dormer(b,-7.08,2.46,9.00,w=2.6,d=1.45,h=1.6,yaw=0.066)
dormer(b,-6.71,-3.20,9.00,w=2.6,d=1.45,h=1.6,yaw=0.066)
# Independent reviewer fix (tranche25, separate agent): colossal porch columns reduced to entry porch + balcony, entablature/parapet band, barrel dormer enlarged
band2(b,8.35,9.15,'trim',0.24)  # reviewer: entablature + paneled parapet
bay(b,FRONT,t=0.5,w=4.60,depth=1.6,h0=3.65,h1=4.35,mat='trim')  # reviewer: porch balustrade/balcony
finish(b,EAVE,TOTAL,['2st Colonial Revival Astoria City Hall 87x67ft, stone base, weatherboard, truncated hip roof barrel dormers, 5-bay west front corner pavilions pilasters, entablature parapet, columned porch; photo west front','Queue footprint 597m2 height 11.079014778137207 floors None score 75.0 front edge 10 (W)'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW', 'Colours inferred where nomination photos are B&W'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form + photo, checked vs Overture height')
