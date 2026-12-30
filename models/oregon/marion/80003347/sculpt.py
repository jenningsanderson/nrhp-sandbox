#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 80003347 Windischar's General Blacksmith Shop, Mount Angel -- MANUAL bespoke sculpt, Oregon tranche29 (final29).
# Evidence read/viewed: Blacksmith shop 16x32ft boomtown front longitudinal gable, tongue-groove boards, central sliding door tin canopy, barn+connector rear, forge chimney; photo long shop
# Footprint-rooted on Overture GERS 7082dc4b-b99a-423f-a016-7ba896d0026b (queue area 195 m2, height 4.437148094177246, floors None, score 34.5). Front edge 0 (20.2 m).
import sys,math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B,record,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'7082dc4b-b99a-423f-a016-7ba896d0026b','version':2,
  'outline':[[-122.7967515,45.0676766],[-122.7966663,45.0678487],[-122.796837,45.0678909],[-122.7968667,45.0678309],[-122.796782,45.0678099],[-122.7968376,45.0676978],[-122.7967515,45.0676766]]},
]
footprints.use(FOOTPRINTS, name="Windischar's General Blacksmith Shop")
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
from _oregon_review_helpers import porch_cols,bay,turret,arch_front,belvedere,monitor,chimney_at,gablet,band2,cap
REF='80003347'; AZ=41; EAVE=4.4; TOTAL=6.6; FRONT=0
b=B(REF,wall=(0.52, 0.44, 0.36),roof=(0.4, 0.37, 0.34),trim=(0.90,0.86,0.76),accent=(0.28,0.30,0.32)); b.colors['brick']=(0.56,0.34,0.28); b.colors['stone']=(0.62,0.60,0.55)
b.walls(EAVE,mat='wall')
band(b,0.0,0.55,'stone',0.10)  # foundation plinth from nomination
b.gable_roof(EAVE,TOTAL,hip=False)
panels(b,0,6,0.85,2.40,w=1.15,arch=False,door_at=3)  # edge 0 L=20.2m floor0
panels(b,1,4,0.85,2.40,w=0.95,arch=False)  # edge 1 L=14.2m floor0
panels(b,2,2,0.85,2.40,w=0.95,arch=False)  # edge 2 L=7.0m floor0
panels(b,3,2,0.85,2.40,w=0.95,arch=False)  # edge 3 L=7.1m floor0
panels(b,4,4,0.85,2.40,w=0.95,arch=False)  # edge 4 L=13.1m floor0
panels(b,5,2,0.85,2.40,w=0.95,arch=False)  # edge 5 L=7.2m floor0
arch_front(b,FRONT,t=0.5,w=2.2,h0=0.1,h1=3.4,mat='accent'); chimney_at(b,b.cx-4,b.cy,7.2)  # principal feature(s) from Section 7/photo
# render1 fix: compared vs nomination photo; added/emphasised porch_cols feature(s) from Section 7/photo
# reviewer: porch+gablet removed
# Independent reviewer fix (tranche29, separate agent): DEMOTED by reviewer; invented porch removed (tin canopy only), boomtown front flattened to parapet, sliding-door arch narrowed
band2(b,4.2,4.7,'accent',0.16)
finish(b,EAVE,TOTAL,['Blacksmith shop 16x32ft boomtown front longitudinal gable, tongue-groove boards, central sliding door tin canopy, barn+connector rear, forge chimney; photo long shop','Queue footprint 195m2 height 4.437148094177246 floors None score 34.5 front edge 0'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW', 'Colours inferred where nomination photos are B&W'],materials=None,held=True,held_reason='Footprint 195m2 bbox16x24m vs Sec7 shop+barn 16ft wide x65ft total (~97m2); width contradicted, merges adjacent volume, needs rematch',mismatch='footprint-mismatch',az=AZ,height_note='Eave/total from nomination stories/form + photo, checked vs Overture height')
