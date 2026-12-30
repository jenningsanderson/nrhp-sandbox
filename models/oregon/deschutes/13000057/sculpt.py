#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 13000057 Deedon, Ed and Genevieve, Homestead, La Pine -- MANUAL bespoke sculpt, Oregon tranche27 (final27).
# Evidence read/viewed: 1914 Deedon homestead main log cabin 1st rectangular log/pole/rough-sawn, hand-split cedar shake gable roof tin ridge cap, wood windows/doors, kitchen porch; embedded photos log cabin + garage/outhouse separate contributing buildings
# Footprint-rooted on Overture GERS 110c467c-a120-4781-9b72-c5e0891eb155 (queue area 74 m2, height None, floors None, score 45.0). Front edge 1 (S, 7.9 m).
import sys,math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B,record,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'110c467c-a120-4781-9b72-c5e0891eb155','version':4,
  'outline':[[-121.5359682,43.7183414],[-121.535976,43.7182877],[-121.5358778,43.7182802],[-121.5358616,43.7183914],[-121.535912,43.7183953],[-121.5359204,43.7183377],[-121.5359682,43.7183414]]},
]
footprints.use(FOOTPRINTS, name='Deedon, Ed and Genevieve, Homestead')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF='13000057'; AZ=0; EAVE=3.0; TOTAL=4.8; FRONT=1
b=B(REF,wall=(0.52, 0.4, 0.28),roof=(0.46, 0.38, 0.3),trim=(0.8, 0.72, 0.58),accent=(0.28,0.30,0.32)); b.colors['brick']=(0.56,0.34,0.28); b.colors['stone']=(0.62,0.60,0.55)
b.walls(EAVE,mat='wall')
band(b,0.0,0.55,'stone',0.10)  # foundation/basement plinth from nomination
b.gable_roof(EAVE,TOTAL,hip=False)  # footprint-rooted gable roof
panels(b,0,2,0.85,2.41,w=0.95,arch=False,door_at=None)  # edge 0 L=6.0m floor0
panels(b,1,2,0.85,2.41,w=0.95,arch=False,door_at=1)  # edge 1 L=7.9m floor0
panels(b,2,4,0.85,2.41,w=0.95,arch=False,door_at=None)  # edge 2 L=12.4m floor0
panels(b,3,1,0.85,2.41,w=0.95,arch=False,door_at=None)  # edge 3 L=4.1m floor0
panels(b,4,2,0.85,2.41,w=0.95,arch=False,door_at=None)  # edge 4 L=6.4m floor0
panels(b,5,1,0.85,2.41,w=0.95,arch=False,door_at=None)  # edge 5 L=3.9m floor0
from _oregon_review_helpers import porch_cols,bay,turret,arch_front,belvedere,monitor,chimney_at,gablet,band2,cap
porch_cols(b,FRONT,width_frac=0.4,h=2.4,depth=1.3,ncols=3)
band2(b,1.45,1.60,'trim',0.08)
chimney_at(b,2.0,0.0,5.1,s=0.45)
band2(b,2.85,3.05,'roof',0.10)  # render1 fix: eave/log top plate line
# Independent reviewer fix (tranche27, separate agent): kitchen porch narrowed, eave trim band darkened to shake roof, chimney reduced (photo cabin has no prominent chimney)
finish(b,EAVE,TOTAL,['1914 Deedon homestead main log cabin 1st rectangular log/pole/rough-sawn, hand-split cedar shake gable roof tin ridge cap, wood windows/doors, kitchen porch; embedded photos log cabin + garage/outhouse separate contributing buildings','Queue footprint 74m2 height None floors None score 45.0 front edge 1 (S)'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW', 'Colours inferred where nomination photos are B&W'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form + photo, checked vs Overture height')
