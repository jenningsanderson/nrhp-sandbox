# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 92000664 Sweeney House, Medford -- MANUAL bespoke re-sculpt, Oregon Jackson/Marion held rematch 2026-12-28.
# Evidence read/viewed 2026-12-28: nomination Text PDF (Section 7) + Photos PDF
# pages viewed (cache conflation/oregon-jackson-marion/cache/92000664-*.pdf).
# 2st French Renaissance, asymmetrical, high hip clipped gables, bullseye dormers, brick/stucco, multilight casements, 32x36ft+8ft alcove; photos W front/S/N
# Match: REASSIGNED f9e80d1f 109m2 9.7x12.8m at 2336 Table Rock (address point adjacent), vs 9.8x11.0m+alcove; old/nearest 0da2e3d1 contains 2386 rejected, de040a77/ef56db92 2402 rejected
# Latest Overture 2026-12-16.0 via STAC, per-target +1km envelope (phase1.json).
from _oregon_rematch_builder import *
REF='92000664'; EAVE=6.4; TOTAL=10.2
NAME='Sweeney, Dr. Charles T. and Mary, House'
# Overture footprints the model is built on; county index.yaml lists the same versions.
FOOTPRINTS=[
 {'gersId':'f9e80d1f-dbe8-4c93-a614-a9e49ca3efb3','version':3,
  'outline':[[-122.8846499,42.352159],[-122.8847211,42.352143],[-122.8846761,42.352033],[-122.8845631,42.3520583],[-122.8845932,42.352132],[-122.884635,42.3521226],[-122.8846499,42.352159]]},
]
b=B(REF,NAME,FOOTPRINTS,wall=(0.74,0.64,0.54),roof=(0.34,0.30,0.27),trim=(0.88,0.84,0.76))
volume(b,6.4,'hip',10.2); band(b,0,0.6,'stone',0.09); band(b,3.3,3.55,'trim',0.1)
panels(b,1,4,0.9,2.8,w=1.0,doors={1}); panels(b,1,4,3.9,5.9,w=1.0)
panels(b,3,3,0.9,2.8,w=1.0); panels(b,3,3,3.9,5.9,w=1.0)
dormer(b,-2,2,7.0,w=1.2,d=1.3,h=1.1,yaw=-2.84); dormer(b,3,-2,7.0,w=1.2,d=1.3,h=1.1,yaw=0.3)
b.chimney(2,1,h=10.6)
finish(b,'jackson')
