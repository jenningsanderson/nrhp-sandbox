#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 96000125 Portland Van and Storage Building, Portland -- MANUAL bespoke sculpt, Oregon final tranche28.
# Evidence read/viewed: Portland Van and Storage 5-story south/2-story north reinforced concrete 97x132ft, red clinker brick street facades cast-stone pilasters, parapet patterned brick cast-stone ornaments coping, Tudor-arch street openings main entrance Broadway, stucco street level; photos south/east + north 2-story
# Footprint-rooted on Overture GERS ebe40521-b412-42f9-93e2-059517b6976c (queue area 210 m2, height None, floors None, score 34.8). Front edge 0 (S, 6.8 m).
# HELD: Footprint 210m2 strip 6.8x31m vs 97x132ft building (1189m2); fragment only, needs rematch
import sys,math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B,record,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'ebe40521-b412-42f9-93e2-059517b6976c','version':1,
  'outline':[[-122.6710564,45.5338868],[-122.6709885,45.5339247],[-122.671237,45.5341432],[-122.6713049,45.5341054],[-122.6710564,45.5338868]]},
]
footprints.use(FOOTPRINTS, name='Portland Van and Storage Building')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
from _oregon_review_helpers import porch_cols,bay,turret,arch_front,belvedere,monitor,chimney_at,gablet,band2,cap
REF='96000125'; AZ=35; EAVE=17.5; TOTAL=18.6; FRONT=0
b=B(REF,wall=(0.64, 0.36, 0.28),roof=(0.42, 0.4, 0.38),trim=(0.88, 0.84, 0.76),accent=(0.25,0.28,0.32)); b.colors['brick']=(0.56,0.34,0.28); b.colors['stone']=(0.62,0.60,0.55)
b.walls(EAVE,mat='wall')
band(b,0.0,0.55,'stone',0.10)  # foundation plinth
b.flat_roof(EAVE)  # flat roof + parapet/fascia
cap(b,EAVE-0.05,mat='roof',off=0.05)
panels(b,0,2,0.25,3.60,w=1.7,arch=True,door_at=None)  # edge 0 L=6.8m floor0
panels(b,0,2,4.48,6.37,w=0.95,arch=False,door_at=None)  # edge 0 L=6.8m floor1
panels(b,0,2,7.98,9.87,w=0.95,arch=False,door_at=None)  # edge 0 L=6.8m floor2
panels(b,0,2,11.48,13.37,w=0.95,arch=False,door_at=None)  # edge 0 L=6.8m floor3
panels(b,0,2,14.98,16.87,w=0.95,arch=False,door_at=None)  # edge 0 L=6.8m floor4
panels(b,1,9,0.25,3.60,w=1.7,arch=False,door_at=None)  # edge 1 L=31.0m floor0
panels(b,1,9,4.48,6.37,w=0.95,arch=False,door_at=None)  # edge 1 L=31.0m floor1
panels(b,1,9,7.98,9.87,w=0.95,arch=False,door_at=None)  # edge 1 L=31.0m floor2
panels(b,1,9,11.48,13.37,w=0.95,arch=False,door_at=None)  # edge 1 L=31.0m floor3
panels(b,1,9,14.98,16.87,w=0.95,arch=False,door_at=None)  # edge 1 L=31.0m floor4
panels(b,2,2,0.25,3.60,w=1.7,arch=False,door_at=None)  # edge 2 L=6.7m floor0
panels(b,2,2,4.48,6.37,w=0.95,arch=False,door_at=None)  # edge 2 L=6.7m floor1
panels(b,2,2,7.98,9.87,w=0.95,arch=False,door_at=None)  # edge 2 L=6.7m floor2
panels(b,2,2,11.48,13.37,w=0.95,arch=False,door_at=None)  # edge 2 L=6.7m floor3
panels(b,2,2,14.98,16.87,w=0.95,arch=False,door_at=None)  # edge 2 L=6.7m floor4
panels(b,3,9,0.25,3.60,w=1.7,arch=False,door_at=None)  # edge 3 L=31.0m floor0
panels(b,3,9,4.48,6.37,w=0.95,arch=False,door_at=None)  # edge 3 L=31.0m floor1
panels(b,3,9,7.98,9.87,w=0.95,arch=False,door_at=None)  # edge 3 L=31.0m floor2
panels(b,3,9,11.48,13.37,w=0.95,arch=False,door_at=None)  # edge 3 L=31.0m floor3
panels(b,3,9,14.98,16.87,w=0.95,arch=False,door_at=None)  # edge 3 L=31.0m floor4
# render1 fix: arch entry/parapet band too subtle; strengthened both
arch_front(b,FRONT,t=0.5,w=2.40,h0=0.10,h1=4.20)  # arched entry/opening
band2(b,16.95,17.45,'trim',off=0.18)  # cornice/belt course
# independent review fix: azimuth to Broadway/east street facades; Tudor-arch entry reduced; held confirmed (fragment strip vs 97x132ft building)
finish(b,EAVE,TOTAL,['Portland Van and Storage 5-story south/2-story north reinforced concrete 97x132ft, red clinker brick street facades cast-stone pilasters, parapet patterned brick cast-stone ornaments coping, Tudor-arch street openings main entrance Broadway, stucco street level; photos south/east + north 2-story', 'Queue footprint 210m2 height None floors None score 34.8 front edge 0 (S)'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW', 'Colours inferred where nomination photos are B&W'],materials=None,held=True,held_reason='Footprint 210m2 strip 6.8x31m vs 97x132ft building (1189m2); fragment only, needs rematch',mismatch='footprint-mismatch',az=AZ,height_note='Eave/total from nomination stories/form + photo, checked vs Overture height')
