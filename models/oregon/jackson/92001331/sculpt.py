# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 92001331 Wagner Creek School, Talent -- MANUAL bespoke re-sculpt, Oregon Jackson/Marion held rematch 2026-12-28.
# Evidence read/viewed 2026-12-28: nomination Text PDF (Section 7) + Photos PDF
# pages viewed (cache conflation/oregon-jackson-marion/cache/92001331-*.pdf).
# 90x26ft hipped stucco-concrete, dark shingles, gable porches E/W, arched portal keystone, paired pilasters, 5-window classroom bands E, six-sided louvered belfry steep lead roof ball/spire; photos portal/front
# Match: LOBE/merged: old d7349ea0 contains exact 8448 Wagner Creek, 367m2 articulated porches+NE addition vs 217m2 main; 6ace8f20 same-address fragment and 0998349e 8394 rejected
# Latest Overture 2026-12-16.0 via STAC, per-target +1km envelope (phase1.json).
from _oregon_rematch_builder import *
REF='92001331'; EAVE=4.8; TOTAL=11.5
NAME='Wagner Creek School'
# Overture footprints the model is built on; county index.yaml lists the same versions.
FOOTPRINTS=[
 {'gersId':'d7349ea0-f2f3-4e85-a6b7-2b26119210fb','version':3,
  'outline':[[-122.7918044,42.2122933],[-122.7917677,42.2124002],[-122.7919025,42.2124283],[-122.7919155,42.2123801],[-122.7918829,42.2123718],[-122.7918989,42.2123316],[-122.7919729,42.212344],[-122.7919932,42.2122847],[-122.7919167,42.2122718],[-122.7919396,42.2122049],[-122.7919711,42.2122109],[-122.7919767,42.2121945],[-122.792006,42.2121992],[-122.7920265,42.2121432],[-122.791896,42.2121194],[-122.7918814,42.2121585],[-122.7918578,42.212154],[-122.7918225,42.2122571],[-122.7917975,42.2122524],[-122.7917847,42.2122896],[-122.7918044,42.2122933]]},
]
b=B(REF,NAME,FOOTPRINTS,wall=(0.80,0.74,0.64),roof=(0.28,0.27,0.26),trim=(0.90,0.86,0.78))
volume(b,4.8,'hip',8.0); band(b,0,0.7,'stone',0.1); band(b,4.4,4.85,'trim',0.16)
panels(b,1,5,1.4,3.9,w=1.25); panels(b,16,3,1.4,3.9,w=1.1,doors={1})
arch_front(b,16,t=0.5,w=3.4,h0=0.2,h1=4.6)
# JUDGE r1: belfry enlarged
spire(b,b.cx,b.cy,6.8,9.8,r=1.7)
finish(b,'jackson')
