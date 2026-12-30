#!/usr/bin/env python3
"""MANUAL bespoke: Square Butte School (13000496), 1918, George Shanley.
Photos PDF is NPS not-digitized placeholder; nomination Text PDF embeds
photos pp.40-46,47-51 (east p.47, north p.48, south p.49, west/shed
pp.50-51) - all viewed. Section 7: 58ft N-S x 29.5ft E-W yellow-brick
block, one main story over daylight basement, full-height centred entry
bay 13x7ft projecting east, faces east, bell chamber 44x44in louvered
above entry, shonkinite surround + 1918 plaque, tan rowlock belt course
above main windows, minimal castellation on tan parapet, gently sloped
roof (10in fall E-W), 6 main + 6 basement windows east (3+3 each side of
bay), 4 main + 1 basement N and S, tan hood moulds/sills, rectangular tan
accents between upper/lower windows. West: non-historic (1973-90) wood
shed/garage 56.75x23ft obscuring lower west wall, metal shed roof to
mid-elevation, 16x14ft vehicle opening south, 1/1 window north.
FOOTPRINT: OSM polygon = school (x -0.1..8.9 = 9.0m, y +-8.9 = 17.8m,
matching 29.5x58ft) + entry bay (x to 10.95, 4.8m wide vs 13ft=3.96m
stated) + west shed extending to x=-9.61 (9.5m deep vs 23ft=7.0m stated;
photo p.50 shows carport overhang - flagged). Heights by photo proportion
(parapet ~7.2m, raised entry parapet 8.0m); Overture ML 4.76m rejected
as shed/main average, flagged. Playground (contributing structure) not
modeled - building only.
Plan: x east, y north, footprint centroid origin.
"""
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
from manual_lib import Builder, footprint, write_model, P
import footprints
FOOTPRINTS=[
 {'gersId':'1e542544-2b88-45fc-8602-750c2aaa592e','version':2,
  'outline':[[-110.2020963,47.5166466],[-110.2023417,47.5166483],[-110.2023442,47.5164857],[-110.2020988,47.516484],[-110.2020978,47.5165444],[-110.2020714,47.5165442],[-110.2020708,47.5165878],[-110.2020972,47.5165879],[-110.2020963,47.5166466]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "13000496", "1e542544-2b88-45fc-8602-750c2aaa592e"
PARAPET, ENTRY_TOP = 7.2, 8.0
# main block / entry bay / shed extents from footprint + stated dims
MX0, MX1, MY = -0.1, 8.9, 8.85      # main block
EX1, EY = 10.95, 2.4                # entry bay east face, half-width
SX0 = -9.55                         # shed west face

def build():
    pts, b = footprint(GERS); B = Builder(pts); g = B.g
    # --- main block walls (east face split around entry bay) ---
    east_n = ([MX1, EY], [MX1, MY]); east_s = ([MX1, -MY], [MX1, -EY])
    north = ([MX1, MY], [MX0, MY]); south = ([MX0, -MY], [MX1, -MY])
    west = ([MX0, MY], [MX0, -MY])
    for seg in (east_n, east_s, north, south, west):
        B.wall(seg[0], seg[1], PARAPET, "wall", 0, 0)
        B.strip(seg[0], seg[1], 0, 0.35, "trim", 0.05)          # water table
        B.strip(seg[0], seg[1], 6.05, 6.32, "trim", 0.09)       # tan belt course
        B.strip(seg[0], seg[1], PARAPET-0.28, PARAPET, "trim", 0.07)  # parapet band
    # minimal castellation: small notched blocks along parapet (photo p.47)
    for seg in (east_n, east_s, north, south):
        a, bb = seg; L = ((bb[0]-a[0])**2 + (bb[1]-a[1])**2) ** .5
        n = max(2, int(L / 1.45))
        for i in range(n):
            B.rect(a, bb, (i+0.5)/n, 0.55, PARAPET, PARAPET+0.22, mat="wall", trim=False, mullions=0)
    # gently sloped roof behind parapet, falling east->west 0.25m
    g.quad("roof", P([MX0, -MY], 6.85), P([MX1, -MY], 7.1), P([MX1, MY], 7.1),
           P([MX0, MY], 6.85), u=4, v=6, normal=[0, 1, 0])
    # --- entry bay (full height, raised parapet) ---
    e_front = ([EX1, -EY], [EX1, EY]); e_n = ([MX1, EY], [EX1, EY]); e_s = ([EX1, -EY], [MX1, -EY])
    for seg in (e_front, e_n, e_s):
        B.wall(seg[0], seg[1], ENTRY_TOP-0.25, "wall", 0, 0)
        B.strip(seg[0], seg[1], 6.05, 6.32, "trim", 0.09)
    # stepped castellated cap on entry front (photo: stepped shoulders)
    for t, w, h in [(0.5, 2.6, ENTRY_TOP), (0.16, 1.1, ENTRY_TOP-0.28), (0.84, 1.1, ENTRY_TOP-0.28)]:
        B.rect(e_front[0], e_front[1], t, w, ENTRY_TOP-0.55, h, mat="wall", trim=False, mullions=0)
    # 1918 plaque (dark stone) + bell chamber louver with tan hood mould
    B.rect(e_front[0], e_front[1], 0.5, 1.25, 7.1, 7.5, mat="accent", trim=True, mullions=0)
    B.rect(e_front[0], e_front[1], 0.5, 1.12, 4.55, 5.67, mat="accent", trim=True, mullions=0)
    for i in range(5):  # horizontal louvers
        B.rect(e_front[0], e_front[1], 0.5, 1.12, 4.68+i*0.2, 4.78+i*0.2, mat="trim", trim=False, mullions=0)
    # shonkinite entry surround, door + 8-light sidelights + transom, stoop
    for t in (0.205, 0.795):  # shonkinite surround jambs + lintel
        B.rect(e_front[0], e_front[1], t, 0.34, 0.3, 3.9, mat="trim", trim=False, mullions=0)
    B.rect(e_front[0], e_front[1], 0.5, 3.1, 3.72, 3.95, mat="trim", trim=False, mullions=0)
    B.poly(e_front[0], e_front[1], 0.5, 1.15, [(-.5,0.35),(.5,0.35),(.5,2.85),(-.5,2.85)], "accent", 0.08)
    for t in (0.315, 0.685):
        B.poly(e_front[0], e_front[1], t, 0.4, [(-.5,0.7),(.5,0.7),(.5,2.85),(-.5,2.85)], "accent", 0.08)
    B.poly(e_front[0], e_front[1], 0.5, 2.3, [(-.5,3.0),(.5,3.0),(.5,3.62),(-.5,3.62)], "accent", 0.08)
    B.steps(e_front[0], e_front[1], 0.5, w=2.6, top=0.35, n=2)
    # entry bay side tall 9/9 windows between basement/main levels
    B.rect(e_n[0], e_n[1], 0.5, 0.95, 1.5, 4.3, mullions=1)
    B.rect(e_s[0], e_s[1], 0.5, 0.95, 1.5, 4.3, mullions=1)
    # --- east facade 3+3 tall main windows, 3+3 basement, tan accents ---
    for seg in (east_n, east_s):
        for t in (0.2, 0.5, 0.8):
            B.rect(seg[0], seg[1], t, 1.15, 3.15, 5.75, mullions=1)
            B.rect(seg[0], seg[1], t, 1.15, 5.82, 6.0, mat="trim", trim=False, mullions=0)  # hood mould
            B.rect(seg[0], seg[1], t, 1.05, 0.75, 1.95, mullions=1)                        # basement 3/3
            B.rect(seg[0], seg[1], t, 1.25, 2.25, 2.85, mat="trim", trim=False, mullions=0)  # tan accent panel
    # --- north & south: 4 tall main, 1 basement (west end), doors/chute ---
    for seg, is_north in ((north, True), (south, False)):
        for t in (0.16, 0.38, 0.60, 0.82):
            B.rect(seg[0], seg[1], t, 1.1, 3.15, 5.75, mullions=1)
            B.rect(seg[0], seg[1], t, 1.1, 5.82, 6.0, mat="trim", trim=False, mullions=0)
            B.rect(seg[0], seg[1], t, 1.2, 2.25, 2.85, mat="trim", trim=False, mullions=0)
        # basement window at west end (t near MX0 end)
        t_west = 0.93 if is_north else 0.07
        B.rect(seg[0], seg[1], t_west, 1.0, 0.75, 1.95, mullions=1)
    # north-east basement door + concrete stairs; south-east coal chute
    B.door(north[0], north[1], 0.06, w=0.95, h0=0.35, h1=2.5, transom=False)
    B.steps(north[0], north[1], 0.06, w=1.3, top=0.35, n=2)
    B.rect(south[0], south[1], 0.93, 1.02, 0.5, 1.95, mat="roof", trim=True, mullions=0)  # boarded chute
    # west wall upper windows above shed roof (sealed, per text)
    B.rect(west[0], west[1], 0.3, 1.1, 4.6, 6.0, mullions=1)
    # --- non-historic west shed/garage (1973-90), board walls, metal roof ---
    s_west = ([SX0, MY-0.15], [SX0, -MY+0.15])
    s_north = ([MX0, MY-0.15], [SX0, MY-0.15]); s_south = ([SX0, -MY+0.15], [MX0, -MY+0.15])
    for seg in (s_west, s_north, s_south):
        B.wall(seg[0], seg[1], 3.15, "roof", 0, 0)   # weathered board, roof-grey-brown
    # shed roof sloping down west, open eave overhang
    g.quad("roof", P([SX0-0.35, -MY], 3.3), P([MX0, -MY], 4.45), P([MX0, MY], 4.45),
           P([SX0-0.35, MY], 3.3), u=4, v=6, normal=[0, 1, 0])
    # south vehicle opening (dark, 14ft wide) + north 1/1 window + furnace pipe
    B.rect(s_south[0], s_south[1], 0.5, 4.27, 0.05, 3.0, mat="accent", trim=False, mullions=0)
    B.rect(s_north[0], s_north[1], 0.5, 0.9, 1.4, 2.5, mullions=0)
    g.cylinder("accent", [-4.5, 4.0, -4.0], 0.14, 1.6, segments=8)
    return B

if __name__ == "__main__":
    B = build()
    write_model(REF, "Square Butte School", GERS, B,
        [0.86, 0.60, 0.36, 1], [0.45, 0.40, 0.34, 1], [0.16, 0.18, 0.20, 1],
        PARAPET, ENTRY_TOP,
        "Manual bespoke from Section 7 + Text-PDF photos pp.47-51 viewed (Photos PDF is NPS placeholder). "
        "Yellow/orange brick 58x29.5ft block, daylight basement, centred east entry bay with bell louver, "
        "1918 plaque, shonkinite surround, tan belt course/castellated parapet 7.2m, entry parapet 8.0m by "
        "photo proportion (Overture ML 4.76m rejected, flagged); non-historic west shed/garage modeled lower. "
        "Footprint includes shed (9.5m deep vs 23ft stated) and entry bay 4.8m wide vs 13ft stated - flagged. "
        "No generator, no photo textures.", texture="brick")
