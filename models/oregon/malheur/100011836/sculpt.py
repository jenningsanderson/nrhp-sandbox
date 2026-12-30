#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 100011836 Owyhee Grocery, Nyssa -- MANUAL bespoke sculpt, Oregon final tranche28.
# Evidence read/viewed: SUBSTITUTE Oregon SHPO nomination SG100011836 (NPS PDFs not digitized, PNG placeholders): 1933 Owyhee Grocery 1-story irregular ~3600sqft, gable roof, NE parapeted gable petrified wood+volcanic rock facade central arched doorway flanked window+door each side, NW/SE additions log/dark siding; SHPO photos NE facade
# Footprint-rooted on Overture GERS 4e95758b-1eb9-4689-a7a9-e0c95c65f97f (queue area 397 m2, height 3.148512363433838, floors None, score 34.8). Front edge 1 (NE, 25.2 m).
import sys,math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B,record,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'4e95758b-1eb9-4689-a7a9-e0c95c65f97f','version':2,
  'outline':[[-117.0559399,43.7946045],[-117.0557575,43.7947342],[-117.0559788,43.7948963],[-117.0560422,43.7948512],[-117.0559853,43.7948096],[-117.0560156,43.7947881],[-117.0559876,43.7947676],[-117.0560637,43.7947135],[-117.0560257,43.7946857],[-117.0560384,43.7946766],[-117.0559399,43.7946045]]},
]
footprints.use(FOOTPRINTS, name='Owyhee Grocery')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
from _oregon_review_helpers import porch_cols,bay,turret,arch_front,belvedere,monitor,chimney_at,gablet,band2,cap
REF='100011836'; AZ=120; EAVE=3.8; TOTAL=7.6; FRONT=1
b=B(REF,wall=(0.55, 0.42, 0.32),roof=(0.45, 0.42, 0.4),trim=(0.85, 0.8, 0.72),accent=(0.25,0.28,0.32)); b.colors['brick']=(0.56,0.34,0.28); b.colors['stone']=(0.62,0.60,0.55)
b.walls(EAVE,mat='wall')
band(b,0.0,0.55,'stone',0.10)  # foundation plinth
b.gable_roof(EAVE,TOTAL,hip=False)  # gable roof, footprint-rooted
panels(b,0,6,0.85,2.70,w=0.95,arch=False,door_at=None)  # edge 0 L=20.5m floor0
panels(b,1,7,0.85,2.70,w=0.95,arch=True,door_at=3)  # edge 1 L=25.2m floor0
panels(b,2,2,0.85,2.70,w=0.95,arch=False,door_at=None)  # edge 2 L=7.1m floor0
panels(b,3,2,0.85,2.70,w=0.95,arch=False,door_at=None)  # edge 3 L=6.5m floor0
panels(b,4,1,0.85,2.70,w=0.95,arch=False,door_at=None)  # edge 4 L=3.4m floor0
panels(b,5,1,0.85,2.70,w=0.95,arch=False,door_at=None)  # edge 5 L=3.2m floor0
panels(b,6,3,0.85,2.70,w=0.95,arch=False,door_at=None)  # edge 6 L=8.6m floor0
panels(b,7,1,0.85,2.70,w=0.95,arch=False,door_at=None)  # edge 7 L=4.3m floor0
panels(b,9,3,0.85,2.70,w=0.95,arch=False,door_at=None)  # edge 9 L=11.2m floor0
# render1 fix: parapeted gable/arch entry underscaled; enlarged gablet and arch front
arch_front(b,FRONT,t=0.5,w=2.60,h0=0.10,h1=3.60)  # arched entry/opening
gablet(b,FRONT,t=0.5,w=5.20,h0=3.20,h=7.70)  # front cross-gable
# independent review fix: substitute SHPO source labelled; azimuth to NE parapeted-gable facade, peak raised to documented 25ft, petrified-wood facade darkened to amber/brown stone, arched doorway scaled
finish(b,EAVE,TOTAL,['SUBSTITUTE Oregon SHPO nomination SG100011836 (NPS PDFs not digitized, PNG placeholders): 1933 Owyhee Grocery 1-story irregular ~3600sqft, gable roof, NE parapeted gable petrified wood+volcanic rock facade central arched doorway flanked window+door each side, NW/SE additions log/dark siding; SHPO photos NE facade', 'Queue footprint 397m2 height 3.148512363433838 floors None score 34.8 front edge 1 (NE)'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW', 'Colours inferred where nomination photos are B&W', 'SUBSTITUTE: NPS Text/Photos PDFs not digitized (PNG placeholders in cache); Oregon SHPO nomination SG100011836 used, cached as 100011836-Substitute-SHPO.pdf'],materials=[{'kind': 'substituteNominationSHPO', 'url': 'https://heritagedata.prd.state.or.us/historic/index.cfm?do=main.loadFile&load=NR_Noms/SG100011836.pdf', 'cache': 'conflation/oregon/cache/100011836-Substitute-SHPO.pdf'}, {'kind': 'nrhpAsset', 'url': 'https://npgallery.nps.gov/AssetDetail/NRIS/100011836'}],held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form + photo, checked vs Overture height')
