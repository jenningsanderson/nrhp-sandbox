#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 80003337 Dorchester House, Lincoln City -- MANUAL bespoke sculpt, Oregon final tranche28.
# Evidence read/viewed: Dorchester House English country inn 3-story rectangular 40x145ft +50ft north extension, balloon frame, hipped composition roof numerous dormers, 2 gabled bays picture windows, recessed entry porch square columns, rear 2-story porch+3rd balcony; photos east front/south
# Footprint-rooted on Overture GERS 8f5b2254-1d61-4f2c-b24f-5706ffe9276e (queue area 1637 m2, height 8.594200134277344, floors 5, score 40.0). Front edge 6 (E, 18.3 m).
# HELD: Footprint 1637m2 bbox64x48m vs 40x195ft inn (~725m2); merges adjacent mass, needs rematch
import sys,math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B,record,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'8f5b2254-1d61-4f2c-b24f-5706ffe9276e','version':3,
  'outline':[[-124.0081799,44.9849928],[-124.0081851,44.9847987],[-124.007769,44.9847932],[-124.0076773,44.984792],[-124.0076764,44.9848256],[-124.0076236,44.9848249],[-124.0076245,44.9847899],[-124.0076289,44.9846246],[-124.0076292,44.9846129],[-124.0076166,44.9846127],[-124.007618,44.9845592],[-124.0074369,44.9845568],[-124.0074355,44.9846083],[-124.0074233,44.9846081],[-124.0073745,44.9846075],[-124.0073726,44.98468],[-124.0074231,44.9846807],[-124.0074203,44.9847864],[-124.0074159,44.9849491],[-124.0076138,44.9849518],[-124.0076135,44.9849637],[-124.0076689,44.9849644],[-124.007694,44.9849648],[-124.0076936,44.9849789],[-124.0077816,44.98498],[-124.0078645,44.9849811],[-124.0078643,44.9849886],[-124.0081799,44.9849928]]},
]
footprints.use(FOOTPRINTS, name='Dorchester House')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
from _oregon_review_helpers import porch_cols,bay,turret,arch_front,belvedere,monitor,chimney_at,gablet,band2,cap
REF='80003337'; AZ=82; EAVE=8.6; TOTAL=11.6; FRONT=6
b=B(REF,wall=(0.84, 0.8, 0.72),roof=(0.4, 0.37, 0.34),trim=(0.92, 0.9, 0.84),accent=(0.25,0.28,0.32)); b.colors['brick']=(0.56,0.34,0.28); b.colors['stone']=(0.62,0.60,0.55)
b.walls(EAVE,mat='wall')
band(b,0.0,0.55,'stone',0.10)  # foundation plinth
b.gable_roof(EAVE,TOTAL,hip=True)  # hipped roof, footprint-rooted
panels(b,0,6,0.80,2.35,w=0.95,arch=False,door_at=None)  # edge 0 L=21.5m floor0
panels(b,0,6,3.67,5.22,w=0.95,arch=False,door_at=None)  # edge 0 L=21.5m floor1
panels(b,0,6,6.54,8.08,w=0.95,arch=False,door_at=None)  # edge 0 L=21.5m floor2
panels(b,1,10,0.80,2.35,w=0.95,arch=False,door_at=None)  # edge 1 L=32.8m floor0
panels(b,1,10,3.67,5.22,w=0.95,arch=False,door_at=None)  # edge 1 L=32.8m floor1
panels(b,1,10,6.54,8.08,w=0.95,arch=False,door_at=None)  # edge 1 L=32.8m floor2
panels(b,2,2,0.80,2.35,w=0.95,arch=False,door_at=None)  # edge 2 L=7.2m floor0
panels(b,2,2,3.67,5.22,w=0.95,arch=False,door_at=None)  # edge 2 L=7.2m floor1
panels(b,2,2,6.54,8.08,w=0.95,arch=False,door_at=None)  # edge 2 L=7.2m floor2
panels(b,3,1,0.80,2.35,w=0.95,arch=False,door_at=None)  # edge 3 L=3.7m floor0
panels(b,3,1,3.67,5.22,w=0.95,arch=False,door_at=None)  # edge 3 L=3.7m floor1
panels(b,3,1,6.54,8.08,w=0.95,arch=False,door_at=None)  # edge 3 L=3.7m floor2
panels(b,4,1,0.80,2.35,w=0.95,arch=False,door_at=None)  # edge 4 L=4.2m floor0
panels(b,4,1,3.67,5.22,w=0.95,arch=False,door_at=None)  # edge 4 L=4.2m floor1
panels(b,4,1,6.54,8.08,w=0.95,arch=False,door_at=None)  # edge 4 L=4.2m floor2
panels(b,5,1,0.80,2.35,w=0.95,arch=False,door_at=None)  # edge 5 L=3.9m floor0
panels(b,5,1,3.67,5.22,w=0.95,arch=False,door_at=None)  # edge 5 L=3.9m floor1
panels(b,5,1,6.54,8.08,w=0.95,arch=False,door_at=None)  # edge 5 L=3.9m floor2
panels(b,6,5,0.80,2.35,w=0.95,arch=False,door_at=2)  # edge 6 L=18.3m floor0
panels(b,6,5,3.67,5.22,w=0.95,arch=False,door_at=None)  # edge 6 L=18.3m floor1
panels(b,6,5,6.54,8.08,w=0.95,arch=False,door_at=None)  # edge 6 L=18.3m floor2
panels(b,9,2,0.80,2.35,w=0.95,arch=False,door_at=None)  # edge 9 L=5.9m floor0
panels(b,9,2,3.67,5.22,w=0.95,arch=False,door_at=None)  # edge 9 L=5.9m floor1
panels(b,9,2,6.54,8.08,w=0.95,arch=False,door_at=None)  # edge 9 L=5.9m floor2
panels(b,10,4,0.80,2.35,w=0.95,arch=False,door_at=None)  # edge 10 L=14.3m floor0
panels(b,10,4,3.67,5.22,w=0.95,arch=False,door_at=None)  # edge 10 L=14.3m floor1
panels(b,10,4,6.54,8.08,w=0.95,arch=False,door_at=None)  # edge 10 L=14.3m floor2
panels(b,11,2,0.80,2.35,w=0.95,arch=False,door_at=None)  # edge 11 L=5.7m floor0
panels(b,11,2,3.67,5.22,w=0.95,arch=False,door_at=None)  # edge 11 L=5.7m floor1
panels(b,11,2,6.54,8.08,w=0.95,arch=False,door_at=None)  # edge 11 L=5.7m floor2
panels(b,13,1,0.80,2.35,w=0.95,arch=False,door_at=None)  # edge 13 L=3.8m floor0
panels(b,13,1,3.67,5.22,w=0.95,arch=False,door_at=None)  # edge 13 L=3.8m floor1
panels(b,13,1,6.54,8.08,w=0.95,arch=False,door_at=None)  # edge 13 L=3.8m floor2
panels(b,14,2,0.80,2.35,w=0.95,arch=False,door_at=None)  # edge 14 L=8.0m floor0
panels(b,14,2,3.67,5.22,w=0.95,arch=False,door_at=None)  # edge 14 L=8.0m floor1
panels(b,14,2,6.54,8.08,w=0.95,arch=False,door_at=None)  # edge 14 L=8.0m floor2
panels(b,15,1,0.80,2.35,w=0.95,arch=False,door_at=None)  # edge 15 L=4.0m floor0
panels(b,15,1,3.67,5.22,w=0.95,arch=False,door_at=None)  # edge 15 L=4.0m floor1
panels(b,15,1,6.54,8.08,w=0.95,arch=False,door_at=None)  # edge 15 L=4.0m floor2
panels(b,16,3,0.80,2.35,w=0.95,arch=False,door_at=None)  # edge 16 L=11.7m floor0
panels(b,16,3,3.67,5.22,w=0.95,arch=False,door_at=None)  # edge 16 L=11.7m floor1
panels(b,16,3,6.54,8.08,w=0.95,arch=False,door_at=None)  # edge 16 L=11.7m floor2
panels(b,17,5,0.80,2.35,w=0.95,arch=False,door_at=None)  # edge 17 L=18.0m floor0
panels(b,17,5,3.67,5.22,w=0.95,arch=False,door_at=None)  # edge 17 L=18.0m floor1
panels(b,17,5,6.54,8.08,w=0.95,arch=False,door_at=None)  # edge 17 L=18.0m floor2
panels(b,18,5,0.80,2.35,w=0.95,arch=False,door_at=None)  # edge 18 L=15.6m floor0
panels(b,18,5,3.67,5.22,w=0.95,arch=False,door_at=None)  # edge 18 L=15.6m floor1
panels(b,18,5,6.54,8.08,w=0.95,arch=False,door_at=None)  # edge 18 L=15.6m floor2
panels(b,20,1,0.80,2.35,w=0.95,arch=False,door_at=None)  # edge 20 L=4.4m floor0
panels(b,20,1,3.67,5.22,w=0.95,arch=False,door_at=None)  # edge 20 L=4.4m floor1
panels(b,20,1,6.54,8.08,w=0.95,arch=False,door_at=None)  # edge 20 L=4.4m floor2
panels(b,23,2,0.80,2.35,w=0.95,arch=False,door_at=None)  # edge 23 L=6.9m floor0
panels(b,23,2,3.67,5.22,w=0.95,arch=False,door_at=None)  # edge 23 L=6.9m floor1
panels(b,23,2,6.54,8.08,w=0.95,arch=False,door_at=None)  # edge 23 L=6.9m floor2
panels(b,24,2,0.80,2.35,w=0.95,arch=False,door_at=None)  # edge 24 L=6.5m floor0
panels(b,24,2,3.67,5.22,w=0.95,arch=False,door_at=None)  # edge 24 L=6.5m floor1
panels(b,24,2,6.54,8.08,w=0.95,arch=False,door_at=None)  # edge 24 L=6.5m floor2
panels(b,26,7,0.80,2.35,w=0.95,arch=False,door_at=None)  # edge 26 L=24.9m floor0
panels(b,26,7,3.67,5.22,w=0.95,arch=False,door_at=None)  # edge 26 L=24.9m floor1
panels(b,26,7,6.54,8.08,w=0.95,arch=False,door_at=None)  # edge 26 L=24.9m floor2
# render1 fix: gabled bays/dormers underscaled; enlarged gablet and dormers
gablet(b,FRONT,t=0.30,w=3.40,h0=6.20,h=11.60); gablet(b,FRONT,t=0.72,w=3.40,h0=6.20,h=11.60)  # front cross-gable
porch_cols(b,FRONT,width_frac=0.69,h=3.10,depth=2.24,ncols=4)
[dormer(b,b.cx+_dx,b.cy+4.5,EAVE-0.8,w=1.30,d=1.30,h=1.15) for _dx in (-9,-5,-1,3,7)]  # dormers (roof slope approx)
# independent review fix: two documented gabled bays (was one), numerous dormers moved onto roof slope in a row; held confirmed (merged footprint vs 40x195ft inn)
finish(b,EAVE,TOTAL,['Dorchester House English country inn 3-story rectangular 40x145ft +50ft north extension, balloon frame, hipped composition roof numerous dormers, 2 gabled bays picture windows, recessed entry porch square columns, rear 2-story porch+3rd balcony; photos east front/south', 'Queue footprint 1637m2 height 8.594200134277344 floors 5 score 40.0 front edge 6 (E)'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW', 'Colours inferred where nomination photos are B&W'],materials=None,held=True,held_reason='Footprint 1637m2 bbox64x48m vs 40x195ft inn (~725m2); merges adjacent mass, needs rematch',mismatch='footprint-mismatch',az=AZ,height_note='Eave/total from nomination stories/form + photo, checked vs Overture height')
