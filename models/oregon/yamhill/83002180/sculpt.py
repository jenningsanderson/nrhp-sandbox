#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 83002180 Fenton, Frank W., House, McMinnville -- MANUAL bespoke sculpt, Oregon tranche29 (final29).
# Evidence read/viewed: 2.5st balloon frame 36x40ft, low hip broad eaves brackets, 2 brick chimneys, front gable dormers, oriel+polygonal bay, veranda; photo hip roof porch
# Footprint-rooted on Overture GERS 3ef20b2f-8587-4cc9-92bf-8af0423e0048 (queue area 243 m2, height 6.055202484130859, floors None, score 34.2). Front edge 7 (15.6 m).
import sys,math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from _oregon_builder import B,record,ROOT
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
from _oregon_review_helpers import porch_cols,bay,turret,arch_front,belvedere,monitor,chimney_at,gablet,band2,cap
REF='83002180'; AZ=-120; EAVE=7.0; TOTAL=10.0; FRONT=7
b=B(REF,wall=(0.88, 0.84, 0.76),roof=(0.36, 0.33, 0.3),trim=(0.90,0.86,0.76),accent=(0.28,0.30,0.32)); b.colors['brick']=(0.56,0.34,0.28); b.colors['stone']=(0.62,0.60,0.55)
b.walls(EAVE,mat='wall')
band(b,0.0,0.55,'stone',0.10)  # foundation plinth from nomination
b.gable_roof(EAVE,TOTAL,hip=True)
panels(b,0,3,0.85,2.40,w=0.95,arch=False)  # edge 0 L=11.9m floor0
panels(b,0,3,4.05,5.60,w=0.95,arch=False)  # edge 0 L=11.9m floor1
panels(b,1,1,0.85,2.40,w=0.95,arch=False)  # edge 1 L=5.0m floor0
panels(b,1,1,4.05,5.60,w=0.95,arch=False)  # edge 1 L=5.0m floor1
panels(b,3,2,0.85,2.40,w=0.95,arch=False)  # edge 3 L=5.8m floor0
panels(b,3,2,4.05,5.60,w=0.95,arch=False)  # edge 3 L=5.8m floor1
panels(b,5,1,0.85,2.40,w=0.95,arch=False)  # edge 5 L=5.0m floor0
panels(b,5,1,4.05,5.60,w=0.95,arch=False)  # edge 5 L=5.0m floor1
panels(b,6,4,0.85,2.40,w=0.95,arch=False)  # edge 6 L=14.9m floor0
panels(b,6,4,4.05,5.60,w=0.95,arch=False)  # edge 6 L=14.9m floor1
panels(b,7,5,0.85,2.40,w=0.95,arch=False,door_at=2)  # edge 7 L=15.6m floor0
panels(b,7,5,4.05,5.60,w=0.95,arch=False)  # edge 7 L=15.6m floor1
# reviewer: veranda/bay moved  # principal feature(s) from Section 7/photo
# render1 fix: compared vs nomination photo; added/emphasised gablet feature(s) from Section 7/photo
# reviewer: dormers moved; chimney_at(b,b.cx+4,b.cy,10.8)
# Independent reviewer fix (tranche29, separate agent): DEMOTED by reviewer; veranda+dormers moved from east rear edge7 to west principal facade edge3, 1-story polygonal bay to south edge6, oriel to north edge0, azimuth to west front
porch_cols(b,3,width_frac=0.85,h=3.0,depth=2.0,ncols=4); gablet(b,3,t=0.35,w=2.0,h0=6.8,h=9.4); gablet(b,3,t=0.65,w=2.0,h0=6.8,h=9.4); bay(b,6,t=0.5,w=2.8,depth=0.9,h0=0.3,h1=3.1); bay(b,0,t=0.5,w=2.0,depth=0.7,h0=3.6,h1=5.8)
finish(b,EAVE,TOTAL,['2.5st balloon frame 36x40ft, low hip broad eaves brackets, 2 brick chimneys, front gable dormers, oriel+polygonal bay, veranda; photo hip roof porch','Queue footprint 243m2 height 6.055202484130859 floors None score 34.2 front edge 7'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW', 'Colours inferred where nomination photos are B&W'],materials=None,held=True,held_reason='Footprint 243m2 bbox17x16m vs Sec7 ground plan c.36x40ft (134m2) excl. veranda; merges adjacent volume, needs rematch',mismatch='footprint-mismatch',az=AZ,height_note='Eave/total from nomination stories/form + photo, checked vs Overture height')
