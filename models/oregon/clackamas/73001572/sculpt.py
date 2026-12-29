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
REF = "73001572"; AZ = 8  # indep: front elevation, cone centred (was 200, cone lost)
# Evidence: Timberline Lodge 360ft long, four stories, heavy timber to eaves,
# acute-pitch shingled roof, hipped/shed dormers; central hexagonal Head House
# 60ft diameter culminating in six-sided stone chimney (92ft, 14ft base dia.)
# w/ weathervane; longer west wing + southeast wing; stone terrace across
# front. Photos: stone base, dark shingle steep roofs, conical head-house roof
# around chimney, dormer rows, massive stone chimney in wing gable.
b = B(REF, wall=(0.42,0.36,0.30), roof=(0.30,0.27,0.24), trim=(0.52,0.44,0.34), accent=(0.28,0.23,0.18))
b.colors["stone"] = (0.52,0.49,0.44); b.colors["wood"] = (0.40,0.32,0.24)
fp = list(b.pts)
b.walls(2.6, mat="stone")                       # stone base, footprint-rooted
b.walls(6.6, 2.55, mat="wood")                  # heavy-timber/shingle walls
# wing roofs as planar steep gables over the two wing envelopes
gable_prism(b, -30, 1.5, 68, 17, 6.6, 13.8, axis="x", over=0.7, gable_mat="wood", yaw=0.06)
gable_prism(b, 38, -7, 58, 16, 6.6, 13.6, axis="x", over=0.7, gable_mat="wood", yaw=-0.48)
# hexagonal Head House + conical roof + six-sided stone chimney (text/photo)
# INDEP REVIEW: Head House cone/chimney (signature, photo+92ft text)
# was lost/flattened vs wings; enlarged cone, chimney toward text height
prism(b, 6, 1, 9.6, 0, 10.6, mat="wood", n=6, phase=0.26)
prism(b, 6, 1, 9.75, 0, 2.6, mat="stone", n=6, phase=0.26)
cone(b, 6, 1, 12.6, 8.2, 23.6, mat="roof", n=6, phase=0.26)  # render3: cone still buried vs wings
prism(b, 6, 1, 2.45, 14.0, 25.6, mat="stone", n=6, phase=0.26)
b.box("accent", 6, 1, 25.6, 26.8, 0.18, 0.18)   # weathervane mast
# dormer rows on wing south slopes (hipped/shed dormers, text)
for i in range(6):
    dormer(b, -56+i*10.5, -4.8, 7.8, w=2.1, d=2.3, h=1.9, yaw=math.pi, mat="trim")
for i in range(5):
    x, y = 20+i*10.5, -13.5+i*4.6
    dormer(b, x, y, 7.6, w=1.8, d=2.0, h=1.6, yaw=math.pi-0.48)
# massive stone wing chimney (photo) + smaller stacks
b.box("stone", 30, -3.5, 6.0, 15.2, 2.6, 2.6, yaw=-0.48)
b.box("stone", -44, 3.5, 8.0, 13.6, 1.7, 1.7)
# windows on long facades + head-house glazing; stone front terrace
for idx,(a,c) in enumerate(b.edges()):
    L = math.hypot(c[0]-a[0], c[1]-a[1])
    if L < 14: continue
    n = max(4, int(L//4.2))
    panels(b, idx, n, 3.2, 5.2, w=1.25)
    panels(b, idx, n, 0.6, 2.1, w=1.0)
for ang in (2.6, 3.14, 3.7):
    b.box("glass", 6+9.3*math.cos(ang), 1+9.3*math.sin(ang), 3.4, 7.6, 2.4, 0.16, yaw=ang+math.pi/2)
b.box("stone", 6, -10.5, 0, 0.55, 17, 3.2)      # front terrace
b.box("door", 6, -8.35, 0.4, 3.6, 1.9, 0.2)
finish(b, 6.6, 26.8,
 ["Text: 360ft, four stories, heavy timber, acute shingled roof, hipped/shed dormers; hexagonal Head House 60ft dia. w/ six-sided stone chimney 92ft + weathervane; longer west wing, southeast wing; stone front terrace",
  "Photos viewed: stone base, steep dark shingle wings, conical head-house roof, dormer rows, massive stone chimney"],
 ["Wing roofs are planar prisms over footprint wing envelopes (bent footprint fan would twist); chimney height scaled to photo, below literal 92ft from lowest base",
  "Render1: head-house cone/chimney lost against wings - hexagon raised, cone steepened, wing ridges/dormers raised"], az=AZ,
 height_note="Overture heightM 8.78 is wing-eave scale; total 26.8m to weathervane, approaching text 92ft (28m) chimney from lowest base (indep review)")
