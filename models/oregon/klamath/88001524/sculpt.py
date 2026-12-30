#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 88001524 Valley Hospital, Klamath Falls -- MANUAL bespoke sculpt, Oregon tranche29 (final29).
# Evidence read/viewed: Valley Hospital 3st red brick buff trim, two 3st units +1st arcade connector, quoins corbelled cornice pediment entries fanlights; photo brick arcade front
# Footprint-rooted on Overture GERS 757ca535-1eab-4e03-a41d-ad25665554a2 (queue area 1352 m2, height 6.528492450714111, floors None, score 34.5). Front edge 10 (34.4 m).
import sys,math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B,record,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'757ca535-1eab-4e03-a41d-ad25665554a2','version':2,
  'outline':[[-121.785251,42.224192],[-121.784912,42.224015],[-121.784831,42.2241],[-121.784963,42.224169],[-121.784922,42.224213],[-121.78478,42.224139],[-121.784694,42.22423],[-121.784823,42.224297],[-121.784778,42.224345],[-121.784636,42.224271],[-121.784547,42.224365],[-121.784889,42.224544],[-121.784975,42.224454],[-121.784828,42.224377],[-121.784873,42.224329],[-121.785031,42.224411],[-121.785122,42.224316],[-121.784997,42.22425],[-121.785032,42.224213],[-121.785165,42.224282],[-121.785251,42.224192]]},
]
footprints.use(FOOTPRINTS, name='Valley Hospital')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
from _oregon_review_helpers import porch_cols,bay,turret,arch_front,belvedere,monitor,chimney_at,gablet,band2,cap
REF='88001524'; AZ=115; EAVE=10.2; TOTAL=11.0; FRONT=10
b=B(REF,wall=(0.56, 0.32, 0.26),roof=(0.34, 0.31, 0.29),trim=(0.90,0.86,0.76),accent=(0.28,0.30,0.32)); b.colors['brick']=(0.56,0.34,0.28); b.colors['stone']=(0.62,0.60,0.55)
b.walls(EAVE,mat='wall')
band(b,0.0,0.55,'stone',0.10)  # foundation plinth from nomination
b.flat_roof(EAVE); cap(b,EAVE+0.02)
panels(b,0,9,0.85,2.40,w=1.15,arch=True)  # edge 0 L=34.1m floor0
panels(b,0,9,4.05,5.60,w=1.15,arch=True)  # edge 0 L=34.1m floor1
panels(b,0,9,7.25,8.80,w=1.15,arch=True)  # edge 0 L=34.1m floor2
panels(b,1,3,0.85,2.40,w=0.95,arch=True)  # edge 1 L=11.5m floor0
panels(b,1,3,4.05,5.60,w=0.95,arch=True)  # edge 1 L=11.5m floor1
panels(b,1,3,7.25,8.80,w=0.95,arch=True)  # edge 1 L=11.5m floor2
panels(b,2,4,0.85,2.40,w=0.95,arch=True)  # edge 2 L=13.3m floor0
panels(b,2,4,4.05,5.60,w=0.95,arch=True)  # edge 2 L=13.3m floor1
panels(b,2,4,7.25,8.80,w=0.95,arch=True)  # edge 2 L=13.3m floor2
panels(b,3,2,0.85,2.40,w=0.95,arch=True)  # edge 3 L=5.9m floor0
panels(b,3,2,4.05,5.60,w=0.95,arch=True)  # edge 3 L=5.9m floor1
panels(b,3,2,7.25,8.80,w=0.95,arch=True)  # edge 3 L=5.9m floor2
panels(b,4,4,0.85,2.40,w=0.95,arch=True)  # edge 4 L=14.3m floor0
panels(b,4,4,4.05,5.60,w=0.95,arch=True)  # edge 4 L=14.3m floor1
panels(b,4,4,7.25,8.80,w=0.95,arch=True)  # edge 4 L=14.3m floor2
panels(b,5,4,0.85,2.40,w=0.95,arch=True)  # edge 5 L=12.3m floor0
panels(b,5,4,4.05,5.60,w=0.95,arch=True)  # edge 5 L=12.3m floor1
panels(b,5,4,7.25,8.80,w=0.95,arch=True)  # edge 5 L=12.3m floor2
panels(b,6,4,0.85,2.40,w=0.95,arch=True)  # edge 6 L=13.0m floor0
panels(b,6,4,4.05,5.60,w=0.95,arch=True)  # edge 6 L=13.0m floor1
panels(b,6,4,7.25,8.80,w=0.95,arch=True)  # edge 6 L=13.0m floor2
panels(b,7,2,0.85,2.40,w=0.95,arch=True)  # edge 7 L=6.5m floor0
panels(b,7,2,4.05,5.60,w=0.95,arch=True)  # edge 7 L=6.5m floor1
panels(b,7,2,7.25,8.80,w=0.95,arch=True)  # edge 7 L=6.5m floor2
panels(b,8,4,0.85,2.40,w=0.95,arch=True)  # edge 8 L=14.3m floor0
panels(b,8,4,4.05,5.60,w=0.95,arch=True)  # edge 8 L=14.3m floor1
panels(b,8,4,7.25,8.80,w=0.95,arch=True)  # edge 8 L=14.3m floor2
panels(b,9,4,0.85,2.40,w=0.95,arch=True)  # edge 9 L=12.7m floor0
panels(b,9,4,4.05,5.60,w=0.95,arch=True)  # edge 9 L=12.7m floor1
panels(b,9,4,7.25,8.80,w=0.95,arch=True)  # edge 9 L=12.7m floor2
panels(b,10,9,0.85,2.40,w=1.15,arch=True,door_at=4)  # edge 10 L=34.4m floor0
panels(b,10,9,4.05,5.60,w=1.15,arch=True)  # edge 10 L=34.4m floor1
panels(b,10,9,7.25,8.80,w=1.15,arch=True)  # edge 10 L=34.4m floor2
panels(b,11,4,0.85,2.40,w=0.95,arch=True)  # edge 11 L=12.2m floor0
panels(b,11,4,4.05,5.60,w=0.95,arch=True)  # edge 11 L=12.2m floor1
panels(b,11,4,7.25,8.80,w=0.95,arch=True)  # edge 11 L=12.2m floor2
panels(b,12,4,0.85,2.40,w=0.95,arch=True)  # edge 12 L=14.8m floor0
panels(b,12,4,4.05,5.60,w=0.95,arch=True)  # edge 12 L=14.8m floor1
panels(b,12,4,7.25,8.80,w=0.95,arch=True)  # edge 12 L=14.8m floor2
panels(b,13,2,0.85,2.40,w=0.95,arch=True)  # edge 13 L=6.5m floor0
panels(b,13,2,4.05,5.60,w=0.95,arch=True)  # edge 13 L=6.5m floor1
panels(b,13,2,7.25,8.80,w=0.95,arch=True)  # edge 13 L=6.5m floor2
panels(b,14,5,0.85,2.40,w=0.95,arch=True)  # edge 14 L=15.9m floor0
panels(b,14,5,4.05,5.60,w=0.95,arch=True)  # edge 14 L=15.9m floor1
panels(b,14,5,7.25,8.80,w=0.95,arch=True)  # edge 14 L=15.9m floor2
panels(b,15,4,0.85,2.40,w=0.95,arch=True)  # edge 15 L=12.9m floor0
panels(b,15,4,4.05,5.60,w=0.95,arch=True)  # edge 15 L=12.9m floor1
panels(b,15,4,7.25,8.80,w=0.95,arch=True)  # edge 15 L=12.9m floor2
panels(b,16,4,0.85,2.40,w=0.95,arch=True)  # edge 16 L=12.6m floor0
panels(b,16,4,4.05,5.60,w=0.95,arch=True)  # edge 16 L=12.6m floor1
panels(b,16,4,7.25,8.80,w=0.95,arch=True)  # edge 16 L=12.6m floor2
panels(b,17,1,0.85,2.40,w=0.95,arch=True)  # edge 17 L=5.0m floor0
panels(b,17,1,4.05,5.60,w=0.95,arch=True)  # edge 17 L=5.0m floor1
panels(b,17,1,7.25,8.80,w=0.95,arch=True)  # edge 17 L=5.0m floor2
panels(b,18,4,0.85,2.40,w=0.95,arch=True)  # edge 18 L=13.4m floor0
panels(b,18,4,4.05,5.60,w=0.95,arch=True)  # edge 18 L=13.4m floor1
panels(b,18,4,7.25,8.80,w=0.95,arch=True)  # edge 18 L=13.4m floor2
panels(b,19,4,0.85,2.40,w=0.95,arch=True)  # edge 19 L=12.2m floor0
panels(b,19,4,4.05,5.60,w=0.95,arch=True)  # edge 19 L=12.2m floor1
panels(b,19,4,7.25,8.80,w=0.95,arch=True)  # edge 19 L=12.2m floor2
arch_front(b,FRONT,t=0.5,w=2.4,h0=0.1,h1=3.8); band2(b,9.7,10.25,'trim',0.18)  # principal feature(s) from Section 7/photo
# render1 fix: compared vs nomination photo; added/emphasised band2 feature(s) from Section 7/photo
band2(b,3.4,3.75,'trim',0.15); band2(b,6.8,7.15,'trim',0.15)
# Independent reviewer fix (tranche29, separate agent): DEMOTED by reviewer; arcade arches added to 1-story connector front, cornice emphasised, azimuth to Pine St front
arch_front(b,FRONT,t=0.28,w=2.0,h0=0.1,h1=3.4); arch_front(b,FRONT,t=0.72,w=2.0,h0=0.1,h1=3.4)
finish(b,EAVE,TOTAL,['Valley Hospital 3st red brick buff trim, two 3st units +1st arcade connector, quoins corbelled cornice pediment entries fanlights; photo brick arcade front','Queue footprint 1352m2 height 6.528492450714111 floors None score 34.5 front edge 10'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW', 'Colours inferred where nomination photos are B&W'],materials=None,held=True,held_reason='Footprint 1352m2 exceeds 120x102ft (1137m2) nominated parcel and merges adjacent Valley Convalescent Hotel explicitly excluded in Sec7, needs rematch',mismatch='footprint-mismatch',az=AZ,height_note='Eave/total from nomination stories/form + photo, checked vs Overture height')
