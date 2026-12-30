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
 {'gersId':'500993a0-a62a-417d-9e4f-fdcb2bbf5d9d','version':1,
  'outline':[[-122.6809044,45.5173153],[-122.6811621,45.517384],[-122.6812331,45.5172533],[-122.6813602,45.5170187],[-122.6813112,45.5170057],[-122.6813363,45.5169595],[-122.6811277,45.5169039],[-122.680941,45.5172478],[-122.6809044,45.5173153]]},
]
footprints.use(FOOTPRINTS, name='New Heathman Hotel')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF = "84003087"; AZ = 35
# Evidence: New Heathman Hotel 1927, 10 stories, reinforced concrete faced
# light combed-face brick on N+E principal facades, 160x70ft, flat concrete
# roof, diamond diaperwork dark/light brick top story, cast-stone quoins at
# visible corners + 2nd-story window quoining/open pediments/blind
# balustrades, wide horizontal panels at 2nd+10th floors, corbel-table
# cornice, N elevation 7 bays, E (Broadway) 13 bays, 2nd casements, upper
# 8/8 double-hung, diagonally angled main entrance on Salmon (N), ground
# retail Broadway. S+W walls unfaced painted concrete. Photos viewed: flat
# roof, diaper top floor, regular window grid, ground awnings, chamfered
# corner entrance, HEATHMAN HOTEL roof sign (not modelled as geometry mass).
# Footprint 8 pts rotated; edge6 = E/Broadway long facade, edge0+7 = N/Salmon.
b = B(REF, wall=(0.62,0.50,0.42), roof=(0.45,0.43,0.40), trim=(0.82,0.78,0.70), accent=(0.38,0.30,0.26))
b.colors["stone"] = (0.58,0.55,0.50)
EAVE = 31.0
b.walls(EAVE, mat="wall")
b.walls(4.4, mat="stone")                        # ground retail story
band(b, 4.4, 5.0, "trim", 0.14)                  # panel above ground floor
band(b, 7.6, 8.05, "trim", 0.14)                 # wide 2nd-floor panel
band(b, 27.9, 28.45, "trim", 0.14)               # wide 10th-floor panel
band(b, 28.45, EAVE, "stone", 0.07)              # diamond-diaper top story field (lightened, indep review)
band(b, EAVE-0.45, EAVE, "trim", 0.20)           # corbel cornice
b.flat_roof(EAVE, mat="roof", overhang=0.1)      # flat concrete roof + parapet
# window grid: floors 2..10 (2nd taller casements), E 13 bays, N 7 bays
for f in range(9):
    h0 = 5.35 + f*2.95; h1 = h0 + (1.95 if f == 0 else 1.65)
    if f == 8: h0, h1 = 28.75, 30.45
    panels(b, 6, 13, h0, h1, w=1.05)             # east/Broadway
    panels(b, 0, 7, h0, h1, w=1.05)              # north/Salmon
    panels(b, 2, 8, h0, h1, w=0.95)              # west (painted concrete, plainer)
    panels(b, 5, 6, h0, h1, w=0.95)              # south
    panels(b, 3, 2, h0, h1, w=0.9); panels(b, 4, 2, h0, h1, w=0.9)
    panels(b, 7, 2, h0, h1, w=0.95)              # chamfer corner windows (indep review: was blank)
# ground storefronts + awnings (photo) E and N; angled Salmon entrance edge7
panels(b, 6, 9, 0.15, 3.7, w=2.3, doors={4})
panels(b, 0, 5, 0.15, 3.7, w=2.3)
panels(b, 7, 1, 0.05, 3.9, w=2.6, doors={0})     # diagonal corner entrance
for idx in (6, 0):
    a, c = b.edges()[idx]; n, L = b.outward(a, c)
    yaw = math.atan2(c[1]-a[1], c[0]-a[0])
    mx, my = (a[0]+c[0])/2 + n[0]*1.05, (a[1]+c[1])/2 + n[1]*1.05
    b.box("accent", mx, my, 3.85, 4.15, L*0.92, 2.1, yaw=yaw)  # awning band
# cast-stone quoins at the three visible corners (NE chamfer ends, SE, NW)
for (x, y) in [(18.6,17.6),(15.7,10.2),(1.1,-27.9),(-1.5,25.2)]:
    for k in range(10):
        b.box("trim", x, y, 4.6+k*2.65, 5.7+k*2.65, 0.55, 0.55)
# dark diaper diamonds on light top-story field, E+N (indep review)
for idx in (6, 0):
    a, c = b.edges()[idx]; n, L = b.outward(a, c); yaw = math.atan2(c[1]-a[1], c[0]-a[0])
    for k in range(int(L//1.6)):
        t = (k+0.5)/(int(L//1.6)); x = a[0]+(c[0]-a[0])*t+n[0]*0.16; y = a[1]+(c[1]-a[1])*t+n[1]*0.16
        b.box("accent", x, y, 29.55 if k % 2 else 28.75, 30.05 if k % 2 else 29.25, 0.5, 0.14, yaw=yaw)
# rooftop penthouse/mechanical (photo: small roof structures)
b.box("stone", b.cx-3, b.cy+2, EAVE, EAVE+1.1, 5.5, 4.0, yaw=0.42)
finish(b, EAVE, 32.2,
 ["Text: 1927, 10-story RC, light combed brick N+E, 160x70ft, flat roof, diamond diaper top story, cast-stone quoins/panels 2nd+10th, corbel cornice, N 7 bays/E 13 bays, angled Salmon entrance, Broadway retail",
  "Photos viewed: flat roof+parapet, diaper top floor, regular grid, ground awnings, chamfered corner entrance"],
 ["Diaper diamonds rendered as dark top-story field (pattern not modelled per-brick); roof sign omitted; S/W painted-concrete distinction noted not colour-split per edge",
  "Footprint plan irregular/rotated vs text rectangle; modelled footprint-rooted as-is"],
 az=AZ, height_note="Overture heightM 32.2/10 floors adopted as parapet top; eave 31.0")
