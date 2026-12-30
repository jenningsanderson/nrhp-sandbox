#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 100002097 Spring Valley School, Zena -- MANUAL bespoke sculpt, Oregon final tranche26.
# Evidence read/viewed: 1-story wood-frame school 39.5x27.5ft, shiplap, gable composite roof, north front porch two levels, square louvered belfry north, brick chimney south, tall side windows; embedded photos in Text PDF
# Footprint-rooted on Overture GERS 96949c26-de37-4047-b5fa-82848fccc399 (queue area 165 m2, height None, floors None, score 45.0). Front edge 0 (18deg, 10.0 m).
import sys,math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B,record,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'96949c26-de37-4047-b5fa-82848fccc399','version':1,
  'outline':[[-123.0986249,45.0540257],[-123.0987454,45.0540532],[-123.0988103,45.0539115],[-123.0986898,45.0538839],[-123.0986249,45.0540257]]},
]
footprints.use(FOOTPRINTS, name='Spring Valley School')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
from _oregon_review_helpers import porch_cols,bay,turret,arch_front,belvedere,monitor,chimney_at,gablet,band2,cap
REF='100002097'; AZ=137; EAVE=3.9; TOTAL=9.4; FRONT=0
b=B(REF,wall=(0.88, 0.85, 0.78),roof=(0.42, 0.38, 0.34),trim=(0.92, 0.9, 0.84),accent=(0.28,0.30,0.32)); b.colors['brick']=(0.56,0.34,0.28); b.colors['stone']=(0.62,0.60,0.55)
b.walls(EAVE,mat='wall')
band(b,0.0,0.55,'stone',0.10)  # foundation/basement plinth from nomination
b.gable_roof(EAVE,6.8,hip=False)  # footprint-rooted gable per nomination/photo
panels(b,0,3,1.1,3.0,w=0.95,arch=False,door_at=1)  # edge 0 L=10.0m floor0
panels(b,1,5,1.1,3.0,w=0.95,arch=False,door_at=None)  # edge 1 L=16.5m floor0
panels(b,2,3,1.1,3.0,w=0.95,arch=False,door_at=None)  # edge 2 L=10.0m floor0
panels(b,3,5,1.1,3.0,w=0.95,arch=False,door_at=None)  # edge 3 L=16.5m floor0
# bespoke features from nomination/photo: 1-story wood-frame school 39.5x27.5ft, shiplap, gable composite roof, north front porch two levels, square louvered belfry north, brick chimney south, tall side windows
porch_cols(b,FRONT,width_frac=0.45,h=2.9,depth=1.8,ncols=4); _a,_c=b.edges()[FRONT]; belvedere(b,(_a[0]+_c[0])/2-1.5,(_a[1]+_c[1])/2-2.5,w=1.7,d=1.7,h0=6.0,h=7.8)
# render1 fix: compared render1 vs nomination photo/text; largest discrepancy corrected -- chimney_at(b,b.cx,b.cy-5,7.6,s=0.65)
chimney_at(b,b.cx,b.cy-5,7.6,s=0.65)
# independent reviewer (tranche26, did not sculpt): DEMOTED publishable->held: footprint 10.0x16.5m vs Sec7 39.5x27.5ft; belfry total corrected to 9.4m, azimuth to north front (embedded photos)
finish(b,EAVE,TOTAL,['1-story wood-frame school 39.5x27.5ft, shiplap, gable composite roof, north front porch two levels, square louvered belfry north, brick chimney south, tall side windows; embedded photos in Text PDF','Queue footprint 165m2 height None floors None score 45.0 front edge 0 (18deg)'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain','Render iteration in REVIEW','Colours inferred where nomination photos are B&W'],materials=[{'kind':'nominationText','url':'https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100002097.pdf','cache':'conflation/oregon/cache/100002097-Text.pdf','note':'photos embedded in Text PDF; Photos PDF is placeholder/not-digitized'},{'kind':'nominationPhotos','url':'https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100002097.pdf','cache':'conflation/oregon/cache/100002097-Photos.pdf','note':'placeholder/not digitized'},{'kind':'nrhpAsset','url':'https://npgallery.nps.gov/AssetDetail/NRIS/100002097'}],held=True,held_reason='footprint-merged-or-wrong: 165m2/10.0x16.5m (33x54ft) vs nomination school 39.5x27.5ft (~101m2); rectangle 1.63x stated plan, no porch/bay protrusion accounts for it',mismatch='footprint-mismatch',az=AZ,height_note='Eave/total from nomination stories/form + photo, checked vs Overture height')
