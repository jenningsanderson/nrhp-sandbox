#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 14000180 Oregon City Carnegie Library, Oregon City -- MANUAL bespoke sculpt, Oregon tranche25.
# Evidence read/viewed: 1st+basement American Renaissance/Georgian Revival Carnegie library, red/yellow brick, paired pilasters, central pedimented portico, window bands, modillion entablature; embedded photo primary facade
# Footprint-rooted on Overture GERS 50ae14cc-ad15-4672-8623-f7401cf11628 (queue area 1271 m2, height 7.0, floors None, score 69.0). Front edge 9 (W, 17.6 m).
import sys,math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from _oregon_builder import B,record,ROOT
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF='14000180'; AZ=305; EAVE=5.8; TOTAL=7.6; FRONT=9
b=B(REF,wall=(0.58, 0.3, 0.24),roof=(0.4, 0.38, 0.35),trim=(0.90,0.86,0.76),accent=(0.28,0.30,0.32)); b.colors['brick']=(0.56,0.34,0.28); b.colors['stone']=(0.62,0.60,0.55)
b.walls(EAVE,mat='wall')
band(b,0.0,0.55,'stone',0.10)  # foundation/basement plinth from nomination
b.flat_roof(EAVE)
panels(b,0,3,0.85,2.75,w=0.95,arch=False,door_at=None)  # edge 0 L=11.8m floor0
panels(b,1,2,0.85,2.75,w=0.95,arch=False,door_at=None)  # edge 1 L=6.4m floor0
panels(b,3,2,0.85,2.75,w=0.95,arch=False,door_at=None)  # edge 3 L=7.7m floor0
panels(b,5,2,0.85,2.75,w=0.95,arch=False,door_at=None)  # edge 5 L=7.3m floor0
panels(b,6,4,0.85,2.75,w=0.95,arch=False,door_at=None)  # edge 6 L=13.0m floor0
panels(b,8,2,0.85,2.75,w=0.95,arch=False,door_at=None)  # edge 8 L=6.1m floor0
panels(b,9,5,0.85,2.75,w=1.35,arch=False,door_at=2)  # edge 9 L=17.6m floor0
panels(b,11,1,0.85,2.75,w=0.95,arch=False,door_at=None)  # edge 11 L=4.5m floor0
panels(b,12,4,0.85,2.75,w=0.95,arch=False,door_at=None)  # edge 12 L=13.3m floor0
panels(b,15,3,0.85,2.75,w=0.95,arch=False,door_at=None)  # edge 15 L=10.4m floor0
panels(b,17,6,0.85,2.75,w=0.95,arch=False,door_at=None)  # edge 17 L=20.0m floor0
panels(b,19,3,0.85,2.75,w=0.95,arch=False,door_at=None)  # edge 19 L=10.6m floor0
panels(b,22,4,0.85,2.75,w=0.95,arch=False,door_at=None)  # edge 22 L=13.2m floor0
panels(b,23,4,0.85,2.75,w=0.95,arch=False,door_at=None)  # edge 23 L=14.4m floor0
panels(b,24,3,0.85,2.75,w=0.95,arch=False,door_at=None)  # edge 24 L=10.6m floor0
# render1 fix: pedimented portico added; oversize held flag retained
from _oregon_review_helpers import porch_cols,bay,turret,arch_front,belvedere,monitor,chimney_at,gablet,band2,cap
porch_cols(b,FRONT,width_frac=0.40,h=4.20,depth=2.2,ncols=4)
band2(b,5.25,5.68,'trim',0.20)
# reviewer: floating awning removed
# Independent reviewer fix (tranche25, separate agent): held confirmed; floating awning removed, portico reduced + pediment added, pilaster/entablature bands
gablet(b,FRONT,t=0.5,w=6.00,h0=4.90,h=7.40)  # reviewer: central pedimented portico (embedded photo)
finish(b,EAVE,TOTAL,['1st+basement American Renaissance/Georgian Revival Carnegie library, red/yellow brick, paired pilasters, central pedimented portico, window bands, modillion entablature; embedded photo primary facade','Queue footprint 1271m2 height 7.0 floors None score 69.0 front edge 9 (W)'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW', 'Colours inferred where nomination photos are B&W', 'HELD: Footprint 1271m2 bbox50x47m vs original library about 58x68ft (367m2); merges later expansion/adjacent mass, needs rematch'],materials=[{'kind':'nominationTextEmbeddedPhotos','url':'https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/14000180.pdf','cache':'conflation/oregon/cache/14000180-Text.pdf','note':'Photos PDF is placeholder; exterior photo embedded in Text PDF and viewed'},{'kind':'nrhpAsset','url':'https://npgallery.nps.gov/AssetDetail/NRIS/14000180'}],held=True,held_reason='Footprint 1271m2 bbox50x47m vs original library about 58x68ft (367m2); merges later expansion/adjacent mass, needs rematch',mismatch='footprint-mismatch',az=AZ,height_note='Eave/total from nomination stories/form + photo, checked vs Overture height')
