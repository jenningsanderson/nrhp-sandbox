# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 82001506 Nininger House, Ashland -- MANUAL bespoke re-sculpt, Oregon Jackson/Marion held rematch 2026-12-28.
# Evidence read/viewed 2026-12-28: nomination Text PDF (Section 7) + Photos PDF
# pages viewed (cache conflation/oregon-jackson-marion/cache/82001506-*.pdf).
# Tudor Bungalow concrete block 1.5st 30x50ft incl veranda, longitudinal+cross gables, double-tier wrap veranda NE block piers, half-timber stucco gables, 3 chimneys; photos historic/E
# Match: LOBE/merged: old d22edcda contains exact 80 Hargadine, 186m2 vs 139m2 incl veranda; e57f8964 contains 102 S Pioneer rejected (NRHP point inside it, address sequence), 2ae0c00a 106 rejected
# Latest Overture 2026-12-16.0 via STAC, per-target +1km envelope (phase1.json).
from _oregon_rematch_builder import *
REF='82001506'; EAVE=4.4; TOTAL=7.8
NAME='Nininger, Amos and Vera, House'
# Overture footprints the model is built on; county index.yaml lists the same versions.
FOOTPRINTS=[
 {'gersId':'d22edcda-a2e0-49b5-b1ed-529476b79e7c','version':3,
  'outline':[[-122.7147867,42.195348],[-122.7147185,42.1955058],[-122.7148353,42.1955335],[-122.7149035,42.1953757],[-122.7147867,42.195348]]},
]
b=B(REF,NAME,FOOTPRINTS,wall=(0.70,0.62,0.52),roof=(0.35,0.32,0.29),trim=(0.90,0.86,0.78))
volume(b,4.4,'gable',7.8); band(b,0,0.55,'stone',0.09)
panels(b,1,3,0.9,2.7,w=0.95,doors={1}); panels(b,0,5,0.9,2.7,w=0.95)
porch_cols(b,1,width_frac=0.9,h=3.0,depth=2.0,ncols=4); porch_cols(b,0,width_frac=0.6,h=3.0,depth=1.8,ncols=4)
gablet(b,1,t=0.5,w=4.2,h0=3.9,h=7.6)
for x,y in [(-4,4),(3,-3),(5,5)]: b.chimney(x,y,h=8.2)
finish(b,'jackson')
