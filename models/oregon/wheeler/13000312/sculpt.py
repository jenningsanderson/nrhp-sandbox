#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 13000312 Fossil Public School, Fossil -- MANUAL bespoke sculpt, Oregon tranche25.
# Evidence read/viewed: 2st Classical Revival Fossil school 1924, stucco/sandstone, about 141x57ft, shallow west projecting bays, metal hip roof, cupola and brick chimney; embedded photo side/front
# Footprint-rooted on Overture GERS f07c0f62-2d1a-4d24-b955-ee887afbe943 (queue area 838 m2, height 7.995823860168457, floors None, score 65.0). Front edge 3 (W, 26.7 m).
import sys,math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B,record,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'f07c0f62-2d1a-4d24-b955-ee887afbe943','version':3,
  'outline':[[-120.2123568,45.0003758],[-120.2126107,45.0003752],[-120.2126103,45.0002971],[-120.2125804,45.0002971],[-120.2125793,45.0000552],[-120.2126087,45.0000551],[-120.2126083,44.9999702],[-120.2123549,44.9999708],[-120.2123568,45.0003758]]},
]
footprints.use(FOOTPRINTS, name='Fossil Public School')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF='13000312'; AZ=305; EAVE=7.2; TOTAL=10.8; FRONT=3
b=B(REF,wall=(0.88,0.85,0.78),roof=(0.45,0.36,0.28),trim=(0.90,0.86,0.76),accent=(0.28,0.30,0.32)); b.colors['brick']=(0.56,0.34,0.28); b.colors['stone']=(0.62,0.60,0.55)
b.walls(EAVE,mat='wall')
band(b,0.0,0.55,'stone',0.10)  # foundation/basement plinth from nomination
b.gable_roof(EAVE,TOTAL,hip=True)  # footprint-rooted hip (render1 prism overhung on diagonal plans)
panels(b,0,6,0.85,2.75,w=0.95,arch=False,door_at=None)  # edge 0 L=20.0m floor0
panels(b,0,6,4.45,6.35,w=0.95,arch=False,door_at=None)  # edge 0 L=20.0m floor1
panels(b,1,3,0.85,2.75,w=0.95,arch=False,door_at=None)  # edge 1 L=8.6m floor0
panels(b,1,3,4.45,6.35,w=0.95,arch=False,door_at=None)  # edge 1 L=8.6m floor1
panels(b,3,8,0.85,2.75,w=0.95,arch=False,door_at=4)  # edge 3 L=26.7m floor0
panels(b,3,8,4.45,6.35,w=0.95,arch=False,door_at=None)  # edge 3 L=26.7m floor1
panels(b,5,3,0.85,2.75,w=0.95,arch=False,door_at=None)  # edge 5 L=9.4m floor0
panels(b,5,3,4.45,6.35,w=0.95,arch=False,door_at=None)  # edge 5 L=9.4m floor1
panels(b,6,6,0.85,2.75,w=0.95,arch=False,door_at=None)  # edge 6 L=19.9m floor0
panels(b,6,6,4.45,6.35,w=0.95,arch=False,door_at=None)  # edge 6 L=19.9m floor1
panels(b,7,11,0.85,2.75,w=0.95,arch=False,door_at=None)  # edge 7 L=44.8m floor0
panels(b,7,11,4.45,6.35,w=0.95,arch=False,door_at=None)  # edge 7 L=44.8m floor1
# render1 fix: cupola missing; belvedere, chimney and entry portico added
from _oregon_review_helpers import porch_cols,bay,turret,arch_front,belvedere,monitor,chimney_at,gablet,band2,cap
belvedere(b,-1.59,-2.47,w=3.0,d=3.0,h0=10.60,h=12.60)
chimney_at(b,8.27,-2.47,11.50,s=0.95)
band2(b,6.65,7.08,'trim',0.20)
band2(b,3.42,3.78,'accent',0.16)
porch_cols(b,FRONT,width_frac=0.35,h=3.40,depth=2.0,ncols=4)
# Independent reviewer fix (tranche25, separate agent): cupola enlarged/raised above hip peak, tall portico columns replaced by arched entry bay (embedded exterior photo), stucco white + brown metal roof
arch_front(b,FRONT,t=0.5,w=3.40,h0=0.15,h1=5.80,mat='trim')  # reviewer: arched entry bay with columns (embedded photo p32)
finish(b,EAVE,TOTAL,['2st Classical Revival Fossil school 1924, stucco/sandstone, about 141x57ft, shallow west projecting bays, metal hip roof, cupola and brick chimney; embedded photo side/front','Queue footprint 838m2 height 7.995823860168457 floors None score 65.0 front edge 3 (W)'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW', 'Colours inferred where nomination photos are B&W'],materials=[{'kind':'nominationTextEmbeddedPhotos','url':'https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/13000312.pdf','cache':'conflation/oregon/cache/13000312-Text.pdf','note':'Photos PDF is placeholder; exterior photo embedded in Text PDF and viewed'},{'kind':'nrhpAsset','url':'https://npgallery.nps.gov/AssetDetail/NRIS/13000312'}],held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form + photo, checked vs Overture height')
