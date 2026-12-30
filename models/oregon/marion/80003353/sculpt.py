# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 80003353 R. C. Geer Farmhouse, Salem -- MANUAL bespoke re-sculpt, Oregon Jackson/Marion held rematch 2026-12-28.
# Evidence read/viewed 2026-12-28: nomination Text PDF (Section 7) + Photos PDF
# pages viewed (cache conflation/oregon-jackson-marion/cache/80003353-*.pdf).
# Federal 2st front wing 36ft + 1.5st back wing total 63ft, shiplap, gable roofs, 8ft embracing porch W/N, rock foundation; photos east front/south
# Match: REASSIGNED/LOBE 4d2556f2 contains exact 12390 Sunnyview 414m2 articulated farmstead mass vs farmhouse ~19m long; old 4979e1d9 68m2 fragment rejected, 8d01f4ba neighbour rejected. Lobe delineation judge fit
# Latest Overture 2026-12-16.0 via STAC, per-target +1km envelope (phase1.json).
from _oregon_rematch_builder import *
REF='80003353'; EAVE=5.8; TOTAL=9.2 # JUDGE r1: azimuth to west front
NAME='Geer, R. C., Farmhouse'
# Overture footprints the model is built on; county index.yaml lists the same versions.
FOOTPRINTS=[
 {'gersId':'4d2556f2-1052-4c01-9031-59cb13d7d6b7','version':4,
  'outline':[[-122.8073962,44.9411932],[-122.807543,44.9411899],[-122.8075359,44.941033],[-122.8071941,44.9410407],[-122.8071975,44.9411153],[-122.8071209,44.9411171],[-122.8071234,44.9411738],[-122.8072137,44.9411718],[-122.8072123,44.9411399],[-122.8073936,44.9411358],[-122.8073962,44.9411932]]},
]
b=B(REF,NAME,FOOTPRINTS,wall=(0.86,0.82,0.74),roof=(0.38,0.35,0.32),trim=(0.94,0.92,0.86))
# farmhouse lobe: western/central portion of farmstead polygon
b.lobe(xmin=-20,xmax=2); volume(b,5.8,'gable',9.2); band(b,0,0.55,'stone',0.09)
# JUDGE r1: porch was on south long edge; west front edge (normal ~180) instead
fe=max(range(len(b.edges())),key=lambda i:(b.outward(*b.edges()[i])[0][0]<-0.8)*b.outward(*b.edges()[i])[1])
panels(b,fe,4,0.9,2.8,w=0.95,doors={1}); panels(b,fe,4,3.9,5.5,w=0.9)
porch_cols(b,fe,width_frac=0.9,h=3.0,depth=2.4,ncols=5)
se=b.longest_edge(); panels(b,se,5,0.9,2.8,w=0.95)
b.chimney(-8,0,h=9.8); b.chimney(0,0,h=9.8)
finish(b,'marion')
