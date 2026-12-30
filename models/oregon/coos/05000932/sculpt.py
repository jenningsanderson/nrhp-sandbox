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
from footprint_builder import B, record
import footprints
FOOTPRINTS=[
 {'gersId':'178b1272-38df-475a-9e48-296bb0d4a56b','version':2,
  'outline':[[-124.224955,43.406721],[-124.224198,43.406722],[-124.2242,43.407264],[-124.224329,43.407264],[-124.224329,43.407322],[-124.224193,43.407322],[-124.224193,43.407377],[-124.224579,43.407376],[-124.224578,43.407133],[-124.224954,43.407132],[-124.224953,43.406966],[-124.224645,43.406967],[-124.224645,43.407012],[-124.22461,43.407012],[-124.22461,43.407047],[-124.22443,43.407047],[-124.22443,43.40701],[-124.224476,43.40701],[-124.224476,43.406954],[-124.224382,43.406954],[-124.224382,43.406919],[-124.224336,43.406919],[-124.224336,43.406882],[-124.224955,43.406881],[-124.224955,43.406721]]},
]
footprints.use(FOOTPRINTS, name='Hotel North Bend')
from _oregon_helpers import panels, T
from _oregon_finish import finish
REF="05000932"; AZ=35  # render1 az215 showed inner ell; az35 = photo SE facade
# Evidence: Text S7 read - 1922 Tudor Revival reinforced-concrete hotel, 5 stories
# (+hidden mezzanine), ground/basement rectangle ~60ft Sherman(E) x 105ft
# Virginia(S), upper 4 floors ell-shaped (38ft deep on Virginia, 28ft on Sherman),
# low-slope roofs w/ parapets, lower NW roof, S facade 7 bays, E facade 3 bays
# w/ central bank entry, corner parapet projections w/ pediment tops over arched
# recesses, crenellation hints, board-formed plain W/N faces, wood storefronts.
# Photos viewed: SE facade, S commercial entrance, SW/long facade, sign detail.
# FOOTPRINT HELD: queue polygon 61.6x72.5m / 2991m2 merges whole block; documented
# building is 18.3x32.0m / ~585m2. Model sculpted at documented scale rooted at
# footprint SE corner (26.5,-35.0); do NOT publish until rematched.
b=B(REF, wall=(0.74,0.70,0.62), roof=(0.34,0.33,0.31), trim=(0.85,0.81,0.72), accent=(0.52,0.48,0.42))
b.colors["recess"]=(0.45,0.42,0.38)
# local frame: origin SE corner, u west(-x global via 180deg), v south? Use T with
# u_deg=180: +u = west, +v = south... simpler: build in global coords with T(ox,oy,0)
# +u east, +v north; hotel occupies u[-32,0] rel SE corner, v[0,18.3]
t=T(b,26.5,-35.0,0)
# ground floor full rectangle 32.0 x 18.3, h 4.5
t.walls(-16,9.15,32.0,18.3,4.5,mat="wall")
t.slab(-20.2,14.95,23.6,6.9,4.62,mat="roof")        # lower NW roof only (render1 full slab banded S facade)
# upper ell: south wing 32 x 11.6 + east wing north strip 8.5 wide x 6.7
t.walls(-16,5.8,32.0,11.6,16.9,4.5,mat="wall")
t.walls(-4.25,14.95,8.5,6.7,16.9,4.5,mat="wall")
t.slab(-16,5.8,32.3,11.9,17.05,mat="roof")
t.slab(-4.25,14.95,8.8,7.0,17.05,mat="roof")
# parapet bands S+E at both roof levels
for (cu,cv,su,sv,h) in [(-16,0.15,32.2,0.3,17.7),(-0.15,9.15,0.3,18.5,17.7),
                        (-16,0.15,32.2,0.3,5.15),(-0.15,9.15,0.3,18.5,5.15)]:
    t.box(cu,cv,h-0.65,h,su,sv,"wall")
# corner pediment projections (SE, SW, NE of ell) + crenellation blocks S/E
# INDEPENDENT REVIEW fix: corner projections are tall arched pediment SCREENS
# (text: pediment mirroring flattened arches; photos: arched opening, ~1 storey
# above parapet), not pyramid caps. Screens on the S/E faces of each corner.
for (cu,cv) in [(-0.6,0.6),(-31.4,0.6),(-0.6,17.7)]:
    t.box(cu,cv,16.9,18.55,1.9,1.9,"trim")
    t.box(cu,cv,18.55,18.85,2.1,2.1,"accent")
