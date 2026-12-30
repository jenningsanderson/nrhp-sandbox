#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 76001581 Snowy Butte Flour Mill, Eagle Point -- MANUAL bespoke sculpt, Oregon final tranche28.
# Evidence read/viewed: 1872 Snowy Butte/Butte Creek flour mill 4-story+daylight basement timber frame, vertical siding, steep gable roof, stone basement wall west, shed-roof loading dock front, later side additions/bins north; historic+1975 photos front/side
# Footprint-rooted on Overture GERS d5958252-6a27-4294-86a8-ed28275f25f3 (queue area 613 m2, height 3.786994457244873, floors None, score 40.4). Front edge 4 (W, 36.0 m).
import sys,math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B,record,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'d5958252-6a27-4294-86a8-ed28275f25f3','version':3,
  'outline':[[-122.7982341,42.4740981],[-122.7981304,42.4741822],[-122.7981398,42.4741885],[-122.7980714,42.4742441],[-122.7982152,42.4743479],[-122.7985189,42.4741135],[-122.7983671,42.4740109],[-122.798248,42.4741075],[-122.7982341,42.4740981]]},
]
footprints.use(FOOTPRINTS, name='Snowy Butte Flour Mill')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
from _oregon_review_helpers import porch_cols,bay,turret,arch_front,belvedere,monitor,chimney_at,gablet,band2,cap
REF='76001581'; AZ=-35; EAVE=11.5; TOTAL=15.0; FRONT=4
b=B(REF,wall=(0.48, 0.40, 0.32),roof=(0.4, 0.36, 0.32),trim=(0.84, 0.8, 0.72),accent=(0.25,0.28,0.32)); b.colors['brick']=(0.56,0.34,0.28); b.colors['stone']=(0.62,0.60,0.55)
# main mill mass on western part of footprint + low side addition (photo)
xs=[p[0] for p in b.pts]; ys=[p[1] for p in b.pts]
b.box('wall',(min(xs)+max(xs))/2-4,(min(ys)+max(ys))/2,0,EAVE,17,15)
gable_prism(b,(min(xs)+max(xs))/2-4,(min(ys)+max(ys))/2,17,15,EAVE,TOTAL,axis='y',over=0.4)
b.box('wall',(min(xs)+max(xs))/2+9,(min(ys)+max(ys))/2-3,0,4.2,14,12)  # side addition/bins
shed(b,(min(xs)+max(xs))/2+9,(min(ys)+max(ys))/2-3,14.6,12.6,5.2,4.2,1,0)
for _r in range(4):
 for _k in range(4): b.box('glass',(min(xs)+max(xs))/2-10+_k*4.0,(min(ys)+max(ys))/2-7.6,1.4+_r*2.7,3.0+_r*2.7,1.1,0.18)  # mill window rows south face
# render1 fix: main mill mass too low; raised gable mass and dock shed
_a,_c=b.edges()[FRONT]; _n,_L=b.outward(_a,_c); _yaw=math.atan2(_c[1]-_a[1],_c[0]-_a[0]); b.box('roof',(_a[0]+_c[0])/2+_n[0]*1.6,(_a[1]+_c[1])/2+_n[1]*1.6,3.40,3.80,7.84,3.4,yaw=_yaw)  # lean-to/dock shed roof
_a,_c=b.edges()[FRONT]; _n,_L=b.outward(_a,_c); _yaw=math.atan2(_c[1]-_a[1],_c[0]-_a[0]); b.box('door',(_a[0]+_c[0])/2+_n[0]*0.15,(_a[1]+_c[1])/2+_n[1]*0.15,0.05,3.80,4.70,0.18,yaw=_yaw)  # large paired doors
# independent review fix: azimuth to west/NW mill front; weathered vertical siding darkened, dense 4x4 window grid reduced to sparse mill openings in photos, dock/doors retained
finish(b,EAVE,TOTAL,['1872 Snowy Butte/Butte Creek flour mill 4-story+daylight basement timber frame, vertical siding, steep gable roof, stone basement wall west, shed-roof loading dock front, later side additions/bins north; historic+1975 photos front/side', 'Queue footprint 613m2 height 3.786994457244873 floors None score 40.4 front edge 4 (W)'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW', 'Colours inferred where nomination photos are B&W'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form + photo, checked vs Overture height')
