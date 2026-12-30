# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 91000168 Old Star Ranger Station Building -- MANUAL bespoke re-sculpt, Oregon Jackson/Marion held rematch 2026-12-28.
# Evidence read/viewed 2026-12-28: nomination Text PDF (Section 7) + Photos PDF
# pages viewed (cache conflation/oregon-jackson-marion/cache/91000168-*.pdf).
# 1st wood-frame ranger office shiplap medium wood-shingle gable, projecting centre gable porch timber posts, 6/1 sash; residence/garage in complex; photos office main/left/right
# Match: LOBE/complex: old 0cec70ea named Star Ranger Station contains exact 6941 Upper Applegate, 522m2 cross merges office+residence/other; a4ad1f95 long polygon rejected. Office lobe delineation uncertain - judge fit
# Latest Overture 2026-12-16.0 via STAC, per-target +1km envelope (phase1.json).
from _oregon_rematch_builder import *
REF='91000168'; EAVE=3.6; TOTAL=6.8
NAME='Star Ranger Station Building, Old'
# Overture footprints the model is built on; county index.yaml lists the same versions.
FOOTPRINTS=[
 {'gersId':'0cec70ea-cc1f-45b0-8b50-4fc5c8407fe5','version':2,
  'outline':[[-123.0589819,42.1500879],[-123.0590984,42.1501375],[-123.059168,42.1500478],[-123.0592004,42.1500618],[-123.059264,42.1499798],[-123.0591936,42.1499496],[-123.0592664,42.1498557],[-123.0591527,42.1498073],[-123.0590802,42.1499008],[-123.0590009,42.1498667],[-123.0589373,42.1499487],[-123.0590517,42.1499978],[-123.0589819,42.1500879]]},
]
b=B(REF,NAME,FOOTPRINTS,wall=(0.42,0.34,0.26),roof=(0.30,0.26,0.22),trim=(0.78,0.72,0.62))
# full complex footprint at low volume, office lobe raised NE
volume(b,3.4,'gable',6.2)
b.lobe(xmin=-2,ymin=2); volume(b,3.6,'gable',6.8); panels(b,0,3,0.9,2.6,w=0.95,doors={1})
porch_cols(b,0,width_frac=0.6,h=2.8,depth=1.7,ncols=3); gablet(b,0,t=0.5,w=3.2,h0=3.2,h=6.6)
finish(b,'jackson')
