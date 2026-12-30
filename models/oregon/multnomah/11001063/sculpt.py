#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 11001063 Brick House Beautiful, Portland -- MANUAL bespoke sculpt, Oregon tranche25.
# Evidence read/viewed: 1.5st English Cottage Brick House Beautiful, asymmetrical multi-gable steep roof, brick walls half-timber, stucco/shingle dormers, prominent chimney, central entry; embedded 1923 newspaper exterior photo
# Footprint-rooted on Overture GERS f6d810e6-7445-4792-a9a2-364617b15866 (queue area 220 m2, height 8.4, floors 2, score 76.0). Front edge 8 (S, 11.4 m).
import sys,math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B,record,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'f6d810e6-7445-4792-a9a2-364617b15866','version':1,
  'outline':[[-122.6218795,45.525244],[-122.6218786,45.5253331],[-122.6219288,45.5253332],[-122.6219287,45.5253302],[-122.6219565,45.5253307],[-122.6219576,45.5252847],[-122.6219255,45.5252843],[-122.6219242,45.5252491],[-122.6220496,45.5252497],[-122.6220515,45.5251136],[-122.6219052,45.5251133],[-122.6219031,45.5252436],[-122.6218795,45.525244]]},
]
footprints.use(FOOTPRINTS, name='Brick House Beautiful')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF='11001063'; AZ=35; EAVE=5.4; TOTAL=9.2; FRONT=8
b=B(REF,wall=(0.56, 0.34, 0.28),roof=(0.34, 0.31, 0.28),trim=(0.90,0.86,0.76),accent=(0.28,0.30,0.32)); b.colors['brick']=(0.56,0.34,0.28); b.colors['stone']=(0.62,0.60,0.55)
b.walls(EAVE,mat='wall')
band(b,0.0,0.55,'stone',0.10)  # foundation/basement plinth from nomination
b.gable_roof(EAVE,TOTAL,hip=False)  # footprint-rooted gable (render1 prism overhung on diagonal plans)
panels(b,0,3,0.85,2.42,w=0.95,arch=False,door_at=None)  # edge 0 L=9.8m floor0
panels(b,0,3,3.55,5.05,w=0.95,arch=False,door_at=None)  # edge 0 L=9.8m floor1
panels(b,1,1,0.85,2.42,w=0.95,arch=False,door_at=None)  # edge 1 L=3.9m floor0
panels(b,1,1,3.55,5.05,w=0.95,arch=False,door_at=None)  # edge 1 L=3.9m floor1
panels(b,3,1,0.85,2.42,w=0.95,arch=False,door_at=None)  # edge 3 L=5.1m floor0
panels(b,3,1,3.55,5.05,w=0.95,arch=False,door_at=None)  # edge 3 L=5.1m floor1
panels(b,5,1,0.85,2.42,w=0.95,arch=False,door_at=None)  # edge 5 L=3.9m floor0
panels(b,5,1,3.55,5.05,w=0.95,arch=False,door_at=None)  # edge 5 L=3.9m floor1
panels(b,6,3,0.85,2.42,w=0.95,arch=False,door_at=None)  # edge 6 L=9.8m floor0
panels(b,6,3,3.55,5.05,w=0.95,arch=False,door_at=None)  # edge 6 L=9.8m floor1
panels(b,7,4,0.85,2.42,w=0.95,arch=False,door_at=None)  # edge 7 L=15.0m floor0
panels(b,7,4,3.55,5.05,w=0.95,arch=False,door_at=None)  # edge 7 L=15.0m floor1
panels(b,8,3,0.85,2.42,w=0.95,arch=False,door_at=1)  # edge 8 L=11.4m floor0
panels(b,8,3,3.55,5.05,w=0.95,arch=False,door_at=None)  # edge 8 L=11.4m floor1
panels(b,9,4,0.85,2.42,w=0.95,arch=False,door_at=None)  # edge 9 L=14.4m floor0
panels(b,9,4,3.55,5.05,w=0.95,arch=False,door_at=None)  # edge 9 L=14.4m floor1
# render1 fix: steep gablet/dormer/chimney added; oversize held flag retained
from _oregon_review_helpers import porch_cols,bay,turret,arch_front,belvedere,monitor,chimney_at,gablet,band2,cap
chimney_at(b,5.41,-0.59,9.90,s=1.10)
gablet(b,FRONT,t=0.5,w=3.60,h0=4.70,h=9.55)
arch_front(b,FRONT,t=0.5,w=2.20,h0=0.15,h1=3.40)
# Independent reviewer fix (tranche25, separate agent): held confirmed; oversize arch removed, dormers outside footprint removed/replaced on front slope, prominent chimney enlarged
dormer(b,0.50,-0.50,4.85,w=1.70,d=1.45,h=1.40,yaw=1.568)  # reviewer: stucco/shingle dormer on front slope (was outside footprint)
finish(b,EAVE,TOTAL,['1.5st English Cottage Brick House Beautiful, asymmetrical multi-gable steep roof, brick walls half-timber, stucco/shingle dormers, prominent chimney, central entry; embedded 1923 newspaper exterior photo','Queue footprint 220m2 height 8.4 floors 2 score 76.0 front edge 8 (S)'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW', 'Colours inferred where nomination photos are B&W', 'HELD: Footprint 220m2 bbox13x24m vs 1599sqft house including attic/basement; merges converted garage/additions, needs rematch'],materials=[{'kind':'nominationTextEmbeddedPhotos','url':'https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/11001063.pdf','cache':'conflation/oregon/cache/11001063-Text.pdf','note':'Photos PDF is placeholder; exterior photo embedded in Text PDF and viewed'},{'kind':'nrhpAsset','url':'https://npgallery.nps.gov/AssetDetail/NRIS/11001063'}],held=True,held_reason='Footprint 220m2 bbox13x24m vs 1599sqft house including attic/basement; merges converted garage/additions, needs rematch',mismatch='footprint-mismatch',az=AZ,height_note='Eave/total from nomination stories/form + photo, checked vs Overture height')
