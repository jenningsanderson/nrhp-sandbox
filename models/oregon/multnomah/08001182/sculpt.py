#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 08001182 Bohnsen Cottages, Portland -- MANUAL bespoke sculpt, Oregon tranche25.
# Evidence read/viewed: Five 1st Spanish Colonial Revival stucco cottages 1926, low tile hip/gable roofs, garages below slope; photo street row, model is matched single cottage only
# Footprint-rooted on Overture GERS f9a26c8c-3559-4370-8ff1-c7d44c80599f (queue area 80 m2, height 4.5, floors None, score 79.9). Front edge 2 (S, 10.6 m).
import sys,math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B,record,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'f9a26c8c-3559-4370-8ff1-c7d44c80599f','version':1,
  'outline':[[-122.6985894,45.509692],[-122.6987175,45.509728],[-122.6987514,45.509669],[-122.6986253,45.5096335],[-122.6986181,45.5096461],[-122.6986057,45.5096426],[-122.6985829,45.5096826],[-122.6985932,45.5096854],[-122.6985894,45.509692]]},
]
footprints.use(FOOTPRINTS, name='Bohnsen Cottages')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF='08001182'; AZ=10; EAVE=3.6; TOTAL=5.2; FRONT=2
b=B(REF,wall=(0.86, 0.82, 0.72),roof=(0.55, 0.32, 0.24),trim=(0.90,0.86,0.76),accent=(0.28,0.30,0.32)); b.colors['brick']=(0.56,0.34,0.28); b.colors['stone']=(0.62,0.60,0.55)
b.walls(EAVE,mat='wall')
band(b,0.0,0.55,'stone',0.10)  # foundation/basement plinth from nomination
b.gable_roof(EAVE,TOTAL,hip=True)  # footprint-rooted hip (render1 prism overhung on diagonal plans)
panels(b,0,3,0.85,2.75,w=0.95,arch=False,door_at=None)  # edge 0 L=10.8m floor0
panels(b,1,2,0.85,2.75,w=0.95,arch=False,door_at=None)  # edge 1 L=7.0m floor0
panels(b,2,3,0.85,2.75,w=0.95,arch=False,door_at=1)  # edge 2 L=10.6m floor0
panels(b,5,1,0.85,2.75,w=0.95,arch=False,door_at=None)  # edge 5 L=4.8m floor0
# render1 fix: tile hip and arched entry weak; porch and arch added, complex caveat in gaps
from _oregon_review_helpers import porch_cols,bay,turret,arch_front,belvedere,monitor,chimney_at,gablet,band2,cap
porch_cols(b,FRONT,width_frac=0.45,h=2.20,depth=1.6,ncols=3)
arch_front(b,FRONT,t=0.5,w=2.20,h0=0.15,h1=2.80)
# Independent reviewer fix (tranche25, separate agent): porch/arch reduced to single-cottage scale, chimney added, azimuth to street front; complex caveat retained (matched single cottage only)
chimney_at(b,0.0,0.0,6.10,mat='brick',s=0.65)  # reviewer: cottage chimney (photo row)
finish(b,EAVE,TOTAL,['Five 1st Spanish Colonial Revival stucco cottages 1926, low tile hip/gable roofs, garages below slope; photo street row, model is matched single cottage only','Queue footprint 80m2 height 4.5 floors None score 79.9 front edge 2 (S)'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW', 'Colours inferred where nomination photos are B&W', 'Complex/estate: only matched building modelled, other contributing resources not in packet'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form + photo, checked vs Overture height')
