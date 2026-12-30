#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 13000804 North Palestine Baptist Church, Adair Village -- MANUAL bespoke sculpt, Oregon final tranche26.
# Evidence read/viewed: 1-story Gothic Revival church 26-4x44-5ft front east, steep front gable wood shingles, shiplap, 4/4 windows shutters, central pedimented entrance, no tower; photos embedded in Text PDF, Photos PDF not digitized
# Footprint-rooted on Overture GERS 535c2ce0-90d4-417a-b3ee-f36179e791db (queue area 84 m2, height 2.928349018096924, floors None, score 45.0). Front edge 2 (85deg, 17.6 m).
import sys,math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B,record,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'535c2ce0-90d4-417a-b3ee-f36179e791db','version':2,
  'outline':[[-123.2137366,44.6723295],[-123.2137178,44.6721712],[-123.2136578,44.6721748],[-123.2136765,44.6723331],[-123.2137366,44.6723295]]},
]
footprints.use(FOOTPRINTS, name='North Palestine Baptist Church')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
from _oregon_review_helpers import porch_cols,bay,turret,arch_front,belvedere,monitor,chimney_at,gablet,band2,cap
REF='13000804'; AZ=70; EAVE=4.4; TOTAL=8.4; FRONT=2
b=B(REF,wall=(0.88, 0.86, 0.8),roof=(0.44, 0.4, 0.34),trim=(0.94, 0.92, 0.88),accent=(0.28,0.30,0.32)); b.colors['brick']=(0.56,0.34,0.28); b.colors['stone']=(0.62,0.60,0.55)
b.walls(EAVE,mat='wall')
band(b,0.0,0.55,'stone',0.10)  # foundation/basement plinth from nomination
b.gable_roof(EAVE,8.2,hip=False)  # footprint-rooted gable per nomination/photo
panels(b,0,5,1.2,3.4,w=0.95,arch=False,door_at=None)  # edge 0 L=17.6m floor0
panels(b,1,1,1.2,3.4,w=0.95,arch=False,door_at=None)  # edge 1 L=4.8m floor0
panels(b,2,5,1.2,3.4,w=0.95,arch=False,door_at=2)  # edge 2 L=17.6m floor0
panels(b,3,1,1.2,3.4,w=0.95,arch=False,door_at=None)  # edge 3 L=4.8m floor0
# bespoke features from nomination/photo: 1-story Gothic Revival church 26-4x44-5ft front east, steep front gable wood shingles, shiplap, 4/4 windows shutters, central pedimented entrance, no tower
arch_front(b,FRONT,t=0.5,w=1.5,h0=0.1,h1=3.0)
# render1 fix: compared render1 vs nomination photo/text; largest discrepancy corrected -- gablet(b,FRONT,t=0.5,w=2.4,h0=4.2,h=8.4)
gablet(b,FRONT,t=0.5,w=2.4,h0=4.2,h=8.4)
# independent reviewer (tranche26, did not sculpt): entry narrowed, azimuth corrected; held confirmed (footprint long axis N-S vs 26-4x44-5ft east-front church, embedded photos)
finish(b,EAVE,TOTAL,['1-story Gothic Revival church 26-4x44-5ft front east, steep front gable wood shingles, shiplap, 4/4 windows shutters, central pedimented entrance, no tower; photos embedded in Text PDF, Photos PDF not digitized','Queue footprint 84m2 height 2.928349018096924 floors None score 45.0 front edge 2 (85deg)'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain','Render iteration in REVIEW','Colours inferred where nomination photos are B&W','HELD: footprint-orientation-wrong: 6.2x17.9m long axis N-S with 4.8m east/west ends vs nomination 8.0m-wide east front x13.5m long'],materials=[{'kind':'nominationText','url':'https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/13000804.pdf','cache':'conflation/oregon/cache/13000804-Text.pdf','note':'photos embedded in Text PDF; Photos PDF is placeholder/not-digitized'},{'kind':'nominationPhotos','url':'https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/13000804.pdf','cache':'conflation/oregon/cache/13000804-Photos.pdf','note':'placeholder/not digitized'},{'kind':'nrhpAsset','url':'https://npgallery.nps.gov/AssetDetail/NRIS/13000804'}],held=True,held_reason='footprint-orientation-wrong: 6.2x17.9m long axis N-S with 4.8m east/west ends vs nomination 8.0m-wide east front x13.5m long',mismatch='footprint-orientation-wrong: 6.2x17.9m long axis N-S with 4.8m east/west ends vs nomination 8.0m-wide east front x13.5m long',az=AZ,height_note='Eave/total from nomination stories/form + photo, checked vs Overture height')
