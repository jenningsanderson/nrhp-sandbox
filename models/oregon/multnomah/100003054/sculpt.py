#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 100003054 Goldsmith, Bernard and Emma, House, Portland -- MANUAL bespoke sculpt, Oregon final tranche26.
# Evidence read/viewed: Shingle Style 2-story+attic, lap siding below cedar shingles above, belcast hip+cross gables, east porch wraps south on brick piers round columns, lancet window, dormer; embedded photos in Text PDF (Photos PDF placeholder)
# Footprint-rooted on Overture GERS 175b3c63-fbd0-4408-a8f9-e5568bab9fae (queue area 194 m2, height 6.2216715812683105, floors 1, score 55.2). Front edge 8 (95deg, 10.5 m).
import sys,math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B,record,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'175b3c63-fbd0-4408-a8f9-e5568bab9fae','version':2,
  'outline':[[-122.7011711,45.5335177],[-122.7011713,45.533522],[-122.7012575,45.5335203],[-122.7012539,45.5334267],[-122.7011903,45.5334279],[-122.7011889,45.5334145],[-122.7010574,45.5334152],[-122.7010569,45.533425],[-122.7010264,45.5334249],[-122.7010292,45.5335198],[-122.7010658,45.5335209],[-122.7010657,45.5335179],[-122.701118,45.5335175],[-122.7011167,45.5335071],[-122.7011524,45.533507],[-122.7011537,45.533518],[-122.7011711,45.5335177]]},
]
footprints.use(FOOTPRINTS, name='Goldsmith, Bernard and Emma, House')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
from _oregon_review_helpers import porch_cols,bay,turret,arch_front,belvedere,monitor,chimney_at,gablet,band2,cap
REF='100003054'; AZ=66; EAVE=6.6; TOTAL=10.8; FRONT=8
b=B(REF,wall=(0.55,0.58,0.60),roof=(0.36, 0.32, 0.28),trim=(0.9, 0.86, 0.76),accent=(0.28,0.30,0.32)); b.colors['brick']=(0.56,0.34,0.28); b.colors['stone']=(0.62,0.60,0.55)
b.walls(EAVE,mat='wall')
band(b,0.0,0.55,'stone',0.10)  # foundation/basement plinth from nomination
b.gable_roof(EAVE,10.2,hip=True)  # footprint-rooted hipped roof per nomination/photo
panels(b,1,2,0.9,2.5,w=1.25,arch=True,door_at=None)  # edge 1 L=6.7m floor0
panels(b,1,2,3.9,5.5,w=1.25,arch=True,door_at=None)  # edge 1 L=6.7m floor1
panels(b,2,3,0.9,2.5,w=1.25,arch=True,door_at=None)  # edge 2 L=10.4m floor0
panels(b,2,3,3.9,5.5,w=1.25,arch=True,door_at=None)  # edge 2 L=10.4m floor1
panels(b,3,1,0.9,2.5,w=1.25,arch=True,door_at=None)  # edge 3 L=5.0m floor0
panels(b,3,1,3.9,5.5,w=1.25,arch=True,door_at=None)  # edge 3 L=5.0m floor1
panels(b,5,3,0.9,2.5,w=1.25,arch=True,door_at=None)  # edge 5 L=10.3m floor0
panels(b,5,3,3.9,5.5,w=1.25,arch=True,door_at=None)  # edge 5 L=10.3m floor1
panels(b,8,3,0.9,2.5,w=1.25,arch=True,door_at=1)  # edge 8 L=10.5m floor0
panels(b,8,3,3.9,5.5,w=1.25,arch=True,door_at=None)  # edge 8 L=10.5m floor1
panels(b,9,1,0.9,2.5,w=1.25,arch=True,door_at=None)  # edge 9 L=2.9m floor0
panels(b,9,1,3.9,5.5,w=1.25,arch=True,door_at=None)  # edge 9 L=2.9m floor1
panels(b,10,1,0.9,2.5,w=1.25,arch=True,door_at=None)  # edge 10 L=4.1m floor0
panels(b,10,1,3.9,5.5,w=1.25,arch=True,door_at=None)  # edge 10 L=4.1m floor1
panels(b,12,1,0.9,2.5,w=1.25,arch=True,door_at=None)  # edge 12 L=2.8m floor0
panels(b,12,1,3.9,5.5,w=1.25,arch=True,door_at=None)  # edge 12 L=2.8m floor1
# bespoke features from nomination/photo: Shingle Style 2-story+attic, lap siding below cedar shingles above, belcast hip+cross gables, east porch wraps south on brick piers round columns, lancet window, dormer
porch_cols(b,FRONT,width_frac=0.8,h=3.1,depth=2.2,ncols=6)
# render1 fix: compared render1 vs nomination photo/text; largest discrepancy corrected -- gablet(b,FRONT,t=0.5,w=2.8,h0=6.0,h=10.0); chimney_at(b,b.cx-2,b.cy,10.8)
gablet(b,FRONT,t=0.5,w=2.8,h0=6.0,h=10.0); chimney_at(b,b.cx-2,b.cy,10.8)
# independent reviewer (tranche26, did not sculpt): wall colour to grey in embedded exterior photos, shingle-clad upper band added, porch/gablet retained, azimuth to east front
band2(b,3.4,6.55,'accent',0.07)  # cedar-shingle upper storey over lap siding (embedded photos: grey)
finish(b,EAVE,TOTAL,['Shingle Style 2-story+attic, lap siding below cedar shingles above, belcast hip+cross gables, east porch wraps south on brick piers round columns, lancet window, dormer; embedded photos in Text PDF (Photos PDF placeholder)','Queue footprint 194m2 height 6.2216715812683105 floors 1 score 55.2 front edge 8 (95deg)'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain','Render iteration in REVIEW','Colours inferred where nomination photos are B&W'],materials=[{'kind':'nominationText','url':'https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100003054.pdf','cache':'conflation/oregon/cache/100003054-Text.pdf','note':'photos embedded in Text PDF; Photos PDF is placeholder/not-digitized'},{'kind':'nominationPhotos','url':'https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100003054.pdf','cache':'conflation/oregon/cache/100003054-Photos.pdf','note':'placeholder/not digitized'},{'kind':'nrhpAsset','url':'https://npgallery.nps.gov/AssetDetail/NRIS/100003054'}],held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form + photo, checked vs Overture height')
