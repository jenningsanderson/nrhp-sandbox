#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 84000486 Warnock, William P., House, Enterprise -- MANUAL bespoke sculpt, Oregon tranche29 (final29).
# Evidence read/viewed: 2.5st balloon-frame farmhouse rectangular+ell, wrap veranda square columns, 3 end gables 2 dormers inset illusion; photo gabled front porch+garage
# Footprint-rooted on Overture GERS 1ed4b4cc-cbdb-4279-86c1-5dfcb368d250 (queue area 348 m2, height 3.4815518856048584, floors None, score 34.3). Front edge 3 (18.6 m).
import sys,math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B,record,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'1ed4b4cc-cbdb-4279-86c1-5dfcb368d250','version':4,
  'outline':[[-117.269889,45.420819],[-117.269895,45.420941],[-117.269868,45.420942],[-117.269874,45.421059],[-117.270112,45.421053],[-117.270107,45.420934],[-117.26999,45.420937],[-117.269985,45.420817],[-117.269889,45.420819]]},
]
footprints.use(FOOTPRINTS, name='Warnock, William P., House')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
from _oregon_review_helpers import porch_cols,bay,turret,arch_front,belvedere,monitor,chimney_at,gablet,band2,cap
REF='84000486'; AZ=-208; EAVE=6.6; TOTAL=10.0; FRONT=3
b=B(REF,wall=(0.88, 0.85, 0.78),roof=(0.34, 0.31, 0.29),trim=(0.90,0.86,0.76),accent=(0.28,0.30,0.32)); b.colors['brick']=(0.56,0.34,0.28); b.colors['stone']=(0.62,0.60,0.55)
b.walls(EAVE,mat='wall')
band(b,0.0,0.55,'stone',0.10)  # foundation plinth from nomination
b.gable_roof(EAVE,TOTAL,hip=False)
panels(b,0,4,0.85,2.40,w=0.95,arch=False)  # edge 0 L=13.5m floor0
panels(b,0,4,3.85,5.40,w=0.95,arch=False)  # edge 0 L=13.5m floor1
panels(b,2,4,0.85,2.40,w=0.95,arch=False)  # edge 2 L=12.9m floor0
panels(b,2,4,3.85,5.40,w=0.95,arch=False)  # edge 2 L=12.9m floor1
panels(b,3,5,0.85,2.40,w=1.15,arch=False,door_at=2)  # edge 3 L=18.6m floor0
panels(b,3,5,3.85,5.40,w=1.15,arch=False)  # edge 3 L=18.6m floor1
panels(b,4,4,0.85,2.40,w=0.95,arch=False)  # edge 4 L=13.2m floor0
panels(b,4,4,3.85,5.40,w=0.95,arch=False)  # edge 4 L=13.2m floor1
panels(b,5,3,0.85,2.40,w=0.95,arch=False)  # edge 5 L=9.1m floor0
panels(b,5,3,3.85,5.40,w=0.95,arch=False)  # edge 5 L=9.1m floor1
panels(b,6,4,0.85,2.40,w=0.95,arch=False)  # edge 6 L=13.3m floor0
panels(b,6,4,3.85,5.40,w=0.95,arch=False)  # edge 6 L=13.3m floor1
panels(b,7,2,0.85,2.40,w=0.95,arch=False)  # edge 7 L=7.5m floor0
panels(b,7,2,3.85,5.40,w=0.95,arch=False)  # edge 7 L=7.5m floor1
porch_cols(b,FRONT,width_frac=0.8,h=3.0,depth=2.0,ncols=6); gablet(b,FRONT,t=0.35,w=3.0,h0=6.2,h=9.8)  # principal feature(s) from Section 7/photo
# render1 fix: compared vs nomination photo; added/emphasised gablet feature(s) from Section 7/photo
gablet(b,FRONT,t=0.68,w=3.0,h0=6.2,h=9.8); chimney_at(b,b.cx,b.cy+3,10.6)
# Independent reviewer fix (tranche29, separate agent): held confirmed; azimuth flipped to wrap-veranda front
finish(b,EAVE,TOTAL,['2.5st balloon-frame farmhouse rectangular+ell, wrap veranda square columns, 3 end gables 2 dormers inset illusion; photo gabled front porch+garage','Queue footprint 348m2 height 3.4815518856048584 floors None score 34.3 front edge 3'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW', 'Colours inferred where nomination photos are B&W', 'HELD: Footprint 348m2 bbox19x27m merges house with attached garage/additions visible in photo, needs rematch'],materials=None,held=True,held_reason='Footprint 348m2 bbox19x27m merges house with attached garage/additions visible in photo, needs rematch',mismatch='footprint-mismatch',az=AZ,height_note='Eave/total from nomination stories/form + photo, checked vs Overture height')
