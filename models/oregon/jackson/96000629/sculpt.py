# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 96000629 Medford Southern Pacific Depot -- MANUAL bespoke re-sculpt, Oregon Jackson/Marion held rematch 2026-12-28.
# Evidence read/viewed 2026-12-28: nomination Text PDF (Section 7) + Photos PDF
# pages viewed (cache conflation/oregon-jackson-marion/cache/96000629-*.pdf).
# 1910 1st depot central 48x64ft8 + N baggage/S boiler wings 34ft4 wide, 48x126ft, 6/12 red terra-cotta S-tile hip, 7ft eaves outriggers, buff pebble-dash stucco rusticated red brick; photos trackside
# Match: LOBE/merged: old 3c575643 contains exact 147 N Front, named Old Spaghetti Factory, 903m2 17.5x54.5m vs 14.6x38.4m walls/42.7 eaves, central length oversize; c1c10941 142 rejected
# Latest Overture 2026-12-16.0 via STAC, per-target +1km envelope (phase1.json).
from _oregon_rematch_builder import *
REF='96000629'; EAVE=4.6; TOTAL=8.2
NAME='Medford Southern Pacific Railroad Passenger Depot'
# Overture footprints the model is built on; county index.yaml lists the same versions.
FOOTPRINTS=[
 {'gersId':'3c575643-edaf-475c-8df7-f76bf7196733','version':3,
  'outline':[[-122.8747752,42.3276991],[-122.8748407,42.3277681],[-122.8749873,42.327692],[-122.8749206,42.3276218],[-122.8749343,42.3276147],[-122.8746824,42.3273497],[-122.8746709,42.3273557],[-122.8746088,42.3272903],[-122.8744614,42.3273669],[-122.8745233,42.327432],[-122.8745082,42.3274399],[-122.8747614,42.3277063],[-122.8747752,42.3276991]]},
]
b=B(REF,NAME,FOOTPRINTS,wall=(0.78,0.68,0.54),roof=(0.55,0.30,0.22),trim=(0.52,0.28,0.22))
volume(b,4.6,'hip',8.2); band(b,0,1.0,'brick',0.12); band(b,4.3,4.75,'trim',0.3)
panels(b,10,9,1.3,3.6,w=1.15,doors={4}); panels(b,4,9,1.3,3.6,w=1.15)
porch_cols(b,10,width_frac=0.94,h=4.3,depth=2.2,ncols=9)  # platform eave
b.chimney(8,-8,h=9.0)
finish(b,'jackson')
