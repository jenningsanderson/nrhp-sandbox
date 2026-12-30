#!/usr/bin/env python3
"""MANUAL bespoke: Missoula Laundry Company (90000651), 1915 + 1928/29,
111 E. Spruce St. Read nomination S7 + Photos pp.1,3,5.
Evidence: large irregular one-story three-section vernacular/Art Deco
commercial, crenelated roof, twelve front bays, stone/concrete foundation,
brick + terra cotta walls, asphalt roof.
West third: crenelated roof, header crown cornice, raised stretcher belt
courses bracketing vertical spaced headers above 2-ft checkerboard panels
above belt courses; front vertical metal multi-pane windows, header flat
arches, centred keystones, header sills; wood double-door entry, pair of
four-light windows above; 3-4 ft applied mortar base; painted sign band
(blue on white -- modelled as plain light band, NO lettering fabricated).
West side: stepped roof, low-fired brick, nine bays narrow vertical metal
sash multi-light, 3-tier header relief arches, header sills, stone
foundation, painted sign.
Rear west: low-fired brick, wood 6-over-12 double-hung with steel grates,
painted sign, multipane wood garage door with 6 lights.
Central Art Deco (3 bays): crenelated terra cotta parapet, inset panels/
medallions, belt courses/sills, brick pilasters (centred headers, corner
stretchers), stretcher bond framed by vertical stretchers + square terra
cotta blocks at panel corners, multi-pane metal sash, plate-glass door +
full sidelights flanked by paired windows, inset panels above, three shed
canvas awnings above entry.
East section (4 bays): concrete cornice, pilasters, raised two-tier
stretcher belt below crown, recessed painted panels per bay (plain panels,
no lettering), three narrow multi-pane awning windows per bay, header
sills, continuous vertical stretcher lintel. East side: concrete diamond
medallions, pilasters/windows as front, steel double-door entry with
plywood panel above. Rear east: flat-roof cinder-block addition, parapets,
multi-pane metal windows.
Photos: p.1 oblique front from SW (west section foreground right, awninged
central section mid, east section far; west side right with sign + stepped
parapet); p.3 straight-on east side, 4 bays x 3 windows, diamond
medallions, central double door, light base; p.5 rear, sign band, garage
door right (west end from north), small door centre.
FOOTPRINT: Overture polygon 42.6 m front (SSW, Spruce) x ~40 m deep,
irregular rear/stepped SE corner -- fits 12 front bays (~3.5 m/bay),
9 west bays, 4 east bays. Used as-is. Front split west 5 / central 3 /
east 4 bays per text (5 inferred as 12-3-4).
HEIGHTS: Overture ML 6.11 m kept for east parapet; west 5.8 m, central
terra-cotta crenellation 7.0 m by photo p.1 proportion (central section
stands proud). Eave/parapet reported 6.11, total 7.0.
Local frame: u along front W->E, v inward NNE, origin front SW corner.
"""
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
import math, sys
from pathlib import Path
sys.path.insert(0, str((_REPO / 'pipeline/manual')))
from manual_lib import Builder, footprint, write_model, P
import footprints
FOOTPRINTS=[
 {'gersId':'056c9146-550e-42ba-804f-229c57b1443d','version':2,
  'outline':[[-113.9921549,46.8737254],[-113.99237,46.8733932],[-113.9918577,46.8732381],[-113.9918118,46.873309],[-113.9917881,46.8733018],[-113.991618,46.8735705],[-113.991875,46.8736407],[-113.9921549,46.8737254]]},
]
footprints.use(FOOTPRINTS)

REF, GERS = "90000651", "056c9146-550e-42ba-804f-229c57b1443d"
EAVE, TOTAL = 6.11, 7.0

