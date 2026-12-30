# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 80003318 Eddings-Provost House, Ashland -- MANUAL bespoke re-sculpt, Oregon Jackson/Marion held rematch 2026-12-28.
# Evidence read/viewed 2026-12-28: nomination Text PDF (Section 7) + Photos PDF
# pages viewed (cache conflation/oregon-jackson-marion/cache/80003318-*.pdf).
# Queen Anne/Eastlake 36x32ft + west 2.5st polygonal bay, steep gables imbricated shingles, wraparound veranda tapered columns, stone foundation; photos north front/W
# Match: REASSIGNED 0a9db3f9 contains exact 364 Vista, 182m2 articulated vs 107m2+bay/veranda; old e28b832c 45m2 contains 364-1/2 fragment rejected, ff66ce2d 385 Pearl rejected
# Latest Overture 2026-12-16.0 via STAC, per-target +1km envelope (phase1.json).
from _oregon_rematch_builder import *
REF='80003318'; EAVE=6.0; TOTAL=10.4
NAME='Eddings-Provost House'
# Overture footprints the model is built on; county index.yaml lists the same versions.
FOOTPRINTS=[
 {'gersId':'0a9db3f9-dae5-43cb-840f-34bbc4d85732','version':3,
  'outline':[[-122.711115,42.1929135],[-122.7110105,42.192915],[-122.7110119,42.1929687],[-122.7110562,42.192968],[-122.7110586,42.1930545],[-122.7111965,42.1930524],[-122.7111955,42.1930157],[-122.7112197,42.1930153],[-122.7112182,42.1929617],[-122.7111539,42.1929626],[-122.7111534,42.1929438],[-122.7111159,42.1929443],[-122.711115,42.1929135]]},
]
b=B(REF,NAME,FOOTPRINTS,wall=(0.85,0.81,0.73),roof=(0.36,0.33,0.30),trim=(0.94,0.91,0.85))
volume(b,6.0,'gable',10.4); band(b,0,0.6,'stone',0.1)
panels(b,4,4,0.9,2.8,w=0.95,doors={2}); panels(b,4,4,3.9,5.7,w=0.95)
porch_cols(b,4,width_frac=0.9,h=3.1,depth=2.0,ncols=5)
gablet(b,4,t=0.5,w=4.6,h0=5.5,h=10.2); turret(b,-7,0,r=1.9,h=7.6,spire=2.6)
# JUDGE r1: blank side elevations
for e,c in [(0,4),(3,4),(7,3)]: panels(b,e,c,0.9,2.8,w=0.95); panels(b,e,c,3.9,5.7,w=0.9)
finish(b,'jackson')
