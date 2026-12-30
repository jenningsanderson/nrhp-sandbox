# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
import sys
from pathlib import Path
sys.path.insert(0,str((_REPO / 'pipeline/manual')))
from footprint_builder import B
import footprints
FOOTPRINTS=[
 {'gersId':'0fe7bc89-da93-4eeb-8c00-8fd7390a74cf','version':3,
  'outline':[[-122.8766094,42.3288754],[-122.8767148,42.3289868],[-122.8772292,42.3287188],[-122.8770675,42.3285494],[-122.8770266,42.3285709],[-122.8769446,42.3284849],[-122.8767907,42.3285658],[-122.8767121,42.3284834],[-122.8763964,42.3286493],[-122.8763992,42.3286522],[-122.8763683,42.3286685],[-122.8765669,42.3288766],[-122.8766094,42.3288754]]},
]
footprints.use(FOOTPRINTS, name='Cooley--Neff Warehouse')
from _oregon_helpers import T
from _oregon_finish import finish
REF="07000923";AZ=235
# Text+photos: 1924 Cooley-Neff Warehouse 75x170ft, stucco concrete Spanish
# Colonial Revival, daylight basement+main floor 4ft above grade, cornice,
# arched industrial windows/loading. Footprint 2189m2/extents 71x56 vs text
# 1185m2/52x23, merges adjacent structures -> HELD, model text-size block.
b=B(REF,wall=(0.86,0.79,0.66),roof=(0.42,0.38,0.33),trim=(0.94,0.89,0.78),accent=(0.55,0.42,0.30))
b.colors.update({"glass":(0.34,0.43,0.45),"conc":(0.70,0.66,0.58)})
t=T(b,-6,5,0)
t.walls(0,0,52,23,1.25,mat="conc");t.walls(0,0,52,23,7.4,1.25,mat="wall")
t.slab(0,0,51,22,7.65,mat="roof",thick=0.25)
for h0,h1 in [(4.15,4.5),(6.9,7.45)]:
 t.box(0,11.65,h0,h1,52.6,0.4,"trim");t.box(-26.15,0,h0,h1,0.4,23.6,"trim")
for x in range(-22,23,6):
 t.panel(x,11.5,0,1,4.85,6.75,w=2.6,arch=True)
 t.panel(x,11.5,0,1,0.35,2.1,w=2.2,arch=True)
for y in (-7.5,-2.5,2.5,7.5):
 t.panel(-26,y,-1,0,4.85,6.75,w=2.5,arch=True)
for x in (-16,0,16):t.panel(x,11.5,0,1,0.05,3.9,w=4.2,mat="door")
t.box(-26.3,0,7.4,9.0,0.55,8.5,"wall");t.panel(-26.62,0,-1,0,7.65,8.75,w=2.2,arch=True)
for x in range(-22,23,6):t.panel(x,-11.5,0,-1,4.85,6.75,w=2.4,arch=True)
finish(b,7.4,9.0,["Text Sec.7 + photos: Spanish Colonial Revival stucco warehouse 75x170ft, daylight basement, cornice, arched windows/loading"],["HELD: footprint 2189m2 vs text 1185m2 merges adjacent structures; modelled at text dimensions","Render1->2 iteration in README.md"],held=True,held_reason="Footprint 2189 m2 vs nomination 75x170 ft (~1185 m2); merged/oversize, needs rematch",mismatch="2189 vs ~1185 m2",az=AZ,height_note="Main+daylight basement 7.4m; Overture 6.1m")