def build():
    pts, b = footprint(GERS)
    B = Builder(pts); g = B.g
    # pts order: NW, SW(front W), front E, step, step, E, rear-mid
    O, C = pts[1], pts[2]
    L = math.hypot(C[0]-O[0], C[1]-O[1])
    EU = ((C[0]-O[0])/L, (C[1]-O[1])/L); EV = (-EU[1], EU[0])
    def T(u, v): return [O[0]+u*EU[0]+v*EV[0], O[1]+u*EU[1]+v*EV[1]]
    def S(u0, v0, u1, v1): return T(u0, v0), T(u1, v1)
    def UV(p): return ((p[0]-O[0])*EU[0]+(p[1]-O[1])*EU[1],
                       (p[0]-O[0])*EV[0]+(p[1]-O[1])*EV[1])
    uv = [UV(p) for p in pts]
    W = L; DEP = max(v for u, v in uv)          # ~40
    yaw = math.atan2(-EU[1], EU[0])
    # section boundaries along front (5 / 3 / 4 bays)
    U_W, U_C = W*5/12, W*8/12
    # ---- massing: actual footprint polygon walls, height by zone ----
    # front in three sections
    for (u0, u1, h) in [(0, U_W, 5.8), (U_W, U_C, 6.55), (U_C, W, EAVE)]:
        seg = S(u0, 0, u1, 0); B.wall(seg[0], seg[1], h, "wall", 0, 0)
    # remaining footprint edges (west, rear x2, east, SE step x2)
    edge_h = [5.8, None, 4.9, 4.9, EAVE, 5.5, 5.5]  # per pts edge i->i+1
    for i in range(len(pts)):
        if i == 1: continue                     # front, done above
        a, bb = pts[i], pts[(i+1) % len(pts)]
        B.wall(a, bb, edge_h[i], "wall", 0, 0)
    # flat asphalt roofs per section (behind parapets)
    for (u0, u1, v1, h) in [(0, U_W, DEP-0.6, 5.35), (U_W, U_C, DEP-0.6, 6.05),
                            (U_C, W+1.6, DEP-0.6, 5.65)]:
        a, bb, cc, d = T(u0+0.3, 0.5), T(u1-0.3, 0.5), T(u1-0.3, v1), T(u0+0.3, v1)
        g.quad("roof", P(a, h), P(bb, h), P(cc, h), P(d, h), u=8, v=8, normal=[0, 1, 0])
    # vertical step walls where section roof heights change (no floating slabs)
    for (u, h0, h1) in [(U_W, 5.35, 6.05), (U_C, 5.65, 6.05)]:
        seg = S(u, 0.4, u, DEP-0.6); B.wall(seg[0], seg[1], h1, "wall", h0, 0)
    # applied mortar / stone base, front + west + east
    for seg in [S(0, 0, W, 0), (pts[0], pts[1]), (pts[4], pts[5])]:
        B.strip(seg[0], seg[1], 0, 1.05, "trim", 0.06)
    f = S(0, 0, W, 0)
    def at(u): return u/W
    def tall_window(seg, t, w=1.05, h0=1.25, h1=3.95, key=True):
        B.rect(seg[0], seg[1], t, w, h0, h1, mullions=2)
        for k in (1, 2):                        # multi-pane horizontal rails
            h = h0 + k*(h1-h0)/3
            B.poly(seg[0], seg[1], t, w, [(-.5, h-.035), (.5, h-.035), (.5, h+.035), (-.5, h+.035)], "trim", 0.09)
        # header flat arch lintel + keystone + header sill
        B.poly(seg[0], seg[1], t, w+0.4, [(-.5, h1+0.08), (.5, h1+0.08), (.5, h1+0.34), (-.5, h1+0.34)], "wall", 0.09)
        if key:
            B.poly(seg[0], seg[1], t, 0.22, [(-.5, h1+0.02), (.5, h1+0.02), (.5, h1+0.48), (-.5, h1+0.48)], "trim", 0.11)
        B.poly(seg[0], seg[1], t, w+0.3, [(-.5, h0-0.18), (.5, h0-0.18), (.5, h0-0.04), (-.5, h0-0.04)], "wall", 0.09)
    # ---- WEST section front: 5 bays, checkerboard, belt courses, sign ----
    for h0, h1, off in [(4.35, 4.55, 0.10), (5.15, 5.35, 0.10), (5.55, 5.8, 0.16)]:
        seg = S(0, 0, U_W, 0); B.strip(seg[0], seg[1], h0, h1, "wall", off)
    seg = S(0, 0, U_W, 0); B.strip(seg[0], seg[1], 4.58, 5.12, "trim", 0.07)  # sign band
    for bay in range(5):                        # checkerboard panels above sign
        cu = (bay+0.5)*U_W/5
        for ix in range(4):
            for iz in range(2):
                pass  # alternating light/dark checkerboard
                B.poly(f[0], f[1], at(cu-0.66+ix*0.44), 0.40,
                       [(-.5, 5.16+iz*0.21), (.5, 5.16+iz*0.21),
                        (.5, 5.36+iz*0.21), (-.5, 5.36+iz*0.21)],
                       "trim" if (ix+iz) % 2 == 0 else "accent", 0.12)
        # vertical spaced headers between panels
        B.poly(f[0], f[1], at(bay*U_W/5), 0.24,
               [(-.5, 4.55), (.5, 4.55), (.5, 5.55), (-.5, 5.55)], "wall", 0.11)
    for bay in range(5):
        cu = (bay+0.5)*U_W/5
        if bay == 2:
            B.door(f[0], f[1], at(cu), w=1.7, h0=0.1, h1=2.9, double=True, transom=False)
            for du in (-0.55, 0.55):            # pair of four-light windows above
                B.rect(f[0], f[1], at(cu+du), 0.85, 3.15, 3.95, mullions=1)
        else:
            tall_window(f, at(cu))
    # crenellations west parapet
    for i in range(9):
        cu = (i+0.5)*U_W/9; p = T(cu, 0.25)
        g.box("wall", [p[0], 5.95, -p[1]], [0.9, 0.35, 0.5], yaw=yaw)
    # ---- CENTRAL Art Deco: 3 bays, pilasters, terra cotta, awnings ----
    seg = S(U_W, 0, U_C, 0)
    B.strip(seg[0], seg[1], 6.08, 6.55, "trim", 0.14)       # terra cotta parapet band
    for i in range(7):                                      # crenellation
        cu = U_W + (i+0.5)*(U_C-U_W)/7; p = T(cu, 0.25)
        g.box("trim", [p[0], 6.78, -p[1]], [0.85, TOTAL-6.55, 0.5], yaw=yaw)
    for i in range(4):                                      # pilasters
        cu = U_W + i*(U_C-U_W)/3
        B.poly(f[0], f[1], at(cu), 0.85, [(-.5, 0), (.5, 0), (.5, 5.95), (-.5, 5.95)], "wall", 0.16)
        B.poly(f[0], f[1], at(cu), 0.28, [(-.5, 1.0), (.5, 1.0), (.5, 5.6), (-.5, 5.6)], "trim", 0.19)
        B.disc(f[0], f[1], at(cu), 0.55, 5.35, "trim", 0.20, ring=False)  # medallion
    for bay in range(3):
        cu = U_W + (bay+0.5)*(U_C-U_W)/3
        # inset panel + terra cotta corner blocks
        B.poly(f[0], f[1], at(cu), 2.3, [(-.5, 4.55), (.5, 4.55), (.5, 5.75), (-.5, 5.75)], "trim", 0.08)
        for du in (-1.15, 1.15):
            for h in (4.55, 5.75):
                B.poly(f[0], f[1], at(cu+du), 0.34, [(-.5, h-0.17), (.5, h-0.17), (.5, h+0.17), (-.5, h+0.17)], "trim", 0.12)
        if bay == 1:
            B.door(f[0], f[1], at(cu), w=1.15, h0=0.1, h1=2.85, transom=False)
            for du in (-1.05, 1.05):            # full-length sidelights
                B.rect(f[0], f[1], at(cu+du), 0.8, 0.25, 2.85, mullions=0)
        else:
            for du in (-0.62, 0.62):            # paired multi-pane windows
                tall_window(f, at(cu+du), w=1.0, h0=1.0, h1=3.6, key=False)
        # shed canvas awning over each central bay
        a, bb, cc, d = T(cu-1.45, -1.55), T(cu+1.45, -1.55), T(cu+1.45, 0.05), T(cu-1.45, 0.05)
        g.quad("accent", P(a, 3.55), P(bb, 3.55), P(cc, 4.15), P(d, 4.15), u=2, v=1)
    # ---- EAST section front: 4 bays x 3 windows, panels, cornices ----
    seg = S(U_C, 0, W, 0)
    B.strip(seg[0], seg[1], 5.55, 5.82, "wall", 0.13)       # two-tier belt
    B.strip(seg[0], seg[1], 5.82, EAVE, "trim", 0.18)       # concrete crown cornice
    for i in range(5):
        cu = U_C + i*(W-U_C)/4
        B.poly(f[0], f[1], at(min(cu, W-0.01)), 0.8,
               [(-.5, 0), (.5, 0), (.5, 5.55), (-.5, 5.55)], "wall", 0.15)
    for bay in range(4):
        cu = U_C + (bay+0.5)*(W-U_C)/4
        B.poly(f[0], f[1], at(cu), 2.5, [(-.5, 4.45), (.5, 4.45), (.5, 5.35), (-.5, 5.35)], "trim", 0.08)  # recessed sign panel
        B.poly(f[0], f[1], at(cu), 2.7, [(-.5, 3.95), (.5, 3.95), (.5, 4.25), (-.5, 4.25)], "wall", 0.10)  # stretcher lintel
        for du in (-0.85, 0, 0.85):
            tall_window(f, at(cu+du), w=0.78, h0=1.25, h1=3.90, key=False)
    # ---- WEST side: 9 bays, stepped parapet, sign band ----
    west = (pts[0], pts[1])                     # NW -> SW; t=0 rear, 1 front
    B.strip(west[0], west[1], 4.55, 5.15, "trim", 0.07)     # painted sign band
    for bay in range(9):
        t = (bay+0.5)/9
        tall_window(west, t, w=0.85, h0=1.3, h1=3.9, key=False)
        for k in range(3):                      # 3-tier header relief arches
            h = 4.02 + k*0.17
            B.poly(west[0], west[1], t, 1.25-k*0.18,
                   [(-.5, h), (.5, h), (.5, h+0.13), (-.5, h+0.13)], "wall", 0.09)
    for i in range(8):                          # stepped parapet descending rearward
        t = (i+0.5)/8
        p = [west[0][0]+(west[1][0]-west[0][0])*t, west[0][1]+(west[1][1]-west[0][1])*t]
        # step in toward building centre a touch
        h = 5.15 + i*0.11
        g.box("wall", [p[0], h, -p[1]], [3.6, 0.55, 0.55], yaw=yaw+math.pi/2)
    # ---- EAST side: 4 bays x 3, diamond medallions, double door (p.3) ----
    east = (pts[4], pts[5])                     # SE step -> E corner
    B.strip(east[0], east[1], 5.55, EAVE, "trim", 0.14)
    for bay in range(4):
        t = (bay+0.5)/4
        B.poly(east[0], east[1], t, 0.95,
               [(0, 4.42), (0.5, 4.88), (0, 5.34), (-0.5, 4.88)], "trim", 0.10)  # diamond
        if bay == 1:
            B.door(east[0], east[1], t, w=2.4, h0=0.1, h1=3.6, double=True, transom=False)
            B.poly(east[0], east[1], t, 2.2, [(-.5, 3.55), (.5, 3.55), (.5, 4.3), (-.5, 4.3)], "trim", 0.08)  # plywood panel
            for dt in (-0.11, 0.11):
                tall_window(east, t+dt, w=0.85, h0=1.20, h1=3.95, key=False)
        else:
            for dt in (-0.062, 0, 0.062):
                tall_window(east, t+dt, w=0.68, h0=1.35, h1=3.85, key=False)
    for i in range(5):                          # east pilasters
        B.poly(east[0], east[1], i/4 if i < 4 else 0.995, 0.8,
               [(-.5, 0), (.5, 0), (.5, 5.55), (-.5, 5.55)], "wall", 0.15)
    # ---- REAR: west 6-over-12 + grates + garage; east cinder addition ----
    rear_w = (pts[6], pts[0])                   # rear-mid -> NW
    B.strip(rear_w[0], rear_w[1], 4.35, 4.95, "accent", 0.07)  # dark sign band (white on black)
    for i, t in enumerate((0.18, 0.38, 0.58)):
        B.rect(rear_w[0], rear_w[1], t, 1.15, 1.25, 3.75, mullions=2)
        for k in range(4):                      # steel grate bars
            B.poly(rear_w[0], rear_w[1], t-0.03+k*0.02, 0.05,
                   [(-.5, 1.25), (.5, 1.25), (.5, 3.75), (-.5, 3.75)], "accent", 0.12)
    B.door(rear_w[0], rear_w[1], 0.82, w=3.0, h0=0.05, h1=3.3, double=True, transom=False)  # garage
    for du in (-0.75, 0.75):
        B.rect(rear_w[0], rear_w[1], 0.82+du/23.0, 1.1, 2.45, 3.05, mullions=2)  # 6 lights
    rear_e = (pts[5], pts[6])                   # E corner -> rear-mid
    B.strip(rear_e[0], rear_e[1], 4.9, 5.5, "trim", 0.10)   # cinder-block parapet
    for t in (0.22, 0.5, 0.78):
        tall_window(rear_e, t, w=1.3, h0=1.4, h1=3.7, key=False)
    B.door(rear_e[0], rear_e[1], 0.5, w=1.1, h0=0.1, h1=2.7, transom=False)
    # chimney stack rear (photo p.5 tall thin stack) + roof vents
    for (u, v, h, wdt) in [(W*0.42, DEP-6, 8.6, 0.55), (W*0.75, DEP-10, 7.2, 0.8)]:
        p = T(u, v); g.box("wall", [p[0], h/2+2.5, -p[1]], [wdt, h-2.5, wdt], yaw=yaw)
    return B

