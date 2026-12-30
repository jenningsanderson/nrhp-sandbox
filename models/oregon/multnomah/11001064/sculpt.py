#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 11001064 Livingston, C.J., House, Portland -- MANUAL bespoke sculpt, Oregon tranche29 (final29).
# Evidence read/viewed: 2st wood lap-siding house, asymmetrical facade arched entry, tower element, concrete basement hillside; embedded photos gabled tower bay
# Footprint-rooted on Overture GERS 55e8a771-3807-4429-9959-066c6751e863 (queue area 147 m2, height 5.9, floors 2, score 34.5). Front edge 9 (10.5 m).
import sys,math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B,record,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'55e8a771-3807-4429-9959-066c6751e863','version':1,
  'outline':[[-122.7053772,45.5265763],[-122.7053777,45.5265912],[-122.7054439,45.526593],[-122.7054435,45.5265825],[-122.7054776,45.5265818],[-122.705477,45.5265669],[-122.7054962,45.5265665],[-122.7054996,45.5264915],[-122.7054591,45.5264893],[-122.7054586,45.5264788],[-122.7053244,45.5264814],[-122.7053225,45.5265414],[-122.7053353,45.5265411],[-122.7053365,45.5265711],[-122.7053473,45.5265768],[-122.7053772,45.5265763]]},
]
footprints.use(FOOTPRINTS, name='Livingston, C.J., House')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
from _oregon_review_helpers import porch_cols,bay,turret,arch_front,belvedere,monitor,chimney_at,gablet,band2,cap
REF='11001064'; AZ=-28; EAVE=6.2; TOTAL=9.0; FRONT=9
b=B(REF,wall=(0.62, 0.58, 0.5),roof=(0.34, 0.31, 0.28),trim=(0.90,0.86,0.76),accent=(0.28,0.30,0.32)); b.colors['brick']=(0.56,0.34,0.28); b.colors['stone']=(0.62,0.60,0.55)
b.walls(EAVE,mat='wall')
band(b,0.0,0.55,'stone',0.10)  # foundation plinth from nomination
b.gable_roof(EAVE,TOTAL,hip=False)
panels(b,1,2,0.85,2.40,w=0.95,arch=True)  # edge 1 L=5.2m floor0
panels(b,1,2,3.65,5.20,w=0.95,arch=True)  # edge 1 L=5.2m floor1
panels(b,3,1,0.85,2.40,w=0.95,arch=True)  # edge 3 L=2.7m floor0
panels(b,3,1,3.65,5.20,w=0.95,arch=True)  # edge 3 L=2.7m floor1
panels(b,6,2,0.85,2.40,w=0.95,arch=True)  # edge 6 L=8.3m floor0
panels(b,6,2,3.65,5.20,w=0.95,arch=True)  # edge 6 L=8.3m floor1
panels(b,7,1,0.85,2.40,w=0.95,arch=True)  # edge 7 L=3.2m floor0
panels(b,7,1,3.65,5.20,w=0.95,arch=True)  # edge 7 L=3.2m floor1
panels(b,9,3,0.85,2.40,w=0.95,arch=True,door_at=1)  # edge 9 L=10.5m floor0
panels(b,9,3,3.65,5.20,w=0.95,arch=True)  # edge 9 L=10.5m floor1
panels(b,10,2,0.85,2.40,w=0.95,arch=True)  # edge 10 L=6.6m floor0
panels(b,10,2,3.65,5.20,w=0.95,arch=True)  # edge 10 L=6.6m floor1
panels(b,12,1,0.85,2.40,w=0.95,arch=True)  # edge 12 L=3.3m floor0
panels(b,12,1,3.65,5.20,w=0.95,arch=True)  # edge 12 L=3.3m floor1
turret(b,b.pts[FRONT][0],b.pts[FRONT][1],r=1.9,h=7.6,spire=2.2); arch_front(b,FRONT,t=0.55,w=2.2,h0=0.1,h1=3.4)  # principal feature(s) from Section 7/photo
# render1 fix: compared vs nomination photo; added/emphasised bay feature(s) from Section 7/photo
bay(b,FRONT,t=0.25,w=2.8,depth=0.9,h0=0.4,h1=2.85); bay(b,FRONT,t=0.25,w=2.8,depth=0.9,h0=3.35,h1=5.8)  # reviewer: bay glass slab split per story; chimney_at(b,b.cx+3,b.cy,9.6)
# Independent reviewer fix (tranche29, separate agent): bay glass slab split per story; turret glass band broken by wall band, azimuth to south front (embedded photo)
band2(b,3.1,3.45,'wall',0.18)
finish(b,EAVE,TOTAL,['2st wood lap-siding house, asymmetrical facade arched entry, tower element, concrete basement hillside; embedded photos gabled tower bay','Queue footprint 147m2 height 5.9 floors 2 score 34.5 front edge 9'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW', 'Colours inferred where nomination photos are B&W', 'Photos PDF not digitized (PNG placeholder); embedded nomination photos in Text PDF viewed instead'],materials=[{'kind': 'nominationText', 'url': 'https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/11001064.pdf', 'cache': 'conflation/oregon/cache/11001064-Text.pdf', 'note': 'embedded photos viewed; Photos PDF returned PNG placeholder, not digitized'}, {'kind': 'nominationPhotos', 'url': 'https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/11001064.pdf', 'cache': 'conflation/oregon/cache/11001064-Photos.pdf', 'note': 'PNG placeholder returned, not a digitized photo PDF'}, {'kind': 'nrhpAsset', 'url': 'https://npgallery.nps.gov/AssetDetail/NRIS/11001064'}],held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form + photo, checked vs Overture height')
