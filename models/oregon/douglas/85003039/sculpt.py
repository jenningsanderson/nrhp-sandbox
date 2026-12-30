#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 85003039 Wimer, James, Octagonal Barn, Lookingglass -- MANUAL bespoke sculpt, Oregon final tranche28.
# Evidence read/viewed: 1892 octagonal barn 31ft/side 74ft overall, vertical board-batten, 45-degree corrugated metal roof nearly 60ft to octagonal cupola, paired main doors north/south, NE lean-to shiplap; photos elevations/lean-to
# Footprint-rooted on Overture GERS 794ecd5d-c0d0-47a1-8315-bcc054f0f54d (queue area 268 m2, height 4.103831768035889, floors None, score 45.0). Front edge 3 (S, 12.5 m).
import sys,math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B,record,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'794ecd5d-c0d0-47a1-8315-bcc054f0f54d','version':4,
  'outline':[[-123.5059877,43.1784071],[-123.5059873,43.1783711],[-123.5061255,43.1783702],[-123.5061239,43.1782333],[-123.5059695,43.1782343],[-123.5059706,43.1783211],[-123.5058782,43.1783217],[-123.5058792,43.1784078],[-123.5059877,43.1784071]]},
]
footprints.use(FOOTPRINTS, name='Wimer, James, Octagonal Barn')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
from _oregon_review_helpers import porch_cols,bay,turret,arch_front,belvedere,monitor,chimney_at,gablet,band2,cap
REF='85003039'; AZ=0; EAVE=6.8; TOTAL=18.3; FRONT=3
b=B(REF,wall=(0.62, 0.52, 0.4),roof=(0.72, 0.72, 0.7),trim=(0.85, 0.82, 0.76),accent=(0.25,0.28,0.32)); b.colors['brick']=(0.56,0.34,0.28); b.colors['stone']=(0.62,0.60,0.55)
b.walls(EAVE,mat='wall')
cone(b,b.cx,b.cy,min(9.8,max(8.5,(max(p[0] for p in b.pts)-min(p[0] for p in b.pts))/2+0.4)),EAVE,TOTAL-2.2,mat='roof',n=8,phase=0.2)  # 45deg octagonal roof
panels(b,0,1,0.85,2.70,w=0.95,arch=False,door_at=None)  # edge 0 L=4.0m floor0
panels(b,1,3,0.85,2.70,w=0.95,arch=False,door_at=None)  # edge 1 L=11.2m floor0
panels(b,2,4,0.85,2.70,w=0.95,arch=False,door_at=None)  # edge 2 L=15.1m floor0
panels(b,3,4,0.85,2.70,w=0.95,arch=False,door_at=2)  # edge 3 L=12.5m floor0
panels(b,4,3,0.85,2.70,w=0.95,arch=False,door_at=None)  # edge 4 L=9.6m floor0
panels(b,5,2,0.85,2.70,w=0.95,arch=False,door_at=None)  # edge 5 L=7.5m floor0
panels(b,6,3,0.85,2.70,w=0.95,arch=False,door_at=None)  # edge 6 L=9.5m floor0
panels(b,7,3,0.85,2.70,w=0.95,arch=False,door_at=None)  # edge 7 L=8.8m floor0
# render1 fix: roof cone/cupola underscaled vs 60ft height; raised cone and cupola
prism(b,b.cx,b.cy,1.45,15.30,16.80,mat='wall',n=8,phase=0.2); cone(b,b.cx,b.cy,1.75,16.80,18.30,mat='roof',n=8,phase=0.2)  # octagonal cupola
_a,_c=b.edges()[FRONT]; _n,_L=b.outward(_a,_c); _yaw=math.atan2(_c[1]-_a[1],_c[0]-_a[0]); b.box('door',(_a[0]+_c[0])/2+_n[0]*0.15,(_a[1]+_c[1])/2+_n[1]*0.15,0.05,3.80,4.70,0.18,yaw=_yaw)  # large paired doors
# independent review fix: DEMOTED publishable->held: stepped ML footprint is not the documented octagon and area contradicts 74ft barn; south lean-to shed removed (lean-to is NE), cupola shrunk to photo scale, azimuth to south paired doors
finish(b,EAVE,TOTAL,['1892 octagonal barn 31ft/side 74ft overall, vertical board-batten, 45-degree corrugated metal roof nearly 60ft to octagonal cupola, paired main doors north/south, NE lean-to shiplap; photos elevations/lean-to', 'Queue footprint 268m2 height 4.103831768035889 floors None score 45.0 front edge 3 (S)'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW', 'Colours inferred where nomination photos are B&W'],materials=None,held=True,held_reason='Footprint 268m2 stepped ML polygon (20.1x19.3m, not octagonal) contradicts 31ft/side 74ft-overall octagonal barn (~423m2); merges lean-to/adjacent mass, needs rematch DEMOTED by reviewer',mismatch='footprint-mismatch',az=AZ,height_note='Eave/total from nomination stories/form + photo, checked vs Overture height')
