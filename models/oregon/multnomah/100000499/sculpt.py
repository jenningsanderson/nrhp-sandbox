#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 100000499 Alco Apartments, Portland -- MANUAL bespoke sculpt, Oregon tranche29 (final29).
# Evidence read/viewed: Alco Apartments 3st beige brick 60x100ft, storefront ground floor, metal cornice parapet brick banding lightwell; embedded color photo brick front
# Footprint-rooted on Overture GERS ee97ef21-3b63-47b0-8040-62554996a022 (queue area 14 m2, height None, floors 1, score 34.2). Front edge 0 (4.3 m).
import sys,math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B,record,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'ee97ef21-3b63-47b0-8040-62554996a022','version':1,
  'outline':[[-122.6113367,45.5238119],[-122.611337,45.5238511],[-122.6113774,45.5238512],[-122.6113771,45.5238121],[-122.6113367,45.5238119]]},
]
footprints.use(FOOTPRINTS, name='Alco Apartments')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
from _oregon_review_helpers import porch_cols,bay,turret,arch_front,belvedere,monitor,chimney_at,gablet,band2,cap
REF='100000499'; AZ=60; EAVE=11.6; TOTAL=12.2; FRONT=0
b=B(REF,wall=(0.76, 0.66, 0.52),roof=(0.38, 0.36, 0.34),trim=(0.90,0.86,0.76),accent=(0.28,0.30,0.32)); b.colors['brick']=(0.56,0.34,0.28); b.colors['stone']=(0.62,0.60,0.55)
b.walls(EAVE,mat='wall')
band(b,0.0,0.55,'stone',0.10)  # foundation plinth from nomination
b.flat_roof(EAVE); cap(b,EAVE+0.02)
panels(b,0,1,0.85,2.40,w=0.95,arch=False,door_at=0)  # edge 0 L=4.3m floor0
panels(b,0,1,4.52,6.07,w=0.95,arch=False)  # edge 0 L=4.3m floor1
panels(b,0,1,8.18,9.73,w=0.95,arch=False)  # edge 0 L=4.3m floor2
panels(b,1,1,0.85,2.40,w=0.95,arch=False)  # edge 1 L=3.2m floor0
panels(b,1,1,4.52,6.07,w=0.95,arch=False)  # edge 1 L=3.2m floor1
panels(b,1,1,8.18,9.73,w=0.95,arch=False)  # edge 1 L=3.2m floor2
panels(b,2,1,0.85,2.40,w=0.95,arch=False)  # edge 2 L=4.3m floor0
panels(b,2,1,4.52,6.07,w=0.95,arch=False)  # edge 2 L=4.3m floor1
panels(b,2,1,8.18,9.73,w=0.95,arch=False)  # edge 2 L=4.3m floor2
panels(b,3,1,0.85,2.40,w=0.95,arch=False)  # edge 3 L=3.2m floor0
panels(b,3,1,4.52,6.07,w=0.95,arch=False)  # edge 3 L=3.2m floor1
panels(b,3,1,8.18,9.73,w=0.95,arch=False)  # edge 3 L=3.2m floor2
band2(b,11.1,11.7,'accent',0.2); arch_front(b,FRONT,t=0.5,w=2.0,h0=0.1,h1=3.4)  # principal feature(s) from Section 7/photo
# render1 fix: compared vs nomination photo; added/emphasised band2 feature(s) from Section 7/photo
band2(b,3.9,4.25,'trim',0.14); band2(b,7.8,8.15,'trim',0.14)
# Independent reviewer fix (tranche29, separate agent): held confirmed (14m2 fragment vs 60x100ft); entry arch narrowed, azimuth 3/4
finish(b,EAVE,TOTAL,['Alco Apartments 3st beige brick 60x100ft, storefront ground floor, metal cornice parapet brick banding lightwell; embedded color photo brick front','Queue footprint 14m2 height None floors 1 score 34.2 front edge 0'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW', 'Colours inferred where nomination photos are B&W', 'Photos PDF not digitized (PNG placeholder); embedded nomination photos in Text PDF viewed instead', 'HELD: Footprint 14m2 3x4m fragment vs 60x100ft 3st apartment building; fragment only, needs rematch'],materials=[{'kind': 'nominationText', 'url': 'https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100000499.pdf', 'cache': 'conflation/oregon/cache/100000499-Text.pdf', 'note': 'embedded photos viewed; Photos PDF returned PNG placeholder, not digitized'}, {'kind': 'nominationPhotos', 'url': 'https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100000499.pdf', 'cache': 'conflation/oregon/cache/100000499-Photos.pdf', 'note': 'PNG placeholder returned, not a digitized photo PDF'}, {'kind': 'nrhpAsset', 'url': 'https://npgallery.nps.gov/AssetDetail/NRIS/100000499'}],held=True,held_reason='Footprint 14m2 3x4m fragment vs 60x100ft 3st apartment building; fragment only, needs rematch',mismatch='footprint-mismatch',az=AZ,height_note='Eave/total from nomination stories/form + photo, checked vs Overture height')
