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
 {'gersId':'fde913b9-ad2d-4add-9f73-509bb456a5f5','version':1,
  'outline':[[-122.5969476,45.4903972],[-122.5969471,45.4904634],[-122.5969777,45.4904635],[-122.5969771,45.490552],[-122.5970946,45.4905524],[-122.5970944,45.4905828],[-122.597235,45.4905833],[-122.5972356,45.4904979],[-122.5972287,45.4904978],[-122.5972294,45.4903982],[-122.5969476,45.4903972]]},
]
footprints.use(FOOTPRINTS, name='Arleta Branch Library')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF = "16000088"; AZ = 262  # indep: west portico front-oblique (was 235, portico flattened)
# Evidence (nomination text incl. photos read/viewed; separate Photos PDF not
# digitized): Arleta Branch Library 1918, Folger Johnson, Colonial Revival
# Carnegie library, one-story irregular, red-brick-faced wood frame, shallow/
# moderately pitched intersecting hip roof, octagonal glazed cupola w/ finial
# at main ridge centre, bilaterally symmetrical west facade, brick quoins,
# moulded cornice, multi-paned wood windows, arched windows. Photos: white
# columned pedimented portico west, white cornice, tall arched/sash windows.
b = B(REF, wall=(0.60,0.29,0.23), roof=(0.50,0.44,0.39), trim=(0.94,0.92,0.87), accent=(0.52,0.26,0.21))  # indep: roof lightened to photo asphalt
b.colors["brick"] = (0.62,0.30,0.24)
fp = list(b.pts); cx, cy = b.cx, b.cy
b.walls(4.55, mat="brick")                      # red brick, footprint-rooted
band(b, 0, 0.55, "accent", 0.09)                # water table
band(b, 4.15, 4.65, "trim", 0.16)               # moulded white cornice
# intersecting hip roof over footprint + octagonal cupola (text/photo)
b.gable_roof(4.6, 6.45, hip=True)
# INDEP REVIEW: cupola oversized/squat vs delicate glazed photo cupola
prism(b, -5.5, 0.2, 0.95, 6.3, 6.75, mat="trim", n=8)
prism(b, -5.5, 0.2, 0.78, 6.75, 8.6, mat="glass", n=8)
prism(b, -5.5, 0.2, 0.92, 8.6, 8.85, mat="trim", n=8)
cone(b, -5.5, 0.2, 1.02, 8.85, 9.75, mat="trim", n=8)
b.box("trim", -5.5, 0.2, 9.75, 10.15, 0.12, 0.12)  # finial
# west portico: pediment, four columns, steps (photo) at west edge x~-11.5
# INDEP REVIEW: portico (most prominent element, text+photo) flattened/
# invisible; deeper projection, thicker columns, taller pediment, rails
for dy in (-2.7,-0.95,0.95,2.7):
    prism(b, -13.85, dy, 0.34, 0.45, 4.05, mat="trim", n=10)
b.box("trim", -12.9, 0, 3.95, 4.35, 2.9, 7.4)    # entablature
b.tri("trim", [-14.45,4.35,-3.9], [-14.45,4.35,3.9], [-14.45,6.15,0])
b.quad("roof", [-14.3,4.35,-3.7], [-11.4,4.35,-3.7], [-11.4,5.8,0], [-14.3,5.8,0])
b.quad("roof", [-14.3,4.35,3.7], [-14.3,5.8,0], [-11.4,5.8,0], [-11.4,4.35,3.7])
b.box("brick", -13.1, 0, 0, 0.45, 3.6, 7.0)      # portico platform/steps
b.box("trim", -13.85, -2.7, 0.5, 1.25, 0.12, 1.7)  # balustrade rails
b.box("trim", -13.85, 2.7, 0.5, 1.25, 0.12, 1.7)
# south side entrance (text: Tuscan columns, broken segmental pediment)
for dx in (-0.85,0.85):
    prism(b, 4.6+dx, -10.85, 0.24, 0.3, 3.3, mat="trim", n=10)
b.box("trim", 4.6, -10.55, 3.3, 3.62, 2.6, 1.15)
b.box("door", 4.6, -10.28, 0.15, 2.75, 1.25, 0.16)
b.box("door", -11.62, 0, 0.45, 3.3, 0.18, 1.7)
# arched multi-pane windows west/south, sash elsewhere, quoins at corners
setpts(b, fp)
for idx,(a,c) in enumerate(b.edges()):
    L = math.hypot(c[0]-a[0], c[1]-a[1])
    if L < 6: continue
    n = max(2, int(L//3.8))
    panels(b, idx, n, 1.0, 3.35, w=1.05, arch=(idx in (9, 0, 6)))
for x,y in [(-11.4,-10.1),(-11.4,0.9),(10.6,-10.2),(-11.8,10.4),(8.3,6.9)]:
    b.box("accent", x, y, 0.55, 4.15, 0.55, 0.55)  # brick quoins
b.box("brick", 6.5, -6, 5.2, 7.4, 0.8, 0.8)      # chimney
finish(b, 4.6, 10.15,
 ["Text: 1918 Colonial Revival Carnegie library, one-story irregular, red-brick-faced wood frame, intersecting hip roof, octagonal glazed cupola + finial at main ridge, symmetrical west facade, brick quoins, moulded cornice, multi-paned windows",
  "Photos in nomination Text PDF viewed: white columned pedimented west portico, white cornice, arched/sash windows, cupola (separate Photos PDF not digitized)"],
 ["Cupola position approximated at main-ridge centre-west; portico balustrade simplified",
  "Render1: cupola squat/dark, portico lost under hip roof - cupola raised/whitened, ridge lowered, portico enlarged"], az=AZ,
 height_note="Overture heightM 20.2 clearly wrong for one-story library - rejected; eave 4.6, cupola finial 9.65 from text/photos")
