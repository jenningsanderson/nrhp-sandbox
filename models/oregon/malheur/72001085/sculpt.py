#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 72001085 Old Stone House, Vale -- MANUAL bespoke sculpt, Oregon final tranche28.
# Evidence read/viewed: 1872 Old Stone House 2-story sandstone 26x40ft rectangular, shallow hipped roof overhanging eaves, west tripartite facade 3 round-arch ground openings, flat-arch 2nd windows double-hung, covered outside stair north; TEXT-ONLY, photos PDF is 1-page placeholder not digitized
# Footprint-rooted on Overture GERS c31cf395-c5e6-41b1-8f2a-30acd426d705 (queue area 498 m2, height 4.0128254890441895, floors None, score 43.0). Front edge 2 (W, 17.9 m).
# HELD: Footprint 498m2 bbox21x30m vs 26x40ft stone house (97m2); merges adjacent mass, needs rematch; text-only
import sys,math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B,record,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'c31cf395-c5e6-41b1-8f2a-30acd426d705','version':2,
  'outline':[[-117.2397243,43.9805172],[-117.2397205,43.9807874],[-117.239891,43.9807886],[-117.2398933,43.9806264],[-117.2399815,43.980627],[-117.239983,43.9805191],[-117.2397243,43.9805172]]},
]
footprints.use(FOOTPRINTS, name='Old Stone House')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
from _oregon_review_helpers import porch_cols,bay,turret,arch_front,belvedere,monitor,chimney_at,gablet,band2,cap
REF='72001085'; AZ=-70; EAVE=6.6; TOTAL=8.6; FRONT=2
b=B(REF,wall=(0.78, 0.68, 0.54),roof=(0.42, 0.38, 0.34),trim=(0.88, 0.84, 0.76),accent=(0.25,0.28,0.32)); b.colors['brick']=(0.56,0.34,0.28); b.colors['stone']=(0.62,0.60,0.55)
b.walls(EAVE,mat='wall')
band(b,0.0,0.55,'stone',0.10)  # foundation plinth
b.gable_roof(EAVE,TOTAL,hip=True)  # hipped roof, footprint-rooted
panels(b,0,9,0.92,2.71,w=0.95,arch=False,door_at=None)  # edge 0 L=29.9m floor0
panels(b,0,9,4.22,6.01,w=0.95,arch=False,door_at=None)  # edge 0 L=29.9m floor1
panels(b,1,4,0.92,2.71,w=0.95,arch=False,door_at=None)  # edge 1 L=13.7m floor0
panels(b,1,4,4.22,6.01,w=0.95,arch=False,door_at=None)  # edge 1 L=13.7m floor1
panels(b,2,5,0.92,2.71,w=0.95,arch=True,door_at=2)  # edge 2 L=17.9m floor0
panels(b,2,5,4.22,6.01,w=0.95,arch=False,door_at=None)  # edge 2 L=17.9m floor1
panels(b,3,2,0.92,2.71,w=0.95,arch=False,door_at=None)  # edge 3 L=7.1m floor0
panels(b,3,2,4.22,6.01,w=0.95,arch=False,door_at=None)  # edge 3 L=7.1m floor1
panels(b,4,4,0.92,2.71,w=0.95,arch=False,door_at=None)  # edge 4 L=11.9m floor0
panels(b,4,4,4.22,6.01,w=0.95,arch=False,door_at=None)  # edge 4 L=11.9m floor1
panels(b,5,6,0.92,2.71,w=0.95,arch=False,door_at=None)  # edge 5 L=20.7m floor0
panels(b,5,6,4.22,6.01,w=0.95,arch=False,door_at=None)  # edge 5 L=20.7m floor1
# render1 fix: arch openings underscaled; enlarged arch front
arch_front(b,FRONT,t=0.5,w=2.40,h0=0.15,h1=4.20)  # arched entry/opening
band2(b,6.05,6.55,'trim',off=0.18)  # cornice/belt course
# independent review fix: text-only (photos placeholder labelled); azimuth to west tripartite facade, central round-arch opening reduced to Sec7 scale; held confirmed
finish(b,EAVE,TOTAL,['1872 Old Stone House 2-story sandstone 26x40ft rectangular, shallow hipped roof overhanging eaves, west tripartite facade 3 round-arch ground openings, flat-arch 2nd windows double-hung, covered outside stair north; TEXT-ONLY, photos PDF is 1-page placeholder not digitized', 'Queue footprint 498m2 height 4.0128254890441895 floors None score 43.0 front edge 2 (W)'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW', 'Colours inferred where nomination photos are B&W', 'TEXT-ONLY: nomination photos PDF is 1-page placeholder, not digitized; form from Section 7 text only'],materials=None,held=True,held_reason='Footprint 498m2 bbox21x30m vs 26x40ft stone house (97m2); merges adjacent mass, needs rematch; text-only',mismatch='footprint-mismatch',az=AZ,height_note='Eave/total from nomination stories/form + photo, checked vs Overture height')
