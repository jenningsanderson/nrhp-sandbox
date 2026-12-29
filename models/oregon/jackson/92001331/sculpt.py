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
REF="92001331"; AZ=55
# INDEPENDENT REVIEW: nomination Text read (Sec.7) + Photos pp.1-20
# viewed. 90x26ft rectangular hipped volume, rough stucco, dark concrete
# shingle roof (not tile), E front temple portico w/ arched portal +
# paired pilasters, window BANDS of 5 sash+transom each classroom (E),
# no main windows S, six-sided louvered belfry + steep lead roof +
# 5ft ball/spire. Footprint irregular/oversize w/ NE addition -> HELD.
b=B(REF, wall=(0.86,0.80,0.68), roof=(0.34,0.30,0.27), trim=(0.92,0.88,0.78), accent=(0.70,0.63,0.52))
b.walls(1.7,0,"accent")            # daylight basement
b.walls(5.3,1.7,"wall")            # main story, footprint-rooted
band(b,5.05,5.45,"trim",0.14)      # cornice/frieze
b.gable_roof(5.45,8.9,hip=True)    # hipped tile roof
# window bands on long east/west edges + basement windows
for idx in (0,16):  # E front classroom window bands (5 sash + transom)
    panels(b,idx,5,2.6,4.55,w=0.82)
    panels(b,idx,5,4.62,5.02,w=0.82)   # transom row
    panels(b,idx,4,0.45,1.3,w=0.85)    # daylight basement
for idx in (6,13):  # W rear / S end: sparse (S main floor has no windows)
    panels(b,idx,2,0.45,1.3,w=0.85)
panels(b,1,2,2.8,4.6,w=0.9)            # N casements
# front (east) temple portico: tall gable, recessed arch, paired pilasters
b.box("wall",8.7,0.6,0,5.9,2.8,5.4)
gable_prism(b,8.7,0.6,3.2,5.8,5.9,7.9,axis="x",gable_mat="wall")
b.box("door",10.18,0.6,1.1,4.2,0.2,2.0)   # arched portal recess
b.box("trim",10.2,0.6,4.2,4.85,0.18,1.35) # arch + keystone
b.box("trim",10.22,0.6,4.85,5.25,0.18,0.4)
for dy in (-2.35,-1.85,1.85,2.35): b.box("trim",10.0,0.6+dy,0,5.9,0.42,0.42)
for i in range(4): b.box("accent",10.45+i*0.5,0.6,0,1.1-i*0.28,0.55,4.6)  # wide steps
# six-sided belfry: louvered arches, steep lead roof, ball + long spire
b.colors["louver"]=(0.55,0.52,0.46)
prism(b,0.2,0.8,1.15,7.9,8.5,mat="accent",n=6)
prism(b,0.2,0.8,0.98,8.5,10.5,mat="louver",n=6)
prism(b,0.2,0.8,1.22,10.5,10.8,mat="trim",n=6)
cone(b,0.2,0.8,1.28,10.8,13.1,mat="roof",n=6)
prism(b,0.2,0.8,0.20,13.1,13.45,mat="accent",n=8)  # ball
prism(b,0.2,0.8,0.05,13.45,14.3,mat="accent",n=6)  # spire finial
MATS=[{"kind":"nominationText","cache":f"conflation/oregon/cache/{REF}-Text.pdf","note":"independent review: read Sec.7"},
 {"kind":"nominationPhotos","cache":f"conflation/oregon/cache/{REF}-Photos.pdf","note":"independent review: viewed pp.1-20 (photos 1-10 + captions)"}]
finish(b,5.45,14.3,
 ["Nomination Sec.7: 90x26ft hipped stucco-concrete volume, dark concrete shingles, gable porches E/W, arched portal+keystone, paired pilasters, 5-window classroom bands+transoms E, no S main windows, six-sided louvered belfry+steep lead roof+5ft ball/spire",
  "Nomination photos 1/2/6/7 viewed: temple-front portico, grouped window bands, daylight basement, tall narrow belfry with long finial"],
 ["HELD: footprint 367m2 irregular/bbox 21x34m vs documented main 27.4x7.9m (217m2) + porches + NE non-historic addition; oversize/merged additions",
  "Rear (W) porch enclosure and NE addition massing simplified within footprint roof"],
 materials=MATS,held=True,held_reason="oversize/merged footprint vs documented 90x26ft main volume (porches+NE addition included)",
 mismatch="area 367m2 vs documented main 217m2; bbox 21x34m",az=AZ,
 height_note="Overture heightM 4.64 ~eave; belfry rises 10ft from roof centre + 5ft ball/spire (Sec.7), modelled to 14.3")
