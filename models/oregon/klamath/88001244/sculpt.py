#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 88001244 Richardson--Ulrich House, Klamath Falls -- MANUAL bespoke sculpt, Oregon tranche29 (final29).
# Evidence read/viewed: Queen Anne/Shingle+Craftsman house, hip/pitched roofs octagonal tower, irregular bays large porch, river-rock foundation/chimney, shed dormers wide eaves; photo low shingled porch
# Footprint-rooted on Overture GERS b7281648-b382-4aa8-a991-d2118ca783d5 (queue area 342 m2, height 3.1676149368286133, floors None, score 34.3). Front edge 6 (25.1 m).
import sys,math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B,record,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'b7281648-b382-4aa8-a991-d2118ca783d5','version':2,
  'outline':[[-121.793611,42.2230811],[-121.7937593,42.2230019],[-121.7936474,42.2228868],[-121.793688,42.2228652],[-121.7937308,42.2229092],[-121.7938385,42.2228517],[-121.7937724,42.2227837],[-121.7935251,42.2229155],[-121.7936108,42.2230037],[-121.7935614,42.2230301],[-121.793611,42.2230811]]},
]
footprints.use(FOOTPRINTS, name='Richardson--Ulrich House')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
from _oregon_review_helpers import porch_cols,bay,turret,arch_front,belvedere,monitor,chimney_at,gablet,band2,cap
REF='88001244'; AZ=6; EAVE=5.6; TOTAL=9.2; FRONT=6
b=B(REF,wall=(0.62, 0.54, 0.44),roof=(0.34, 0.3, 0.27),trim=(0.90,0.86,0.76),accent=(0.28,0.30,0.32)); b.colors['brick']=(0.56,0.34,0.28); b.colors['stone']=(0.62,0.60,0.55)
b.walls(EAVE,mat='wall')
band(b,0.0,0.55,'stone',0.10)  # foundation plinth from nomination
b.gable_roof(EAVE,TOTAL,hip=True)
panels(b,0,4,0.85,2.40,w=0.95,arch=False)  # edge 0 L=15.0m floor0
panels(b,0,4,3.35,4.90,w=0.95,arch=False)  # edge 0 L=15.0m floor1
panels(b,1,5,0.85,2.40,w=0.95,arch=False)  # edge 1 L=15.7m floor0
panels(b,1,5,3.35,4.90,w=0.95,arch=False)  # edge 1 L=15.7m floor1
panels(b,2,1,0.85,2.40,w=0.95,arch=False)  # edge 2 L=4.1m floor0
panels(b,2,1,3.35,4.90,w=0.95,arch=False)  # edge 2 L=4.1m floor1
panels(b,3,2,0.85,2.40,w=0.95,arch=False)  # edge 3 L=6.0m floor0
panels(b,3,2,3.35,4.90,w=0.95,arch=False)  # edge 3 L=6.0m floor1
panels(b,4,3,0.85,2.40,w=0.95,arch=False)  # edge 4 L=10.9m floor0
panels(b,4,3,3.35,4.90,w=0.95,arch=False)  # edge 4 L=10.9m floor1
panels(b,5,3,0.85,2.40,w=0.95,arch=False)  # edge 5 L=9.3m floor0
panels(b,5,3,3.35,4.90,w=0.95,arch=False)  # edge 5 L=9.3m floor1
panels(b,6,7,0.85,2.40,w=1.15,arch=False,door_at=3)  # edge 6 L=25.1m floor0
panels(b,6,7,3.35,4.90,w=1.15,arch=False)  # edge 6 L=25.1m floor1
panels(b,7,4,0.85,2.40,w=0.95,arch=False)  # edge 7 L=12.0m floor0
panels(b,7,4,3.35,4.90,w=0.95,arch=False)  # edge 7 L=12.0m floor1
panels(b,8,1,0.85,2.40,w=0.95,arch=False)  # edge 8 L=5.0m floor0
panels(b,8,1,3.35,4.90,w=0.95,arch=False)  # edge 8 L=5.0m floor1
panels(b,9,2,0.85,2.40,w=0.95,arch=False)  # edge 9 L=7.0m floor0
panels(b,9,2,3.35,4.90,w=0.95,arch=False)  # edge 9 L=7.0m floor1
# reviewer: interior turret removed; porch_cols(b,FRONT,width_frac=0.65,h=2.9,depth=2.1,ncols=5)  # principal feature(s) from Section 7/photo
# render1 fix: compared vs nomination photo; added/emphasised chimney_at feature(s) from Section 7/photo
chimney_at(b,b.cx-6,b.cy,9.8,s=1.3); gablet(b,FRONT,t=0.35,w=3.2,h0=5.4,h=8.6)
# Independent reviewer fix (tranche29, separate agent): held confirmed; octagonal tower moved to front corner, azimuth to facade
turret(b,b.pts[FRONT][0],b.pts[FRONT][1],r=2.0,h=7.6,spire=2.4)
finish(b,EAVE,TOTAL,['Queen Anne/Shingle+Craftsman house, hip/pitched roofs octagonal tower, irregular bays large porch, river-rock foundation/chimney, shed dormers wide eaves; photo low shingled porch','Queue footprint 342m2 height 3.1676149368286133 floors None score 34.3 front edge 6'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW', 'Colours inferred where nomination photos are B&W', 'HELD: Footprint 342m2 bbox26x33m, 3 contributing, merges house with outbuildings/additions vs photo massing, needs rematch'],materials=None,held=True,held_reason='Footprint 342m2 bbox26x33m, 3 contributing, merges house with outbuildings/additions vs photo massing, needs rematch',mismatch='footprint-mismatch',az=AZ,height_note='Eave/total from nomination stories/form + photo, checked vs Overture height')
