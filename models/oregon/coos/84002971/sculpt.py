#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 84002971 Marshfield Hotel, Coos Bay -- MANUAL bespoke sculpt, Oregon final tranche26.
# Evidence read/viewed: 9-story reinforced-concrete Marshfield Hotel ~100x100ft, central tower +3-story rear wing, 7-bay arched facade/north, Ionic pilasters medallions cornice parapet urns; photo tower
# Footprint-rooted on Overture GERS 0a670d11-87b2-4049-a821-fc7731831a1f (queue area 932 m2, height 9.948101043701172, floors 2, score 34.8). Front edge 1 (281deg, 45.1 m).
import sys,math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B,record,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'0a670d11-87b2-4049-a821-fc7731831a1f','version':2,
  'outline':[[-124.2133819,43.3692693],[-124.2135823,43.3692711],[-124.2135911,43.3688636],[-124.2132203,43.3688593],[-124.2132179,43.368988],[-124.2133888,43.3689902],[-124.2133819,43.3692693]]},
]
footprints.use(FOOTPRINTS, name='Marshfield Hotel')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
from _oregon_review_helpers import porch_cols,bay,turret,arch_front,belvedere,monitor,chimney_at,gablet,band2,cap
REF='84002971'; AZ=64; EAVE=27.0; TOTAL=28.6; FRONT=5
b=B(REF,wall=(0.82, 0.78, 0.7),roof=(0.44, 0.42, 0.4),trim=(0.9, 0.87, 0.8),accent=(0.28,0.30,0.32)); b.colors['brick']=(0.56,0.34,0.28); b.colors['stone']=(0.62,0.60,0.55)
_tower=[b.pts[0],b.pts[1],b.pts[2],[0.5,-23.4],b.pts[5]]; _wing=[[0.5,-23.4],b.pts[3],b.pts[4],b.pts[5]]
b.walls(EAVE,mat='wall',pts=_tower); b.walls(11.4,mat='wall',pts=_wing)  # 9-storey tower + 3-storey rear wing stepping
band(b,0.0,0.55,'stone',0.10)  # foundation/basement plinth from nomination
[_tower and b.tri('roof',b.P(_tower[1],EAVE),b.P(_tower[k],EAVE),b.P(_tower[k+1],EAVE)) for k in range(2,len(_tower)-1)]; b.walls(11.75,11.4,'roof',_wing); [_wing and b.tri('roof',b.P(_wing[0],11.4),b.P(_wing[k],11.4),b.P(_wing[k+1],11.4)) for k in range(1,len(_wing)-1)]  # tower parapet roof + wing roof step
panels(b,0,5,0.5,3.6,w=1.25,arch=True,door_at=None)  # edge 0 L=16.2m floor0
panels(b,0,5,5.0,7.4,w=1.25,arch=True,door_at=None)  # edge 0 L=16.2m floor1
panels(b,0,5,8.8,11.2,w=1.25,arch=True,door_at=None)  # edge 0 L=16.2m floor2
panels(b,0,5,12.6,15.0,w=1.25,arch=True,door_at=None)  # edge 0 L=16.2m floor3
panels(b,0,5,16.4,18.8,w=1.25,arch=True,door_at=None)  # edge 0 L=16.2m floor4
panels(b,0,5,20.2,22.6,w=1.25,arch=True,door_at=None)  # edge 0 L=16.2m floor5
panels(b,0,5,24.0,26.4,w=1.25,arch=True,door_at=None)  # edge 0 L=16.2m floor6
panels(b,1,13,0.5,3.6,w=1.1,arch=True,door_at=6)  # edge 1 L=45.1m floor0
panels(b,1,13,5.0,7.4,w=1.1,arch=True,door_at=None)  # edge 1 L=45.1m floor1
panels(b,1,13,8.8,11.2,w=1.1,arch=True,door_at=None)  # edge 1 L=45.1m floor2
panels(b,1,13,12.6,15.0,w=1.1,arch=True,door_at=None)  # edge 1 L=45.1m floor3
panels(b,1,13,16.4,18.8,w=1.1,arch=True,door_at=None)  # edge 1 L=45.1m floor4
panels(b,1,13,20.2,22.6,w=1.1,arch=True,door_at=None)  # edge 1 L=45.1m floor5
panels(b,1,13,24.0,26.4,w=1.1,arch=True,door_at=None)  # edge 1 L=45.1m floor6
panels(b,2,9,0.5,3.6,w=1.1,arch=True,door_at=None)  # edge 2 L=30.0m floor0
panels(b,2,9,5.0,7.4,w=1.1,arch=True,door_at=None)  # edge 2 L=30.0m floor1
panels(b,2,9,8.8,11.2,w=1.1,arch=True,door_at=None)  # edge 2 L=30.0m floor2
panels(b,2,9,12.6,15.0,w=1.1,arch=True,door_at=None)  # edge 2 L=30.0m floor3
panels(b,2,9,16.4,18.8,w=1.1,arch=True,door_at=None)  # edge 2 L=30.0m floor4
panels(b,2,9,20.2,22.6,w=1.1,arch=True,door_at=None)  # edge 2 L=30.0m floor5
panels(b,2,9,24.0,26.4,w=1.1,arch=True,door_at=None)  # edge 2 L=30.0m floor6
panels(b,3,4,0.5,3.6,w=1.25,arch=True,door_at=None)  # edge 3 L=14.2m floor0
panels(b,3,4,5.0,7.4,w=1.25,arch=True,door_at=None)  # edge 3 L=14.2m floor1
panels(b,3,4,8.8,11.2,w=1.25,arch=True,door_at=None)  # edge 3 L=14.2m floor2
panels(b,4,4,0.5,3.6,w=1.25,arch=True,door_at=None)  # edge 4 L=13.8m floor0
panels(b,4,4,5.0,7.4,w=1.25,arch=True,door_at=None)  # edge 4 L=13.8m floor1
panels(b,4,4,8.8,11.2,w=1.25,arch=True,door_at=None)  # edge 4 L=13.8m floor2
panels(b,5,9,0.5,3.6,w=1.1,arch=True,door_at=None)  # edge 5 L=30.9m floor0
panels(b,5,9,5.0,7.4,w=1.1,arch=True,door_at=None)  # edge 5 L=30.9m floor1
panels(b,5,9,8.8,11.2,w=1.1,arch=True,door_at=None)  # edge 5 L=30.9m floor2
panels(b,5,9,12.6,15.0,w=1.1,arch=True,door_at=None)  # edge 5 L=30.9m floor3
panels(b,5,9,16.4,18.8,w=1.1,arch=True,door_at=None)  # edge 5 L=30.9m floor4
panels(b,5,9,20.2,22.6,w=1.1,arch=True,door_at=None)  # edge 5 L=30.9m floor5
panels(b,5,9,24.0,26.4,w=1.1,arch=True,door_at=None)  # edge 5 L=30.9m floor6
# bespoke features from nomination/photo: 9-story reinforced-concrete Marshfield Hotel ~100x100ft, central tower +3-story rear wing, 7-bay arched facade/north, Ionic pilasters medallions cornice parapet urns
band2(b,4.2,4.8,'trim',0.20); b.walls(27.4,26.6,'trim',_tower)
# render1 fix: compared render1 vs nomination photo/text; largest discrepancy corrected -- monitor(b,-7.5,0.0,w=8.0,d=7.0,h0=27.4,h=28.6)
monitor(b,-7.5,0.0,w=8.0,d=7.0,h0=27.4,h=28.6)
# independent reviewer (tranche26, did not sculpt): REAR-WING STEPPING: uniform 27m extrusion split into 9-storey tower (west strip) + 3-storey wing (SE block, 11.4m) per Sec7 central tower/3-storey rear wing; front corrected to east facade (faces east, 7 bays), monitor centred on tower, azimuth to east front
finish(b,EAVE,TOTAL,['9-story reinforced-concrete Marshfield Hotel ~100x100ft, central tower +3-story rear wing, 7-bay arched facade/north, Ionic pilasters medallions cornice parapet urns; photo tower','Queue footprint 932m2 height 9.948101043701172 floors 2 score 34.8 front edge 1 (281deg)'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain','Render iteration in REVIEW','Colours inferred where nomination photos are B&W'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form + photo, checked vs Overture height')
