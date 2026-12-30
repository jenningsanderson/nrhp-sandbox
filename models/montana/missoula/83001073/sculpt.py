#!/usr/bin/env python3
"""MANUAL bespoke: John M. Keith House (83001073), 1110 Gerald Ave, Missoula,
ca.1910 Link & Haire, later Sigma Chi house.
Read S7 + Photos p.1 (caption p.2: looking northeast, camera SW: west front
left, south side right, conifers obscuring).
Evidence: two-and-one-half story masonry, heavy planar character, rectangular
first-floor plan w/ rear kitchen wing, large sun porch with no roof, detailed
entry porch on main (west) facade with sun deck above, porte cochere on north
facade; low-sloped hip roofs terra cotta tile wide overhangs; chimneys capped
with terra cotta tile hip roofs wide overhangs; high-fired brick brown-rust
full range, quoined colour corners w/o surface articulation; granite ashlar
foundation w/ granite cap (front brick base w/ granite cap); fixed/casement/
awning-transom windows, leaded stained glass panels, granite sills, granite
string course at 2nd-floor sill; bracketed wood eaves; square heavy squat
columns in combination w/ granite capitals ogee profile.
Footprint (OSM 19 pts, 28.1x27.0m) decomposed: main block x-8.9..6.7,
y-11.2..10.3; east rear kitchen wing x6.7..14.0 y-9.5..3.0; west entry/sun
porch terrace x-14.1..-8.9 y-4.8..3.2; north porte cochere x-5.4..1.4
y10.3..15.9. All four text elements map onto footprint protrusions.
Heights: main eave 7.6m, hip top 9.7m, chimney tile caps 11.2m by photo
proportion (2.5 stories); Overture ML height 6.19m rejected as too low.
Fenestration counts estimated where conifers obscure (flagged in review)."""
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
 {'gersId':'b4a0aa36-44a2-448d-9e21-c104dec297c3','version':3,
  'outline':[[-113.9953486,46.8607519],[-113.9954155,46.8607516],[-113.9954149,46.8606801],[-113.9953472,46.8606804],[-113.9953467,46.8606222],[-113.995129,46.8606232],[-113.9951291,46.8606372],[-113.9950465,46.8606375],[-113.9950463,46.8606679],[-113.9950475,46.86075],[-113.9951425,46.8607496],[-113.9951431,46.8608137],[-113.995211,46.8608134],[-113.9952123,46.8608363],[-113.9952115,46.8608669],[-113.9953004,46.8608665],[-113.9953002,46.8608361],[-113.9953,46.860817],[-113.9953491,46.8608168],[-113.9953486,46.8607519]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "83001073", "b4a0aa36-44a2-448d-9e21-c104dec297c3"
EAVE, TOP = 7.6, 9.7
def build():
    pts, b = footprint(GERS); B = Builder(pts); g = B.g
    def rect_block(x0, x1, y0, y1, eave, top, inset, over=0.85):
        faces = {"south": ([x0,y0],[x1,y0]), "east": ([x1,y0],[x1,y1]),
                 "north": ([x1,y1],[x0,y1]), "west": ([x0,y1],[x0,y0])}
        for seg in faces.values():
            B.wall(seg[0], seg[1], eave, "wall", 0, 0)
            B.strip(seg[0], seg[1], 0, 0.85, "trim", 0.07)        # granite ashlar base
            B.strip(seg[0], seg[1], 0.85, 1.02, "trim", 0.13)     # granite cap
            B.strip(seg[0], seg[1], 4.62, 4.82, "trim", 0.1)      # granite string course
            B.strip(seg[0], seg[1], eave-0.42, eave, "trim", 0.16)  # frieze
            n, L = B.outward(seg[0], seg[1])
            cnt = max(3, int(L/0.85))
            for i in range(cnt):  # bracketed wood eaves
                t = (i+0.5)/cnt
                p = [seg[0][0]+(seg[1][0]-seg[0][0])*t, seg[0][1]+(seg[1][1]-seg[0][1])*t]
                g.box("wall", [p[0]+n[0]*0.4, eave-0.24, -(p[1]+n[1]*0.4)],
                      [0.15, 0.36, 0.68] if abs(n[1]) > 0.5 else [0.68, 0.36, 0.15])
        B.hip(x0, x1, y0, y1, eave, top, inset, mat="roof", over=over)
        return faces
    main = rect_block(-8.9, 6.7, -11.2, 10.3, EAVE, TOP, 4.6)
    wing = rect_block(6.7, 14.0, -9.5, 3.0, 6.5, 8.3, 3.4, over=0.7)
    def win(seg, t, w=1.15, h0=1.55, h1=3.6, stained=False):
        # casement w/ awning transom; some leaded stained panels (accent + trim lattice)
        B.rect(seg[0], seg[1], t, w, h0, h1, mullions=1)
        B.rect(seg[0], seg[1], t, w, h1+0.06, h1+0.5, mullions=1)
        if stained:
            B.rect(seg[0], seg[1], t, w*0.7, h0+0.5, h1-0.4, mat="trim", trim=False, mullions=2)
    def upper(seg, t, w=1.1):
        B.rect(seg[0], seg[1], t, w, 4.95, 6.95, mullions=1)
        B.rect(seg[0], seg[1], t, w, 7.0, 7.32, mullions=1)
    # south facade (photo right): regular bays main + wing
    s = main["south"]
    for x in (-6.8, -3.9, -1.0, 1.9, 4.8):
        t = (x+8.9)/15.6; win(s, t, stained=(x == -1.0)); upper(s, t)
    ws = wing["south"]
    for x in (8.6, 11.2, 13.0):
        t = (x-6.7)/7.3; win(ws, t); upper(ws, t)
    # west front: entry porch centre (terrace below), bays north/south of it
    w = main["west"]  # segment north->south, t from north
    for y in (8.2, 5.6, -6.4, -9.2):
        t = (10.3-y)/21.5; win(w, t, stained=(y == 5.6)); upper(w, t)
    for y in (8.2, -6.4): upper(w, (10.3-y)/21.5)
    B.door(w[0], w[1], (10.3+0.8)/21.5, w=1.6, h0=1.0, h1=3.5, double=True, transom=True)
    upper(w, (10.3+0.8)/21.5, w=1.3)
    # north facade + east wing east/north, rear windows
    n = main["north"]
    for x in (-6.5, 3.8, 5.6):
        t = (6.7-x)/15.6; win(n, t); upper(n, t)
    we = wing["east"]
    for y in (-7.5, -4.5, -1.5, 1.5):
        t = (y+9.5)/12.5; win(we, t); upper(we, t)
    wn = wing["north"]
    for x in (8.8, 11.8):
        t = (14.0-x)/7.3; win(wn, t); upper(wn, t)
    # dormers in low hip (2.5th story): south + west, tile hip caps
    def dormer(x, y, facing):
        if facing == 'south':
            B.box("wall", x-0.75, x+0.75, y, y+1.1, 7.9, 9.15)
            seg = ([x-0.75, y], [x+0.75, y]); B.rect(seg[0], seg[1], 0.5, 0.95, 8.15, 9.0, mullions=1)
            B.hip(x-0.75, x+0.75, y, y+1.1, 9.15, 9.75, 0.75, mat="roof", over=0.3)
        else:
            B.box("wall", x, x+1.1, y-0.75, y+0.75, 7.9, 9.15)
            seg = ([x, y+0.75], [x, y-0.75]); B.rect(seg[0], seg[1], 0.5, 0.95, 8.15, 9.0, mullions=1)
            B.hip(x, x+1.1, y-0.75, y+0.75, 9.15, 9.75, 0.55, mat="roof", over=0.3)
    dormer(-3.9, -10.15, 'south'); dormer(1.9, -10.15, 'south')
    dormer(-7.85, 5.6, 'west'); dormer(-7.85, -6.4, 'west')
    # chimneys: tall brick stacks w/ terra-cotta tile hip caps, wide overhangs
    def chimney(x, y, top=11.2):
        B.box("wall", x-0.55, x+0.55, y-0.55, y+0.55, 7.8, top-0.55)
        B.box("trim", x-0.68, x+0.68, y-0.68, y+0.68, top-0.72, top-0.55)
        B.hip(x-0.55, x+0.55, y-0.55, y+0.55, top-0.55, top, 0.55, mat="roof", over=0.42)
    chimney(-4.2, 6.5); chimney(2.2, -1.5); chimney(10.2, -3.2, top=10.4)
    # --- west entry porch + sun deck above, sun-porch terrace (no roof)
    # terrace platform over footprint protrusion
    B.box("trim", -14.1, -8.9, -4.8, 3.2, 0, 0.95)
    B.box("trim", -14.02, -8.98, -4.72, 3.12, 0.95, 1.03)
    # entry porch: paired square squat columns w/ granite capitals, flat deck roof
    for yy in (-2.6, 1.0):
        for xx in (-13.55, -12.85):
            B.column(xx, yy, 1.03, 3.85, r=0.24, mat="wall", square=True)
            B.box("trim", xx-0.34, xx+0.34, yy-0.34, yy+0.34, 3.62, 3.85)
            B.box("trim", xx-0.32, xx+0.32, yy-0.32, yy+0.32, 1.03, 1.28)
    B.box("roof", -14.25, -8.85, -3.35, 1.75, 3.85, 4.12)   # porch roof / sun deck
    # sun-deck balustrade
    for seg in [([-14.2,-3.3],[-14.2,1.7]), ([-14.2,1.7],[-8.95,1.7]), ([-14.2,-3.3],[-8.95,-3.3])]:
        B.strip(seg[0], seg[1], 4.92, 5.04, "trim", 0)
        nn, L = B.outward(seg[0], seg[1]); cnt = max(2, int(L/0.55))
        for i in range(cnt+1):
            t = i/cnt
            p = [seg[0][0]+(seg[1][0]-seg[0][0])*t, seg[0][1]+(seg[1][1]-seg[0][1])*t]
            g.box("trim", [p[0], 4.52, -p[1]], [0.16, 0.8, 0.16])
    # terrace steps west + low parapet on sun-porch (roofless) portions
    seg = ([-14.1, 3.2], [-14.1, -4.8])
    B.steps(seg[0], seg[1], 0.5, w=2.6, top=0.95, n=4)
    B.box("wall", -14.1, -13.82, 1.85, 3.2, 0.95, 1.75)
    B.box("wall", -14.1, -13.82, -4.8, -3.45, 0.95, 1.75)
    # --- north porte cochere: open canopy on paired square columns, tile hip roof
    for xx in (-5.05, 1.05):
        for yy in (15.35, 13.2):
            B.column(xx, yy, 0, 3.7, r=0.26, mat="wall", square=True)
            B.box("trim", xx-0.37, xx+0.37, yy-0.37, yy+0.37, 3.45, 3.7)
            B.box("trim", xx-0.35, xx+0.35, yy-0.35, yy+0.35, 0, 0.6)
    B.box("trim", -5.75, 1.75, 10.2, 15.95, 3.7, 3.95)      # entablature
    B.hip(-5.4, 1.4, 10.3, 15.9, 3.95, 5.65, 2.4, mat="roof", over=0.45)
    B.door(n[0], n[1], (6.7+2.0)/15.6, w=1.4, h0=0.4, h1=3.3, double=True, transom=False)
    return B
if __name__ == "__main__":
    B = build()
    write_model(REF, "Keith, John M., House", GERS, B,
      [0.42,0.25,0.19,1],[0.58,0.36,0.25,1],[0.20,0.24,0.28,1], EAVE, 11.2,
      "Manual bespoke from S7+Photos p.1 viewed. Brown-rust high-fired brick 2.5-story main block + east kitchen wing on OSM footprint decomposition, low hip terra-cotta tile roofs wide bracketed eaves, granite base/string course/sills, tile-capped chimneys to 11.2m, west entry porch paired square columns + sun deck + roofless sun-porch terrace, north porte cochere. Eave 7.6m; Overture ML 6.19m rejected. No generator, no photo textures.",
      texture="brick")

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
        _repo / "models/montana/by-gers/b4a0aa36-44a2-448d-9e21-c104dec297c3/model.gltf",
        _here.parent / "models-by-gers/b4a0aa36-44a2-448d-9e21-c104dec297c3.gltf",
        _repo / "public/models/montana/83001073.gltf",
        _here / "model.gltf",
        _here / "83001073.gltf",
        _here / "b4a0aa36-44a2-448d-9e21-c104dec297c3.gltf",
    ]
    _existing = [p for p in _cands if p.exists() and p.name != "candidate.gltf"]
    if not _existing:
        raise RuntimeError("county-package candidate: 83001073 wrote no model to any known legacy path: "
                           + ", ".join(str(p) for p in _cands))
    _src = max(_existing, key=lambda p: p.stat().st_mtime)
    if _time.time() - _src.stat().st_mtime > 3600:
        raise RuntimeError(f"county-package candidate: 83001073 freshest legacy model is stale "
                           f"({(_time.time()-_src.stat().st_mtime)/60:.0f} min old): {_src}")
    _sh.copyfile(_src, _here / "candidate.gltf")
    print("candidate.gltf <-", _src)
_county_package_candidate()
