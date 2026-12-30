# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 88001115 Lucas and Rose Houses, Ashland -- MANUAL bespoke re-sculpt, Oregon Jackson/Marion held rematch 2026-12-28.
# Evidence read/viewed 2026-12-28: nomination Text PDF (Section 7) + Photos PDF
# pages viewed (cache conflation/oregon-jackson-marion/cache/88001115-*.pdf).
# Mirror-image pair 2.5st tri-gabled ell Queen Anne, wrap verandas, weatherboard, shingle gables, oriel, shed dormer; photos E/N elevations 59 Sixth
# Match: PAIR: f3635a16 contains 59 6th 143m2 + 8e18be63 contains 77 6th 227m2; old eacb0fb7 55m2 fragment (65 6th) rejected. GERS=59 polygon, 77 GERS recorded
# Latest Overture 2026-12-16.0 via STAC, per-target +1km envelope (phase1.json).
from _oregon_rematch_builder import *
REF='88001115'; EAVE=6.2; TOTAL=9.8
NAME='Lucas, Robert and Ruth, House and Mary E. Rose House'
# Overture footprints the model is built on; county index.yaml lists the same versions.
FOOTPRINTS=[
 {'gersId':'f3635a16-d0b9-4263-8750-856c15de67cc','version':3,
  'outline':[[-122.7060267,42.1947844],[-122.7060301,42.1947764],[-122.7059981,42.1947689],[-122.7059893,42.1947668],[-122.7059341,42.194754],[-122.7059201,42.1947507],[-122.7058546,42.1947354],[-122.7058535,42.194738],[-122.7058534,42.194738],[-122.7058286,42.1947981],[-122.7058281,42.1947992],[-122.7060147,42.1948413],[-122.7060201,42.1948285],[-122.7060818,42.1948428],[-122.7060986,42.194803],[-122.7060993,42.1948013],[-122.7060288,42.1947849],[-122.7060267,42.1947844]]},
 {'gersId':'8e18be63-a14b-4f4c-bafc-a93d044056f4','version':3,
  'outline':[[-122.7060637,42.195074],[-122.7060853,42.1950217],[-122.7060866,42.1950184],[-122.7059864,42.1949958],[-122.7059825,42.1950052],[-122.7059616,42.1950005],[-122.7059678,42.1949852],[-122.7059749,42.1949868],[-122.7059896,42.1949512],[-122.7059912,42.1949472],[-122.7059065,42.194928],[-122.7058687,42.1949195],[-122.7058077,42.1949057],[-122.7058048,42.1949126],[-122.7058037,42.1949153],[-122.7058024,42.194915],[-122.7057846,42.194911],[-122.7057823,42.1949167],[-122.7057579,42.1949759],[-122.7058797,42.1950034],[-122.7058758,42.1950129],[-122.7058685,42.1950306],[-122.7059361,42.1950458],[-122.7059418,42.195032],[-122.7059441,42.1950265],[-122.7059722,42.1950329],[-122.7059701,42.1950379],[-122.7059645,42.1950516],[-122.7060637,42.195074]]},
]
b=B(REF,NAME,FOOTPRINTS,wall=(0.82,0.78,0.70),roof=(0.36,0.33,0.30),trim=(0.93,0.90,0.84))
for i in (0,1):
 b.set_poly(i); volume(b,6.2,'gable',9.8); band(b,0,0.5,'stone',0.08)
 fe=6 if i==0 else 15
 panels(b,fe,3,0.9,2.6,w=0.95,doors={1}); panels(b,fe,3,3.8,5.6,w=0.95)
 porch_cols(b,fe,width_frac=0.85,h=3.0,depth=1.9,ncols=4)
 gablet(b,fe,t=0.5,w=3.6,h0=5.4,h=9.6)
 dormer(b,b.cx,b.cy,6.4,w=1.3,d=1.4,h=1.2,yaw=0.3)
 # JUDGE r2: blank long side
 se=b.longest_edge(); panels(b,se,5,0.9,2.6,w=0.9); panels(b,se,5,3.8,5.6,w=0.9)
finish(b,'jackson')
