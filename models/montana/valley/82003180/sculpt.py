# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
import sys
from pathlib import Path
sys.path.insert(0, str((_REPO / 'pipeline/manual')))
from _batch2_builder import B
import footprints
FOOTPRINTS=[
 {'gersId':'47a586be-b34e-4f6a-ae5e-6382b05cd627','version':2,
  'outline':[[-106.3552588,48.1322189],[-106.3554461,48.1322329],[-106.3554653,48.1321187],[-106.355455,48.132118],[-106.355458,48.1321004],[-106.3554093,48.1320967],[-106.3554066,48.1321128],[-106.3553557,48.132109],[-106.3553593,48.1320873],[-106.3552925,48.1320824],[-106.3552892,48.132102],[-106.3552776,48.1321012],[-106.3552703,48.1321448],[-106.3552554,48.1321437],[-106.3552464,48.1321972],[-106.3552622,48.1321984],[-106.3552588,48.1322189]]},
]
footprints.use(FOOTPRINTS, name='Sargent, Charles C., House')
from _t4_helpers import F, finish
# Sargent House, Nashua. Text: 1.5st Arts&Crafts bungalow, frame, shingle
# siding, concrete foundation, 31x42ft excl porches, gable roof projecting
# eaves/exposed rafters, shed dormers N(4 casements)+S(3), 4/1 sash, integral
# front porch enclosed 1/1 band windows, center door flanked casements w/
# transoms, 2 small rear porches, east 1st shed bay 6 narrow sash, paired
# 4/1 at 2nd level E+W ends, 2 brick chimneys. Photos NW/S/W: light shingle
# walls, dark steep gable, full-width enclosed porch, shed dormer, east bay.
# Footprint 16.3x16.6/206m2 stepped S = house+porches, ML-inflated vs
# 9.4x12.8m main; composed inside envelope, u=-6deg (Front St grid).
b = B("82003180", wall=(0.82,0.78,0.70), roof=(0.30,0.27,0.24),
      trim=(0.92,0.90,0.84), accent=(0.45,0.32,0.24))
b.colors["brick"] = (0.50,0.34,0.28)  # indep: muted
f = F(b, -6)
f.walls(0, -0.6, 12.8, 9.4, 0.55, mat="stone")          # concrete foundation
f.walls(0, -0.6, 12.8, 9.4, 4.55, 0.5)                 # 1.5st shingle main
f.gable(0, -0.6, 12.8, 9.4, 4.55, 7.35, axis="u", over=0.65)  # projecting eaves
# integral enclosed front (north, +v) porch: band windows, center door
f.walls(0, 4.85, 12.4, 1.9, 2.95, mat="wall")
f.box("roof", 0, 4.85, 2.95, 3.18, 12.9, 2.3)
f.panels(0, 4.85, 12.4, 1.9, "+v", 7, 1.05, 2.65, w=0.98, door_at=3)  # indep: band windows separated
for du in (-6.0,-4.35,-2.7,-1.05,1.05,2.7,4.35,6.0): f.box("trim", du, 5.82, 0, 2.95, 0.20, 0.20)  # porch posts/mullions
f.panels(0, 4.85, 12.4, 1.9, "+u", 2, 1.05, 2.65, w=0.8)   # east porch sash pair
# shed dormers north (4 casements) + south (3)
f.dormer(-0.8, 2.55, "+v", 4.95, w=4.6, hgt=1.35, shed=True)
for du in (-2.45, -1.35, -0.25, 0.85):
    f.box("glass", du, 3.24, 5.25, 6.05, 0.60, 0.10)
f.dormer(0.6, -3.75, "-v", 4.95, w=3.6, hgt=1.35, shed=True)
for du in (-0.55, 0.6, 1.75):
    f.box("glass", du, -4.44, 5.25, 6.05, 0.60, 0.10)
