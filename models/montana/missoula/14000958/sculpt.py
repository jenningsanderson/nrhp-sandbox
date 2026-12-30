#!/usr/bin/env python3
"""MANUAL bespoke: Double Arrow Lodge (14000958), 1929-30, Rustic log lodge.
TEXT-ONLY: Photos PDF is the NPS not-digitized placeholder (viewed p.1);
sculpted from Section 7 text + photo-log captions only, labeled as such.
Evidence: T-shaped, orients east-west, central projections N and S,
intersecting metal-sheathed gable roofs, saddle-notched log walls (logs
extend 1ft past corners), rubblestone/cobblestone central chimney on south
gable flanked by 6/6 windows, east wing 1.5 stories with 3 gable dormers
each slope, clapboard dormer walls, 1989 open porch shielding east-wing
entry/windows, east gable casement + two 6/6 ground windows, north central
projection with extended-roof second-floor balcony on log posts/brackets,
log railing, 15-lite double doors ground floor flanked by paired fixed
windows, ribbon 4 fixed west side / 3 east side of projection, west wing
dining ribbon-of-5 + bar 3 openings on north, 2012 open patio west end
(metal gable on log posts, low log half-wall), 2002 N-S addition on south
of west wing (log, metal roof, purlins, east open porch on log posts with
vertical log railing, canted wall at facade, freezer shelter, AC in south
gable), log purlins at every gable end, boxed rafter tails.
FOOTPRINT: ML polygon is rectilinear in a frame rotated 26.5deg (long axis
ENE-WSW, facade SSE = nomination 'south'): main bar u[-23.5,23.5],
west wing v[-2.7,7.6], east wing v[-2.3,11.0], north projection
u[-0.3,11.4] v[11,18], south addition u[-12.5,3.3] v[-20.1,-2.5].
Model follows that decomposition. Heights: Overture 4.38m taken as wing
eave; central ridge 8.6, chimney 9.18 (manifest total). No dimensions in
nomination text; wing split at u=11.4 (central block east face) inferred.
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
 {'gersId':'36302336-6b7f-472b-935a-951957dd48a3','version':4,
  'outline':[[-113.4576474,47.1513512],[-113.4574602,47.1514151],[-113.457566,47.1515585],[-113.4573269,47.1516401],[-113.4574065,47.1517479],[-113.4575479,47.1516996],[-113.4575894,47.1517559],[-113.4577278,47.1517086],[-113.4576659,47.1516247],[-113.457941,47.1515308],[-113.4578797,47.1514477],[-113.4577511,47.1514916],[-113.4576474,47.1513512]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "14000958", "36302336-6b7f-472b-935a-951957dd48a3"
A = math.radians(26.5); EU = (math.cos(A), math.sin(A)); EV = (-math.sin(A), math.cos(A))
def T(u, v): return [u*EU[0]+v*EV[0], u*EU[1]+v*EV[1]]
def S(u0, v0, u1, v1): return T(u0, v0), T(u1, v1)

def build():
    pts, b = footprint(GERS); B = Builder(pts); g = B.g
    def box(mat, u0, u1, v0, v1, h0, h1):
        c = T((u0+u1)/2, (v0+v1)/2)
        g.box(mat, [c[0], (h0+h1)/2, -c[1]], [u1-u0, h1-h0, v1-v0], yaw=-A)
    def gable(u0, u1, v0, v1, eave, top, axis, over=0.45):
        if axis == "u":  # ridge along u, gables at u ends
            vm = (v0+v1)/2
            B.roof_quad("roof", (T(u0-over, v0-over), eave), (T(u1+over, v0-over), eave),
                        (T(u1+over, vm), top), (T(u0-over, vm), top))
            B.roof_quad("roof", (T(u1+over, v1+over), eave), (T(u0-over, v1+over), eave),
                        (T(u0-over, vm), top), (T(u1+over, vm), top))
            for u in (u0, u1):
                g.triangle("wall", P(T(u, v0), eave), P(T(u, v1), eave), P(T(u, vm), top))
        else:  # ridge along v, gables at v ends
            um = (u0+u1)/2
            B.roof_quad("roof", (T(u1+over, v0-over), eave), (T(u1+over, v1+over), eave),
                        (T(um, v1+over), top), (T(um, v0-over), top))
            B.roof_quad("roof", (T(u0-over, v1+over), eave), (T(u0-over, v0-over), eave),
                        (T(um, v0-over), top), (T(um, v1+over), top))
            for v in (v0, v1):
                g.triangle("wall", P(T(u0, v), eave), P(T(u1, v), eave), P(T(um, v), top))
    def volume(u0, u1, v0, v1, eave, top, axis):
        for seg in [S(u0, v0, u1, v0), S(u1, v0, u1, v1), S(u1, v1, u0, v1), S(u0, v1, u0, v0)]:
            B.wall(seg[0], seg[1], eave, "wall", 0, 0)
            B.strip(seg[0], seg[1], 0, 0.45, "roof", 0.07)  # rubblestone/concrete base
        gable(u0, u1, v0, v1, eave, top, axis)
    def log_ends(u, v, h1, du, dv):
        # saddle-notch log ends protruding past corner, alternating
        h = 0.35
        while h < h1:
            box("wall", u-0.16, u+0.16+ (0.3 if du > 0 else 0), v-0.16, v+0.16, h, h+0.24)
            box("wall", u-0.16, u+0.16, v-0.16-(0.3 if dv < 0 else 0), v+0.16+(0.3 if dv > 0 else 0), h+0.24, h+0.46)
            h += 0.48
    def purlins_v(u0, u1, v, eave, top, sign):
        um = (u0+u1)/2
        for fu in (0.25, 0.5, 0.75):
            u = u0 + (u1-u0)*fu
            h = eave + (top-eave)*(1-abs(fu-0.5)*2) - 0.35
            box("wall", u-0.11, u+0.11, min(v, v+sign*0.85), max(v, v+sign*0.85), h, h+0.22)
    def win(seg, t, w=0.95, h0=1.15, h1=2.75, mull=1):
        B.rect(seg[0], seg[1], t, w, h0, h1, mat="accent", trim=True, mullions=mull)
    def at(seg_u0, seg_u1, u): return (u-seg_u0)/(seg_u1-seg_u0)

    # --- volumes (footprint decomposition) ---
    volume(-19.5, -0.3, -2.7, 7.6, 3.6, 6.3, "u")        # west wing enclosed
    volume(11.4, 23.5, -2.3, 11.0, 4.4, 7.5, "u")        # east wing exposed
    volume(-0.3, 11.4, -2.5, 18.0, 4.6, 8.6, "v")        # central N-S block
    volume(-12.5, 3.3, -20.1, -2.5, 3.6, 6.6, "v")       # 2002 south addition/ell
    # west patio (2012): open, roof continues west wing gable, log posts, half-wall
    gable(-23.5, -19.5, -2.7, 7.6, 3.6, 6.3, "u")
    for u, v in [(-23.3, -2.5), (-23.3, 7.4), (-23.3, 2.45), (-19.7, -2.5), (-19.7, 7.4)]:
        c = T(u, v); B.column(c[0], c[1], 0, 3.6, r=0.16, mat="wall")
    for seg in [S(-23.5, -2.7, -19.5, -2.7), S(-23.5, 7.6, -19.5, 7.6), S(-23.5, -2.7, -23.5, 7.6)]:
        B.wall(seg[0], seg[1], 1.05, "wall", 0, 0)       # low log half-wall
        B.strip(seg[0], seg[1], 1.05, 1.2, "wall", 0.09)
    # door from bar to patio on west wall of enclosed wing
    seg = S(-19.5, -2.7, -19.5, 7.6); B.door(seg[0], seg[1], 0.5, w=1.0, h0=0.1, h1=2.4, transom=False)
    for (u, v, du, dv) in [(23.5, -2.3, 1, -1), (23.5, 11.0, 1, 1), (-0.3, 18.0, -1, 1),
                           (11.4, 18.0, 1, 1), (-12.5, -20.1, -1, -1), (3.3, -20.1, 1, -1)]:
        log_ends(u, v, 3.5, du, dv)
    purlins_v(-0.3, 11.4, -2.5, 4.6, 8.6, -1)
    purlins_v(-0.3, 11.4, 18.0, 4.6, 8.6, 1)
    purlins_v(-12.5, 3.3, -20.1, 3.6, 6.6, -1)

    # --- central south gable: cobblestone chimney + flanking 6/6 ---
    box("accent", 4.15, 6.95, -3.5, -2.45, 0, 9.18)    # chimney breast
    box("roof", 4.2, 6.9, -3.55, -2.4, 8.95, 9.18)      # cap
    for i in range(9):                                    # cobble bumps on face
        for j in range(4):
            u = 4.5 + j*0.62 + (0.3 if i % 2 else 0); h = 0.6 + i*0.95
            box("roof" if (i+j) % 3 else "accent", u-0.18, u+0.18, -3.6, -3.5, h, h+0.5)
    seg = S(-0.3, -2.5, 11.4, -2.5)
    win(seg, at(-0.3, 11.4, 2.2)); win(seg, at(-0.3, 11.4, 8.9))

    # --- east wing south: entry, casements, paired 6/6, 1989 porch, dormers ---
    seg = S(11.4, -2.3, 23.5, -2.3)
    B.door(seg[0], seg[1], at(11.4, 23.5, 12.6), w=1.05, h0=0.1, h1=2.5, transom=True)
    win(seg, at(11.4, 23.5, 15.2)); win(seg, at(11.4, 23.5, 17.4))
    win(seg, at(11.4, 23.5, 20.6)); win(seg, at(11.4, 23.5, 21.9))
    # porch: shed roof on log posts + partial log railing, u 11.8..19.2
    B.roof_quad("roof", (T(11.8, -4.6), 3.15), (T(19.2, -4.6), 3.15),
                (T(19.2, -2.3), 3.85), (T(11.8, -2.3), 3.85))
    for u in (12.0, 14.4, 16.8, 19.0):
        c = T(u, -4.45); B.column(c[0], c[1], 0, 3.15, r=0.14, mat="wall")
    segp = S(11.8, -4.45, 19.2, -4.45)
    B.strip(segp[0], segp[1], 0.95, 1.1, "wall", 0.05)
    B.strip(segp[0], segp[1], 0.45, 0.58, "wall", 0.05)
    def dormer(u, side):  # side -1 south slope, +1 north slope of east wing
        vface = -1.55 if side < 0 else 10.25
        vback = 1.6 if side < 0 else 7.1
        segd = S(u-0.75, vface, u+0.75, vface)
        B.wall(segd[0], segd[1], 6.05, "trim", 4.35, 0)  # clapboard dormer face (pale)
        B.rect(segd[0], segd[1], 0.5, 0.85, 4.75, 5.9, mat="accent", trim=True, mullions=1)
        for uu in (u-0.75, u+0.75):  # cheeks
            segc = S(uu, vface, uu, vback); B.wall(segc[0], segc[1], 6.05, "trim", 4.6, 0)
        gable(u-0.85, u+0.85, min(vface, vback), max(vface, vback), 6.05, 6.75, "v", over=0.12)
    for u in (14.2, 17.45, 20.7):
        dormer(u, -1); dormer(u, 1)
    # east gable end
    seg = S(23.5, -2.3, 23.5, 11.0)
    win(seg, at(-2.3, 11.0, 2.2)); win(seg, at(-2.3, 11.0, 6.5))
    win(seg, 0.5, w=0.85, h0=5.2, h1=6.6)
    # east wing north: paired 6/6 bracket central casement
    seg = S(23.5, 11.0, 11.4, 11.0)
    for u in (14.6, 15.9, 17.45, 19.0, 20.3):
        win(seg, at(23.5, 11.4, u))

    # --- north central projection: balcony, doors, ribbons ---
    seg = S(11.4, 18.0, -0.3, 18.0)
    B.door(seg[0], seg[1], 0.5, w=1.9, h0=0.1, h1=2.6, double=True, transom=False)  # 15-lite double
    win(seg, at(11.4, -0.3, 2.4), w=1.7, h0=1.0, h1=2.7, mull=2)
    win(seg, at(11.4, -0.3, 8.7), w=1.7, h0=1.0, h1=2.7, mull=2)
    B.door(seg[0], seg[1], 0.5, w=1.05, h0=3.55, h1=5.75, transom=False)            # balcony door
    win(seg, at(11.4, -0.3, 2.6), w=1.1, h0=3.9, h1=5.6)
    win(seg, at(11.4, -0.3, 8.5), w=1.1, h0=3.9, h1=5.6)
    box("wall", -0.3, 11.4, 18.0, 19.35, 3.35, 3.55)    # balcony deck
    for u in (0.2, 3.8, 7.3, 10.9):
        c = T(u, 19.15); B.column(c[0], c[1], 0, 3.35, r=0.15, mat="wall")
        box("wall", u-0.09, u+0.09, 18.55, 19.3, 2.75, 2.95)  # bracket
    segb = S(-0.3, 19.3, 11.4, 19.3)
    B.strip(segb[0], segb[1], 4.35, 4.52, "wall", 0.04)
    B.strip(segb[0], segb[1], 3.85, 3.98, "wall", 0.04)
    for i in range(22):                                   # log balusters
        u = 0.1 + i*0.52; box("wall", u, u+0.11, 19.22, 19.34, 3.55, 4.4)
    box("wall", 4.9, 6.2, 19.2, 19.36, 3.7, 4.3)         # brand panel (brand itself omitted)
    # side ribbons of projection
    segw = S(-0.3, 18.0, -0.3, 11.0)
    for v in (12.2, 13.9, 15.6, 17.2):
        win(segw, at(18.0, 11.0, v), w=1.25, h0=1.1, h1=2.8, mull=0)
    sege = S(11.4, 11.0, 11.4, 18.0)
    for v in (12.6, 14.6, 16.6):
        win(sege, at(11.0, 18.0, v), w=1.25, h0=1.1, h1=2.8, mull=0)

    # --- west wing north: dining ribbon of 5 + bar 3 ---
    seg = S(-0.3, 7.6, -19.5, 7.6)
    for u in (-2.2, -3.9, -5.6, -7.3, -9.0):
        win(seg, at(-0.3, -19.5, u), w=1.15, h0=1.05, h1=2.75, mull=1)
    win(seg, at(-0.3, -19.5, -13.2), w=1.0, h0=1.05, h1=2.75, mull=2)
    win(seg, at(-0.3, -19.5, -15.0), w=1.15, h0=1.05, h1=2.75, mull=0)
    win(seg, at(-0.3, -19.5, -11.4), w=1.15, h0=1.05, h1=2.75, mull=0)
    # west wing south exposed west of addition (inferred windows)
    seg = S(-19.5, -2.7, -12.5, -2.7)
    for u in (-17.8, -15.6, -13.6):
        win(seg, at(-19.5, -12.5, u))

    # --- 2002 addition: west face, south gable, east porch, freezer shelter ---
    seg = S(-12.5, -2.5, -12.5, -20.1)
    for v in (-6.0, -9.5, -16.5):
        win(seg, at(-2.5, -20.1, v), w=0.9, h0=1.2, h1=2.6)
    B.door(seg[0], seg[1], at(-2.5, -20.1, -13.2), w=1.0, h0=0.1, h1=2.45, transom=False)
    seg = S(-12.5, -20.1, 3.3, -20.1)
    win(seg, at(-12.5, 3.3, -7.5))
    box("trim", -5.3, -3.9, -20.45, -20.05, 4.15, 4.95)  # AC unit in south gable
    # freezer shelter on south of west face
    B.roof_quad("roof", (T(-14.3, -19.6), 2.5), (T(-12.5, -19.6), 2.5),
                (T(-12.5, -16.8), 3.0), (T(-14.3, -16.8), 3.0))
    for v in (-19.4, -17.0):
        c = T(-14.15, v); B.column(c[0], c[1], 0, 2.5, r=0.12, mat="wall")
    box("trim", -14.1, -12.7, -19.2, -17.2, 0.15, 1.75)  # freezers
    # east open porch of addition: extended roof, posts, vertical log railing
    B.roof_quad("roof", (T(3.3, -20.1), 3.6), (T(5.6, -20.1), 3.05),
                (T(5.6, -3.2), 3.05), (T(3.3, -3.2), 3.6))
    for v in (-19.6, -14.5, -9.5, -4.2):
        c = T(5.4, v); B.column(c[0], c[1], 0, 3.05, r=0.14, mat="wall")
    segr = S(5.4, -19.8, 5.4, -3.6)
    B.strip(segr[0], segr[1], 0.95, 1.1, "wall", 0.04)
    for i in range(28):
        v = -19.6 + i*0.58; box("wall", 5.32, 5.48, v, v+0.11, 0.1, 1.0)
    seg = S(3.3, -20.1, 3.3, -2.5)
    win(seg, at(-20.1, -2.5, -6.2), w=1.5, h0=1.15, h1=2.7, mull=2)   # paired nine-lite
    B.door(seg[0], seg[1], at(-20.1, -2.5, -8.6), w=1.0, h0=0.1, h1=2.45, transom=False)
    win(seg, at(-20.1, -2.5, -13.5)); win(seg, at(-20.1, -2.5, -17.0))
    return B

if __name__ == "__main__":
    B = build()
    write_model(REF, "Double Arrow Lodge", GERS, B,
      [0.54, 0.40, 0.27, 1], [0.30, 0.32, 0.31, 1], [0.23, 0.20, 0.18, 1], 4.4, 9.18,
      "Manual bespoke, TEXT-ONLY (Photos PDF = NPS not-digitized placeholder). "
      "S7: T-shaped log lodge, intersecting metal gables, cobblestone south chimney 9.18m, "
      "east-wing dormers 3+3, north balcony on log posts, west patio, 2002 south addition "
      "with east porch. Footprint ML polygon rectilinear at 26.5deg; decomposition followed. "
      "No generator, no photo textures.", texture="clapboard")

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
        _repo / "models/montana/by-gers/36302336-6b7f-472b-935a-951957dd48a3/model.gltf",
        _here.parent / "models-by-gers/36302336-6b7f-472b-935a-951957dd48a3.gltf",
        _repo / "public/models/montana/14000958.gltf",
        _here / "model.gltf",
        _here / "14000958.gltf",
        _here / "36302336-6b7f-472b-935a-951957dd48a3.gltf",
    ]
    _existing = [p for p in _cands if p.exists() and p.name != "candidate.gltf"]
    if not _existing:
        raise RuntimeError("county-package candidate: 14000958 wrote no model to any known legacy path: "
                           + ", ".join(str(p) for p in _cands))
    _src = max(_existing, key=lambda p: p.stat().st_mtime)
    if _time.time() - _src.stat().st_mtime > 3600:
        raise RuntimeError(f"county-package candidate: 14000958 freshest legacy model is stale "
                           f"({(_time.time()-_src.stat().st_mtime)/60:.0f} min old): {_src}")
    _sh.copyfile(_src, _here / "candidate.gltf")
    print("candidate.gltf <-", _src)
_county_package_candidate()