if __name__ == "__main__":
    B = build()
    write_model(REF, "Missoula Laundry Company", GERS, B,
                [0.48, 0.30, 0.24, 1], [0.30, 0.29, 0.28, 1], [0.14, 0.17, 0.19, 1],
                EAVE, TOTAL,
                "Manual bespoke from S7 + Photos pp.1,3,5 viewed. Three sections: west "
                "checkerboard/belt-course/sign band, central Art Deco terra-cotta crenellation "
                "7.0m with pilasters/medallions/awnings, east 4 bays x3 windows with concrete "
                "cornice; west side 9 bays stepped parapet, east side diamond medallions + "
                "double door, rear garage/sign/cinder addition. Sign bands plain, no lettering "
                "fabricated. Footprint used as-is; Overture 6.11m kept east. No generator, "
                "no photo textures.", texture="brick")

# --- county-package candidate tail (Montana redo group D, 2026-12-29) ---
# Legacy bespoke script above writes its final model to a legacy path
# (by-gers/<GERS>/model.gltf, county models-by-gers/<GERS>.gltf, or
# public/models/montana/<REF>.gltf). pipeline.county_package's legacy
# adapter looks for candidate.gltf beside sculpt.py first; without it, it
# either fails or silently packages the alphabetically-first county
# models-by-gers/*.gltf (another building's model -- observed in Madison:
# 86002933 packaged 85003380's geometry). Copy THIS building's freshest
# just-written model to candidate.gltf. Geometry/evidence unchanged;
# stages remain honestly legacy single-stage (builder labels 3/4/5).
def _county_package_candidate():
    import shutil as _sh, time as _time
    from pathlib import Path as _P
    _here = _P(__file__).resolve().parent
    _repo = next(q for q in _here.parents if (q / "pipeline/sculpt_lib.py").exists())
    _cands = [
        _repo / "models/montana/by-gers/056c9146-550e-42ba-804f-229c57b1443d/model.gltf",
        _here.parent / "models-by-gers/056c9146-550e-42ba-804f-229c57b1443d.gltf",
        _repo / "public/models/montana/90000651.gltf",
        _here / "model.gltf",
        _here / "90000651.gltf",
        _here / "056c9146-550e-42ba-804f-229c57b1443d.gltf",
    ]
    _existing = [p for p in _cands if p.exists() and p.name != "candidate.gltf"]
    if not _existing:
        raise RuntimeError("county-package candidate: 90000651 wrote no model to any known legacy path: "
                           + ", ".join(str(p) for p in _cands))
    _src = max(_existing, key=lambda p: p.stat().st_mtime)
    if _time.time() - _src.stat().st_mtime > 3600:
        raise RuntimeError(f"county-package candidate: 90000651 freshest legacy model is stale "
                           f"({(_time.time()-_src.stat().st_mtime)/60:.0f} min old): {_src}")
    _sh.copyfile(_src, _here / "candidate.gltf")
    print("candidate.gltf <-", _src)
_county_package_candidate()