# east 1st shed-roof bay, 6 narrow sash (3 shown east + sides)
f.walls(6.85, -0.6, 1.1, 4.6, 2.85)
f.box("roof", 6.9, -0.6, 2.85, 3.08, 1.45, 5.0)
f.panels(6.85, -0.6, 1.1, 4.6, "+u", 3, 0.95, 2.55, w=0.62)
f.panels(6.85, -0.6, 1.1, 4.6, "+v", 1, 0.95, 2.55, w=0.62)
f.panels(6.85, -0.6, 1.1, 4.6, "-v", 1, 0.95, 2.55, w=0.62)
# paired 4/1 at 2nd level E+W gable ends; west plain 2 irregular 1st
f.panels(0, -0.6, 12.8, 9.4, "+u", 2, 3.55, 4.95, w=0.78, ts=[0.42, 0.58])
f.panels(0, -0.6, 12.8, 9.4, "-u", 2, 3.55, 4.95, w=0.78, ts=[0.42, 0.58])
f.panels(0, -0.6, 12.8, 9.4, "-u", 2, 1.15, 2.75, w=0.78, ts=[0.3, 0.72])
# indep render3 iterate: bracket pegs removed (read as floating dots)
# south rear: 3 irregular sash between 2 small rear porches
f.panels(0, -0.6, 12.8, 9.4, "-v", 3, 1.25, 2.85, w=0.9, ts=[0.38, 0.52, 0.66])
for du in (-5.15, 5.15):
    f.walls(du, -5.95, 2.5, 1.7, 2.75)
    f.box("roof", du, -5.95, 2.75, 2.98, 2.85, 2.05)
    f.panels(du, -5.95, 2.5, 1.7, "-v", 2, 0.95, 2.45, w=0.8)
    f.panels(du, -5.95, 2.5, 1.7, "+u" if du > 0 else "-u", 1, 0.05, 2.3, w=0.85, door_at=0)
f.chimney(2.6, -2.4, 8.15)   # beside/east of south dormer
f.chimney(-3.4, 1.6, 8.0)    # through west eave of north dormer
finish(b, eave=4.55, total=8.15,
  height_source="1.5 stories + steep gable from text/photos; Overture height 4.34m approx eave; ridge/chimney estimated from photo proportions",
  quotes=["Text: 1.5st Arts&Crafts shingle bungalow 31x42ft excl porches, gable projecting eaves, shed dormers N4/S3 casements, integral enclosed front porch band windows center door, east shed bay 6 narrow sash, paired 4/1 gable ends, 2 rear porches, 2 brick chimneys",
          "Photos NW/S/W viewed: light shingle, dark steep gable, full-width enclosed porch, shed dormer, east bay"],
  gaps=["Exposed rafter ends / 4-over-1 lights simplified to panels",
        "Footprint ML-inflated vs documented main-block dims; composed within envelope"],
  mismatch="Footprint 206m2 stepped vs 31x42ft (121m2) excl porches; shape incl porches/bay plausible, not clearly wrong",
  iterations=3, independent_review={'date': '2026-12-27', 'reviewer': 'independent (did not sculpt)', 'verdict': 'fixed', 'footprintCheck': '206m2 vs documented 121m2 excl porches (~150 incl porches/bay): inflated but shape/address fit, not clearly wrong', 'changes': ['Porch band windows narrowed with posts/mullions (was merged dark band)', 'Dormer casements separated; west windows narrowed', 'Eave bracket/rafter ends added; chimneys slimmed/muted'], 'gaps': ['Footprint 206m2 still ML-inflated vs 31x42ft+porches; identity/address/road match defensible, not held']},
  held=False,
  photo_pages="Photos PDF pp.1,3,5 (NW, S, W elevations); caption sheets interleaved")

# 2026-12-29 county-package redo (82003180 — Sargent, Charles C., House): finish() above writes this
# building to a by-gers/models-by-gers path the legacy package lookup does
# not select (it would take the first county models-by-gers/*.gltf, i.e.
# another building, or fail). Also write this sculpt's own final geometry
# as candidate.gltf beside sculpt.py. Geometry and quality verdict are
# unchanged; legacy single-stage, no fabricated stages 1-2.
b.write(Path(__file__).parent / "candidate.gltf")
