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
 {'gersId':'570f18cf-3af7-4165-acfe-0541c222c0a3','version':2,
  'outline':[[-121.7111868,45.3310533],[-121.7111335,45.3310418],[-121.7111082,45.3310593],[-121.7110941,45.3310485],[-121.7108714,45.3308793],[-121.7108521,45.3308919],[-121.7108609,45.3308986],[-121.7107684,45.3309587],[-121.7107596,45.3309521],[-121.7107412,45.330964],[-121.710793,45.3310034],[-121.7106516,45.3310954],[-121.7106737,45.3311121],[-121.7103993,45.3311598],[-121.710415,45.3312043],[-121.7104449,45.3311991],[-121.7104631,45.3312509],[-121.7104332,45.3312561],[-121.71045,45.3313038],[-121.7104967,45.3312957],[-121.7105262,45.3312906],[-121.710532,45.331307],[-121.7107182,45.3312746],[-121.7107124,45.3312582],[-121.7108166,45.3312401],[-121.7107937,45.3311751],[-121.7109044,45.3311031],[-121.7110149,45.331183],[-121.7110265,45.3312055],[-121.7110429,45.3312027],[-121.7110646,45.3312643],[-121.7110482,45.3312671],[-121.7110553,45.3312872],[-121.7110902,45.3312811],[-121.7112312,45.3313122],[-121.7112606,45.3313279],[-121.711281,45.331315],[-121.71137,45.3312575],[-121.7113451,45.3312413],[-121.7116936,45.3311847],[-121.7117147,45.3312347],[-121.7117325,45.3312314],[-121.7117299,45.3312243],[-121.7118381,45.3312045],[-121.7118417,45.3312136],[-121.7118594,45.3312105],[-121.7118383,45.3311577],[-121.711975,45.3311331],[-121.712045,45.3311199],[-121.7120334,45.3310904],[-121.7120509,45.331087],[-121.7120328,45.3310454],[-121.7120162,45.3310489],[-121.7120089,45.3310301],[-121.7120051,45.3310181],[-121.71181,45.3310509],[-121.7117905,45.3309927],[-121.7117711,45.3309959],[-121.7117747,45.3310067],[-121.7116671,45.3310245],[-121.7116635,45.3310138],[-121.7116403,45.3310176],[-121.7116598,45.3310757],[-121.7114345,45.331113],[-121.7114059,45.3311178],[-121.7113987,45.3310988],[-121.7113474,45.3310878],[-121.7113394,45.3310671],[-121.7113222,45.3310495],[-121.7112976,45.3310369],[-121.7112685,45.3310306],[-121.7112381,45.3310314],[-121.7112098,45.3310393],[-121.7111868,45.3310533]]},
]
footprints.use(FOOTPRINTS, name='Timberline Lodge')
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
