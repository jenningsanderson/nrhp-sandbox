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

REF="100004161"; AZ=120
# Text read; Photos .bad/not digitized -> substitute web labelled.
# 1961 Wrightian/Usonian 1-story, intersecting flat roofs wide overhangs,
# horizontal cedar board-and-batten, floor-ceiling + clerestory glass,
# raised clerestory over living room, rough sandstone chimney N of recessed
# E entry, 3 volumes (N bedrooms, central living, S kitchen/bedroom),
# 2-car carport S under roof extension w/ stone S wall, W patio recess
# entirely floor-ceiling glass. Facing east. Overture h 3.4.
b=B(REF, wall=(0.56,0.40,0.28), roof=(0.28,0.26,0.24), trim=(0.42,0.30,0.20), accent=(0.72,0.62,0.48))
b.colors["stone"]=(0.70,0.60,0.46); b.colors["door"]=(0.40,0.28,0.18)
b.walls(2.75,mat="wall")                     # footprint-rooted incl. carport block
b.flat_roof(2.75,overhang=0.85)              # wide-overhang flat roof
# raised clerestory volume over central living room
# independent review: text p.6 clerestory windows on ALL facades between rooflines;
# render2 solid cedar clerestory box contradicted that. Glass band + cedar piers.
b.walls(3.5,2.85,mat="glass",pts=rect(1.6,1.6,7.6,5.6))  # walls only: box cap painted over roof
for _x in (-2.0,0.2,2.4,4.6,5.35):
    b.box("trim",_x,4.42,2.85,3.5,0.16,0.16); b.box("trim",_x,-1.22,2.85,3.5,0.16,0.16)
b.box("roof",1.6,1.6,3.5,3.74,9.2,7.0)  # wider clerestory cap     # slight-pitch clerestory cap (slab approx)
for x in (-1.6,0.4,2.4,4.4):                # clerestory mullions E face
    b.box("trim",5.45,x,2.85,3.55,0.14,0.14)
# sandstone chimney N of recessed east entry, intersecting both roofs
b.box("stone",6.6,3.4,0,4.15,1.5,2.6)
# carport S: stone south wall + dark open recess E/S + posts
b.box("stone",0.6,-15.15,0,2.55,8.2,0.45)
panels(b,22,2,0.15,2.45,w=2.6,mat="accent")  # carport opening read (dark)
b.colors["accent"]=(0.20,0.18,0.16)
for y in (-13.5,-9.5): b.box("trim",4.7,y,0,2.6,0.22,0.22)
# floor-to-ceiling glass: east kitchen/living banks, west patio wall
panels(b,24,5,0.2,2.55,w=1.05)
panels(b,0,2,0.2,2.55,w=1.0)
panels(b,26,2,0.2,2.55,w=1.0,doors=(0,))     # recessed entry area
panels(b,10,4,0.2,2.55,w=1.05)               # west patio glass
panels(b,14,3,0.7,2.4,w=0.95)
panels(b,1,3,1.5,2.45,w=1.0)                 # north high windows
panels(b,4,2,1.2,2.45,w=0.9)
finish(b,2.75,4.15,
 ["Text: 1-story Wrightian, intersecting flat roofs/wide eaves, horizontal cedar board-batten, floor-ceiling+clerestory glass, raised clerestory, sandstone chimney N of E entry, S carport w/ stone wall, W patio glass wall",
  "SUBSTITUTE (Photos .bad/not digitized): Oregon Heritage/Wikipedia summaries confirm 1961 Usonian, flat roof, cedar+stone; no photo palette verified"],
 ["Carport enclosed within Overture footprint: shown as dark recess+stone wall, not truly open; clerestory slight pitch as slab; total height est. above Overture 3.4 (chimney)",
  "Render1->2 + independent-review render3 recorded in REVIEW.md"],
 materials=[{"kind":"nominationText","url":record(REF)["nominationTextUrl"],"cache":f"conflation/oregon/cache/{REF}-Text.pdf"},
  {"kind":"nominationPhotos","url":record(REF)["nominationPhotosUrl"],"cache":f"conflation/oregon/cache/{REF}-Photos.pdf.bad","note":"not digitized (.bad)"},
  {"kind":"substituteWeb","url":"https://en.wikipedia.org/wiki/Roy_E._and_Hildur_L._Amundsen_House","note":"SUBSTITUTE for non-digitized photos"}],
 az=AZ,height_note="Overture heightM 3.4 ~ clerestory; eave 2.75 one story, chimney 4.15 estimated")
