#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 12000900 Rose City Golf Clubhouse, Portland -- MANUAL bespoke sculpt, Oregon final tranche26.
# Evidence read/viewed: 1.5-story asymmetrical clubhouse, steep complex gable/hip jerkinhead roofs composition shingle, red brick ground floor combed cedar shingles above, dormers, large brick chimney, segmental-arch multi-pane windows; embedded photos in Text PDF
# Footprint-rooted on Overture GERS 6b6270fd-6780-4e46-9aeb-96ac7bcfdefa (queue area 675 m2, height 6.2, floors None, score 53.0). Front edge 19 (252deg, 20.8 m).
import sys,math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B,record,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'6b6270fd-6780-4e46-9aeb-96ac7bcfdefa','version':1,
  'outline':[[-122.5899449,45.5379059],[-122.5899258,45.5379176],[-122.5898707,45.5378735],[-122.5898137,45.5379085],[-122.5898688,45.5379526],[-122.5898258,45.5379789],[-122.5898476,45.5379964],[-122.5897735,45.5380419],[-122.5898721,45.5381209],[-122.589863,45.5381265],[-122.5899357,45.5381847],[-122.5899693,45.5381641],[-122.5900162,45.5382016],[-122.5900433,45.5381849],[-122.5900993,45.5382297],[-122.590184,45.5381779],[-122.5901966,45.538188],[-122.5902767,45.5381389],[-122.5902153,45.5380898],[-122.5901783,45.5381125],[-122.5900022,45.5379715],[-122.5900162,45.537963],[-122.5899449,45.5379059]]},
]
footprints.use(FOOTPRINTS, name='Rose City Golf Clubhouse')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
from _oregon_review_helpers import porch_cols,bay,turret,arch_front,belvedere,monitor,chimney_at,gablet,band2,cap
REF='12000900'; AZ=286; EAVE=4.2; TOTAL=10.2; FRONT=19
b=B(REF,wall=(0.56, 0.36, 0.28),roof=(0.34, 0.32, 0.3),trim=(0.86, 0.8, 0.68),accent=(0.28,0.30,0.32)); b.colors['brick']=(0.56,0.34,0.28); b.colors['stone']=(0.62,0.60,0.55)
b.walls(EAVE,mat='wall')
band(b,0.0,0.55,'stone',0.10)  # foundation/basement plinth from nomination
b.gable_roof(EAVE,9.5,hip=True)  # footprint-rooted hipped roof per nomination/photo
panels(b,1,2,0.9,2.6,w=1.25,arch=True,door_at=None)  # edge 1 L=6.5m floor0
panels(b,1,2,3.2,4.2,w=1.25,arch=True,door_at=None)  # edge 1 L=6.5m floor1
panels(b,2,2,0.9,2.6,w=1.25,arch=True,door_at=None)  # edge 2 L=5.9m floor0
panels(b,2,2,3.2,4.2,w=1.25,arch=True,door_at=None)  # edge 2 L=5.9m floor1
panels(b,3,2,0.9,2.6,w=1.25,arch=True,door_at=None)  # edge 3 L=6.5m floor0
panels(b,3,2,3.2,4.2,w=1.25,arch=True,door_at=None)  # edge 3 L=6.5m floor1
panels(b,4,1,0.9,2.6,w=1.25,arch=True,door_at=None)  # edge 4 L=4.4m floor0
panels(b,4,1,3.2,4.2,w=1.25,arch=True,door_at=None)  # edge 4 L=4.4m floor1
panels(b,5,1,0.9,2.6,w=1.25,arch=True,door_at=None)  # edge 5 L=2.6m floor0
panels(b,5,1,3.2,4.2,w=1.25,arch=True,door_at=None)  # edge 5 L=2.6m floor1
panels(b,6,2,0.9,2.6,w=1.25,arch=True,door_at=None)  # edge 6 L=7.7m floor0
panels(b,6,2,3.2,4.2,w=1.25,arch=True,door_at=None)  # edge 6 L=7.7m floor1
panels(b,7,3,0.9,2.6,w=1.25,arch=True,door_at=None)  # edge 7 L=11.6m floor0
panels(b,7,3,3.2,4.2,w=1.25,arch=True,door_at=None)  # edge 7 L=11.6m floor1
panels(b,9,3,0.9,2.6,w=1.25,arch=True,door_at=None)  # edge 9 L=8.6m floor0
panels(b,9,3,3.2,4.2,w=1.25,arch=True,door_at=None)  # edge 9 L=8.6m floor1
panels(b,10,1,0.9,2.6,w=1.25,arch=True,door_at=None)  # edge 10 L=3.5m floor0
panels(b,10,1,3.2,4.2,w=1.25,arch=True,door_at=None)  # edge 10 L=3.5m floor1
panels(b,11,2,0.9,2.6,w=1.25,arch=True,door_at=None)  # edge 11 L=5.5m floor0
panels(b,11,2,3.2,4.2,w=1.25,arch=True,door_at=None)  # edge 11 L=5.5m floor1
panels(b,12,1,0.9,2.6,w=1.25,arch=True,door_at=None)  # edge 12 L=2.8m floor0
panels(b,12,1,3.2,4.2,w=1.25,arch=True,door_at=None)  # edge 12 L=2.8m floor1
panels(b,13,2,0.9,2.6,w=1.25,arch=True,door_at=None)  # edge 13 L=6.6m floor0
panels(b,13,2,3.2,4.2,w=1.25,arch=True,door_at=None)  # edge 13 L=6.6m floor1
panels(b,14,3,0.9,2.6,w=1.25,arch=True,door_at=None)  # edge 14 L=8.7m floor0
panels(b,14,3,3.2,4.2,w=1.25,arch=True,door_at=None)  # edge 14 L=8.7m floor1
panels(b,16,2,0.9,2.6,w=1.25,arch=True,door_at=None)  # edge 16 L=8.3m floor0
panels(b,16,2,3.2,4.2,w=1.25,arch=True,door_at=None)  # edge 16 L=8.3m floor1
panels(b,17,2,0.9,2.6,w=1.25,arch=True,door_at=None)  # edge 17 L=7.2m floor0
panels(b,17,2,3.2,4.2,w=1.25,arch=True,door_at=None)  # edge 17 L=7.2m floor1
panels(b,18,1,0.9,2.6,w=1.25,arch=True,door_at=None)  # edge 18 L=3.8m floor0
panels(b,18,1,3.2,4.2,w=1.25,arch=True,door_at=None)  # edge 18 L=3.8m floor1
panels(b,19,6,0.9,2.6,w=1.25,arch=True,door_at=3)  # edge 19 L=20.8m floor0
panels(b,19,6,3.2,4.2,w=1.25,arch=True,door_at=None)  # edge 19 L=20.8m floor1
panels(b,21,2,0.9,2.6,w=1.25,arch=True,door_at=None)  # edge 21 L=8.4m floor0
panels(b,21,2,3.2,4.2,w=1.25,arch=True,door_at=None)  # edge 21 L=8.4m floor1
# bespoke features from nomination/photo: 1.5-story asymmetrical clubhouse, steep complex gable/hip jerkinhead roofs composition shingle, red brick ground floor combed cedar shingles above, dormers, large brick chimney, segmental-arch multi-pane windows
gablet(b,FRONT,t=0.5,w=4.5,h0=3.8,h=9.2)
# render1 fix: compared render1 vs nomination photo/text; largest discrepancy corrected -- chimney_at(b,b.cx+4,b.cy+2,10.2,s=1.1); dormer(b,b.cx-5,b.cy+4,5.4,w=1.5,d=1.3,h=1.2,yaw=3.14159)
chimney_at(b,b.cx+4,b.cy+2,10.2,s=1.1); dormer(b,b.cx-5,b.cy+4,5.4,w=1.5,d=1.3,h=1.2,yaw=3.14159)
# independent reviewer (tranche26, did not sculpt): shingle upper cladding over brick ground floor (embedded photos), extra dormers, large chimney retained, azimuth to front gable
band2(b,2.75,4.15,'accent',0.07)  # combed cedar shingles above red-brick ground floor
dormer(b,b.cx+6,b.cy-3,5.2,w=1.4,d=1.2,h=1.1,yaw=0.8); dormer(b,b.cx-9,b.cy-2,5.2,w=1.4,d=1.2,h=1.1,yaw=0.8)
finish(b,EAVE,TOTAL,['1.5-story asymmetrical clubhouse, steep complex gable/hip jerkinhead roofs composition shingle, red brick ground floor combed cedar shingles above, dormers, large brick chimney, segmental-arch multi-pane windows; embedded photos in Text PDF','Queue footprint 675m2 height 6.2 floors None score 53.0 front edge 19 (252deg)'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain','Render iteration in REVIEW','Colours inferred where nomination photos are B&W'],materials=[{'kind':'nominationText','url':'https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/12000900.pdf','cache':'conflation/oregon/cache/12000900-Text.pdf','note':'photos embedded in Text PDF; Photos PDF is placeholder/not-digitized'},{'kind':'nominationPhotos','url':'https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/12000900.pdf','cache':'conflation/oregon/cache/12000900-Photos.pdf','note':'placeholder/not digitized'},{'kind':'nrhpAsset','url':'https://npgallery.nps.gov/AssetDetail/NRIS/12000900'}],held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form + photo, checked vs Overture height')
