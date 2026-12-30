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
from footprint_builder import B, record, ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'2beaf817-c2f2-45ef-88dd-ec46d0725ea0','version':2,
  'outline':[[-120.3560002,42.189516],[-120.3560009,42.1893464],[-120.355862,42.1893461],[-120.3558613,42.1895156],[-120.3560002,42.189516]]},
]
footprints.use(FOOTPRINTS, name='Nevada-California-Oregon Railway Passenger Station')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF = "83002157"; AZ = 35
# Evidence: 1912 NCO station Lakeview, ~30x60ft, 2-story red brick on concrete,
# rock-faced ashlar belt course/keystones/trim, hip roof sheet tin imitating
# mission tile, broadly overhanging eaves on paired outsized triangular
# brackets, polygonal telegrapher's bay west (track) side, south arcaded
# entrance pavilion w/ curvilinear Mission gable, segmental-arch ground
# openings, banks of windows under eaves, wide segmental-arch main portals
# near south end of E+W elevations w/ marquees + LAKEVIEW tile sign, baggage
# double doors north end. Photos viewed: dark brick, huge bracketed hip roof,
# 2 chimneys, light stone belt course, arched portal+marquee, south arcade.
# Footprint 11.5x18.8m (wider/longer than 30x60ft: pavilion+bay absorbed);
# main block modelled north 15m, pavilion south strip, all footprint-rooted.
b = B(REF, wall=(0.46,0.25,0.19), roof=(0.52,0.33,0.24), trim=(0.78,0.72,0.62), accent=(0.35,0.20,0.16))
cx = 1.15  # footprint x -4.6..6.9, y -11.25..7.5
# main block (y -7.5..7.5) + south pavilion strip (y -11.25..-7.5)
setpts(b, rect(cx, 0.0, 11.5, 15.0)); b.walls(6.4, mat="wall")
b.walls(0.7, mat="stone")                       # concrete foundation
band(b, 4.55, 4.95, "trim", 0.10)               # prominent ashlar belt course
band(b, 6.05, 6.4, "trim", 0.12)                # eave frieze
hip_prism(b, cx, 0.0, 12.1, 15.6, 6.4, 9.0, over=0.45, ridge_frac=0.42)  # broad mission-tile hip
# paired eave brackets under long eaves (photo signature)
for sx in (-4.95, 7.25):
    for k in range(7):
        b.box("trim", sx, -6.3+k*2.1, 5.65, 6.4, 0.38, 0.55)  # pale brackets between upper windows (indep review)
# openings: banks of upper windows; segmental-arch ground; portal door S end
# restore full footprint pts for edge indexing (edge0 west, edge2 east)
setpts(b, [[-4.6,7.5],[-4.6,-11.2],[6.8,-11.3],[6.9,7.5]])
panels(b, 0, 6, 5.05, 6.0, w=1.15)
panels(b, 2, 6, 5.05, 6.0, w=1.15)
panels(b, 0, 4, 1.35, 3.0, w=1.0, arch=True, doors={3})   # west portal near south
panels(b, 2, 4, 1.35, 3.0, w=1.0, arch=True, doors={0})   # east portal near south (edge2 runs S->N)
panels(b, 3, 3, 1.0, 3.0, w=1.3, arch=True, doors={1})   # north baggage doors
panels(b, 3, 3, 5.05, 6.0, w=1.1)
# marquees over the two main portals (photo)
b.box("accent", -5.35, -6.6, 3.55, 3.75, 1.5, 3.4)
b.box("accent", 7.65, -6.6, 3.55, 3.75, 1.5, 3.4)
b.box("trim", -4.68, -6.6, 4.3, 4.95, 0.16, 3.6)   # LAKEVIEW sign field W (enlarged, indep review)
b.box("trim", 6.98, -6.6, 4.3, 4.95, 0.16, 3.6)    # sign field E
# wide segmental-arch portal overlay E+W (photo signature, indep review)
for px_ in (-4.72, 7.02):
    b.box("trim", px_, -6.6, 0.0, 4.15, 0.18, 3.0)
    b.box("glass", px_, -6.6, 0.1, 3.55, 0.22, 2.55)
    b.box("door", px_, -6.6, 0.05, 2.9, 0.26, 1.5)
    b.box("trim", px_, -6.6, 3.55, 4.15, 0.24, 2.0)
# polygonal telegrapher's bay, west/track side, mid-length
prism(b, -4.75, 0.6, 1.35, 0.0, 4.55, mat="wall", n=6, phase=math.pi/6)
cone(b, -4.75, 0.6, 1.55, 4.55, 5.35, mat="roof", n=6, phase=math.pi/6)
b.box("glass", -5.95, 0.6, 1.2, 3.6, 0.16, 1.5)
# south arcaded entrance pavilion with curvilinear Mission gable
setpts(b, rect(cx, -9.35, 11.5, 3.8)); b.walls(3.35, mat="wall")
hip_prism(b, cx, -9.35, 12.2, 4.5, 3.35, 4.55, over=0.4, ridge_frac=0.4)
setpts(b, [[-4.6,7.5],[-4.6,-11.2],[6.8,-11.3],[6.9,7.5]])
panels(b, 1, 3, 0.05, 2.35, w=1.9, arch=True, doors={0,1,2})  # south arcade
# curvilinear gable: stepped mission profile on south face
for w,h in [(5.6,4.15),(4.2,4.75),(2.4,5.3),(1.0,5.75)]:
    b.box("wall", cx, -11.15, 3.3, h, w, 0.55)
b.box("accent", cx, -11.58, 4.35, 4.95, 0.55, 0.12)  # ceramic lozenge accent
for dx,dy in [(0,-4.6),(0,4.6)]:
    b.box("brick", cx+dx, dy, 7.6, 10.15, 0.85, 0.85)  # chimneys (photo: 2)
finish(b, 6.4, 10.15,
 ["Text: 1912, ~30x60ft, 2-story red brick, ashlar belt course/trim, mission-tile hip roof, broad bracketed eaves, west polygonal telegraph bay, south arcaded Mission pavilion w/ curvilinear gable, segmental-arch ground openings, window banks, marquee portals + tile sign",
  "Photos viewed (4pp): dark brick, oversized bracketed hip roof, 2 chimneys, light belt course, arched portal/marquee/LAKEVIEW sign, south arcade"],
 ["Footprint 11.5x18.8m exceeds text 9.1x18.3m; pavilion+bay absorbed into rectangle, main/pavilion split inferred at south 3.8m",
  "Overture heightM 5.67 contradicted by 2 stories+hip in text/photos; eave 6.4/ridge 9.3/chimney 10.15 estimated from photo proportions"],
 az=AZ, height_note="Overture 5.67m rejected (2-story+hip roof); heights estimated from text stories + photo proportions")