t.panel(-0.6,0,0,-1,17.15,18.15,w=1.0,mat="recess",arch=True)   # SE screen arch (S)
t.panel(0,0.6,1,0,17.15,18.15,w=1.0,mat="recess",arch=True)    # SE screen arch (E)
t.panel(-31.4,0,0,-1,17.15,18.15,w=1.0,mat="recess",arch=True) # SW screen arch
t.panel(0,17.7,1,0,17.15,18.15,w=1.0,mat="recess",arch=True)   # NE screen arch
for k in range(15):
    t.box(-30.5+k*2.05,0.15,17.7,18.25,0.9,0.32,"trim")  # crenellation merlons (photo: pronounced)
for k in range(8):
    t.box(-0.15,1.6+k*2.05,17.7,18.25,0.32,0.9,"trim")
# ground: S 7 arched bays (recess+arch), center hotel entry door; E 3 bays, center bank door
for k in range(7):
    cu=-28.6+k*4.2
    t.panel(cu,0,0,-1,0.35,3.9,w=3.4,mat="recess",arch=True)  # wide flattened arch (photo)
    t.panel(cu,0,0,-1,0.35,3.15,w=2.9,mat="glass",arch=True)
t.panel(-16,0,0,-1,0.05,3.1,w=1.8,mat="door",arch=True)
for k,cv in enumerate((3.2,9.15,15.1)):
    t.panel(0,cv,1,0,0.35,3.9,w=4.2,mat="recess",arch=True)
    t.panel(0,cv,1,0,0.35,3.15,w=3.6,mat="glass",arch=True)
    if k==1: t.panel(0,cv,1,0,0.05,3.0,w=1.5,mat="door",arch=True)  # bank entry door within arch
# upper windows: S paired per bay x7, E paired x3, plain N/W sparse; 4 floors
for f in range(4):
    h0=5.6+f*3.05; h1=h0+1.75
    # INDEPENDENT REVIEW fix: TRIPLE narrow windows per bay (photo p.7 S facade
    # 7 bays x 3; p.1 E likewise), not pairs
    for k in range(7):
        for d in (-1.05,0,1.05): t.panel(-28.6+k*4.2+d,0,0,-1,h0,h1,w=0.75)
    for cv in (3.2,9.15,15.1):
        for d in (-1.05,0,1.05): t.panel(0,cv+d,1,0,h0,h1,w=0.75)
    for k in range(6): t.panel(-28+k*4.6,11.6,0,1,h0,h1,w=1.0)      # ell inner N face
    for k in range(3): t.panel(-32,2.5+k*3.6,-1,0,h0,h1,w=1.0)      # plain W
    for k in range(2): t.panel(-6.5+k*3.4,18.3,0,1,h0,h1,w=1.0)     # plain N (east wing)
finish(b,16.9,18.85,
 ["Text: 1922 Tudor Revival concrete, 5 stories, 60x105ft ground rectangle, upper ell (38ft Virginia/28ft Sherman), low-slope parapet roofs + lower NW roof, S 7 bays/E 3 bays, corner pediment parapets over arched recesses, crenellation hints, plain board-formed N/W",
  "Photos viewed: SE+S+long facades, arched ground recesses, triple upper windows per bay (independent review), raised corner parapets, faded HOTEL NORTH BEND sign (not modeled)"],
 ["HELD: queue footprint 2991m2/61.6x72.5m merges whole block vs documented ~585m2/18.3x32.0m; model at documented scale at footprint SE corner, rematch required before publishing",
  "Mezzanine hidden from exterior not modeled; vinyl replacement windows shown as original triple sash; sign/lattice recess infill simplified"],
 held=True, held_reason="Footprint merged/oversize: 2991m2 block polygon vs documented 60x105ft (~585m2) hotel; model sculpted at documented scale at SE corner, needs rematch",
 mismatch="area 2991m2 vs documented ~585m2; dims 61.6x72.5m vs 32.0x18.3m",
 az=AZ, height_note="5 stories from text (ground 4.5 + 4x3.05 + parapet); Overture heightM 6.44 is merged-block underestimate, rejected")
