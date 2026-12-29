# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
import sys, math
from pathlib import Path
sys.path.insert(0, str((_REPO / 'pipeline/manual')))
from _oregon_builder import B, record, render, ROOT
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF = "79002087"; AZ = 325  # south principal facade (indep review: 145 showed rear)
# Evidence: Oregon Electric Station Eugene 1914, 1-story red brick Georgian
# Revival, central block 58x36ft, 25ft high, 3 arched lights N+S facades,
# symmetrical wings 41x30ft E+W, copper-clad iron marquee over 3 S/street
# entries, stone lintels wing windows, stone voussoirs arched openings,
# stone bas-relief panels N+S, decorative concrete belt course, wood
# balustrade above wooden cornice all 3 portions, hipped roofs w/ surrounding
# balustrades, Palladian entrance treatment. Photos viewed: tall central
# block 3 arches+marquee, lower wings 4 windows, white balustrade/cornice,
# patterned red brick, stone base.
# FOOTPRINT MERGED: 56.4x32.9m complex incl. adjacent building N (canopy
# connection in text). Station = S strip x -27.9..15.4 (43.3m vs text
# 140ft=42.7m; central notch x -15.6..3.1 in footprint matches 58ft);
# only station modelled, HELD until footprint split.
b = B(REF, wall=(0.52,0.28,0.22), roof=(0.38,0.34,0.32), trim=(0.86,0.83,0.76), accent=(0.30,0.36,0.34))
# central x -15.6..3.1 (18.7), y -16.6..-5.6; wings y -15.6..-6.5
setpts(b, rect(-6.25, -11.1, 18.7, 11.0)); b.walls(7.6, mat="wall")
setpts(b, rect(-21.75, -11.05, 12.3, 9.1)); b.walls(5.1, mat="wall")   # west wing
setpts(b, rect(9.25, -11.05, 12.3, 9.1)); b.walls(5.1, mat="wall")     # east wing
for (cx_, cy_, sx, sy, h) in [(-6.25,-11.1,18.7,11.0,7.6),(-21.75,-11.05,12.3,9.1,5.1),(9.25,-11.05,12.3,9.1,5.1)]:
    setpts(b, rect(cx_, cy_, sx, sy))
    b.walls(0.75, mat="stone")                       # stone base (photo)
    band(b, h-0.85, h-0.45, "trim", 0.13)            # belt course/cornice
    band(b, h-0.45, h+0.28, "trim", 0.05)            # balustrade parapet band
    hip_prism(b, cx_, cy_, sx-0.7, sy-0.7, h-0.15, h+0.95, over=0.1, ridge_frac=0.45)
    # balusters: small trim posts along south parapet
    for k in range(int(sx//1.1)):
        b.box("trim", cx_-sx/2+0.7+k*1.1, cy_-sy/2+0.12, h-0.4, h+0.55, 0.22, 0.22)  # taller balusters (indep review)
# central 3 arched Palladian entries S + N, marquee S
for gx in (-12.2,-6.25,-0.3):
    b.box("trim", gx, -16.7, 0.0, 5.9, 3.1, 0.26)
    b.box("glass", gx, -16.8, 2.9, 5.5, 2.5, 0.22)
    b.box("door", gx, -16.8, 0.05, 2.9, 2.1, 0.22)
    # stepped semicircular arch head w/ voussoirs (indep review: was rectangle)
    for aw, ah0, ah1 in [(3.1,5.35,5.85),(2.5,5.85,6.25),(1.6,6.25,6.55)]:
        b.box("trim", gx, -16.72, ah0, ah1, aw, 0.24)
        b.box("glass", gx, -16.78, ah0, ah1-0.12, aw-0.55, 0.24)
    b.box("glass", gx, -5.52, 1.2, 5.35, 2.0, 0.2)     # north arched lights
    b.box("trim", gx, -5.48, 5.35, 5.95, 1.5, 0.22)
b.box("accent", -6.25, -18.1, 3.05, 3.5, 15.5, 3.0)   # copper marquee (deepened, indep review)
for cx_, sx_, h_ in [(-6.25,18.7,7.6),(-21.75,12.3,5.1),(9.25,12.3,5.1)]:
    b.box("trim", cx_, -16.48 if cx_==-6.25 else -15.48, h_+0.45, h_+0.62, sx_-0.4, 0.24)  # balustrade top rail S
for gx in (-13.2,-6.25,0.7):
    b.box("trim", gx, -16.72, 6.15, 6.95, 2.6, 0.18)   # bas-relief panels
# wing windows S (4 each, stone lintels) + N, end doors/windows
for cx_ in (-21.75, 9.25):
    for k in range(4):
        gx = cx_-4.5+k*3.0
        b.box("glass", gx, -15.68, 1.35, 3.55, 1.25, 0.18)
        b.box("trim", gx, -15.72, 3.55, 3.9, 1.65, 0.2)  # stone lintel
        b.box("glass", gx, -6.42, 1.35, 3.55, 1.25, 0.18)
b.box("door", -27.98, -11.05, 0.05, 3.1, 0.2, 1.7)      # west end door (photo)
b.box("glass", 15.48, -11.05, 1.35, 3.55, 0.2, 1.4)     # east end window
finish(b, 7.6, 8.55,
 ["Text: 1914 Georgian Revival red brick, central 58x36ft 25ft high 3 arched lights N+S, wings 41x30ft, copper marquee S entries, stone lintels/voussoirs/bas-reliefs, belt course, balustrade over cornice, hipped roofs",
  "Photos viewed: tall central block, 3 Palladian arches+marquee, lower wings, white balustrade, patterned brick, stone base"],
 ["HELD: footprint 56.4x32.9m merged with adjacent building north of station (text canopy connection); only station S strip (43.3m, matches 140ft text) modelled, northern complex omitted",
  "Balustrade rendered as parapet band+posts; brick pattern not modelled"],
 held=True,
 held_reason="Merged footprint: station south strip plus adjacent northern building/complex in one polygon; needs split before publishing",
 mismatch="footprint 56.4x32.9m vs station 140x36ft (42.7x11.0m)",
 az=AZ, height_note="Central 25ft (7.6m) from text; Overture 6.44m is merged-complex average")
