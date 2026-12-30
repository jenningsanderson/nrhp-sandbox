#!/usr/bin/env python3
"""MANUAL bespoke model: Finney House (02000104), Nevada City.

Sculpted from nomination Section 7 (.cache-nrhp-text/02000104.txt) and
Photos PDF pp.1,3,5,7 viewed from cache (SE elevation, original cabin
+ root cellar SE, main residence NW, rear NE), NOT the generic
generator. No photo textures. Outbuildings (summer kitchen, cabins,
sheds, privy, pp.9+) are separate resources and are NOT modeled.
Evidence: main house three masses in line front-to-rear: (1) front
one-and-a-half-story gable-roofed hewn-log portion (1864), dovetail
notched corners, logs chinked with mortar rising about two feet above
first-floor ceiling, fairly steep wood-shingle roof, decorative
vergeboards on gable eaves, simple shed porch with 4x4 posts and
square-baluster rail spanning the front, central doorway flanked by
two 6-over-6 windows, window centered above porch, front only clad
with beveled siding over logs below porch and in gable above;
(2) center one-story original 1863 cabin roughly 16x18ft, hewn logs
dovetail notching, low-pitched board roof (second slightly steeper
board roof added over), chimney in photos; (3) rear stone root cellar
about 11x12ft, one story, low-pitched board roof covered with metal.
FOOTPRINT MISMATCH FLAGGED (major): Overture/Microsoft-ML polygon is a
6.78x9.24m rotated rectangle, too short for the three documented
masses in line (~13.3m). Model roots the front mass on the footprint
(SW end, local u=-4.62) at documented widths and builds center cabin
and stone cellar proud beyond the NE footprint edge; do not treat the
ML polygon as the full plan. Local frame: u toward rear NE (bearing
38deg, footprint long axis), v toward NW. Heights: front eave 3.45m,
ridge 6.0m (photo proportion; manifest 6.68m generic, ML 5.26m low),
center eave 2.55m ridge 3.65m, cellar 2.35m eave / 3.0m ridge, by text
dimensions + photo proportion.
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
from manual_common import Builder, footprint, P
import footprints
FOOTPRINTS=[
 {'gersId':'b40f7f62-438e-48f5-8640-9b62a5719dbb','version':4,
  'outline':[[-111.9690723,45.30772],[-111.9690037,45.3076826],[-111.968931,45.3077485],[-111.9689996,45.3077859],[-111.9690723,45.30772]]},
]
footprints.use(FOOTPRINTS)
from manual_lib import write_model

REF, GERS = "02000104", "b40f7f62-438e-48f5-8640-9b62a5719dbb"
U = (0.616, 0.788); V = (-0.788, 0.616)   # u rear NE, v NW
def T(u, v): return [u * U[0] + v * V[0], u * U[1] + v * V[1]]
YAW = math.atan2(-U[1], U[0])
# masses along u: front / center cabin / stone cellar
FRONT = (-4.62, 0.35, -3.25, 3.25, 3.45, 6.00)    # u0,u1,v0,v1,eave,ridge
CENTER = (0.35, 5.23, -2.75, 2.75, 2.55, 3.65)    # 16ft deep x 18ft wide
CELLAR = (5.23, 8.58, -1.83, 1.83, 2.35, 3.00)    # 11ft deep x 12ft wide

def build():
    pts, _ = footprint(GERS)
    B = Builder(pts); g = B.g
    def seg(u0, v0, u1, v1): return T(u0, v0), T(u1, v1)
    def quad(mat, a, b, c, d):
        g.quad(mat, P(T(a[0], a[1]), a[2]), P(T(b[0], b[1]), b[2]),
               P(T(c[0], c[1]), c[2]), P(T(d[0], d[1]), d[2]), u=4, v=2)
    def box(mat, uc, vc, du, dv, h0, h1):
        c = T(uc, vc)
        g.box(mat, [c[0], (h0 + h1) / 2, -c[1]], [du, h1 - h0, dv], yaw=YAW)
    def mass(m, wall_mat="wall", log_ends=True, ov=0.38):
        u0, u1, v0, v1, eave, ridge = m
        ctr = T((u0 + u1) / 2, (v0 + v1) / 2)
        es = {"front": seg(u0, v1, u0, v0), "se": seg(u0, v0, u1, v0),
              "rear": seg(u1, v0, u1, v1), "nw": seg(u1, v1, u0, v1)}
        for a, b in es.values():
            B.wall(a, b, eave, wall_mat, 0.0, 0.0, ref=ctr)
            B.strip(a, b, 0.0, 0.32, "roof", 0.05, ref=ctr)  # stone foundation
        if log_ends:  # dovetail-notched corner log ends (protruding stubs)
            for cu in (u0, u1):
                for cv in (v0, v1):
                    for i in range(int(eave / 0.42)):
                        h = 0.25 + i * 0.42
                        box(wall_mat, cu, cv, 0.34, 0.34, h, h + 0.20)
        # gable roof, ridge along u, overhangs; gable triangles at ends
        vc = (v0 + v1) / 2
        quad("roof", (u0 - ov, v0 - ov, eave), (u1 + ov, v0 - ov, eave),
             (u1 + ov, vc, ridge), (u0 - ov, vc, ridge))
        quad("roof", (u1 + ov, v1 + ov, eave), (u0 - ov, v1 + ov, eave),
             (u0 - ov, vc, ridge), (u1 + ov, vc, ridge))
        for cu in (u0, u1):
            g.triangle(wall_mat, P(T(cu, v0), eave), P(T(cu, v1), eave),
                       P(T(cu, vc), ridge))
        return es, ctr

    # ---------- front 1.5-story log mass ----------
    es, ctr = mass(FRONT)
    u0, u1, v0, v1, eave, ridge = FRONT
    # beveled siding on front only: pale panel below porch + gable above
    a, b = es["front"]  # NW -> SE along front face
    B.rect(a, b, 0.5, v1 - v0 - 0.15, 0.05, eave - 0.05, "trim", 0.045, ref=ctr)
    g.triangle("trim", P(T(u0 - 0.06, v0 + 0.08), eave), P(T(u0 - 0.06, v1 - 0.08), eave),
               P(T(u0 - 0.06, 0), ridge - 0.08))
    # decorative vergeboards along front gable eaves
    for s in (-1, 1):
        quad("trim", (u0 - 0.44, s * (abs(v0) + 0.40), eave - 0.22),
             (u0 - 0.44, 0, ridge - 0.22), (u0 - 0.44, 0, ridge + 0.02),
             (u0 - 0.44, s * (abs(v0) + 0.40), eave + 0.02))
    # central doorway flanked by two 6/6 windows; window above porch
    B.door(a, b, 0.5, w=0.98, h0=0.18, h1=2.32, ref=ctr)
    for t in (0.20, 0.80):
        B.window(a, b, t, 0.92, 0.95, 2.25, ref=ctr, mullions=1)
        B.rect(a, b, t, 0.92, 1.57, 1.64, "trim", 0.10, ref=ctr)
    B.window(a, b, 0.5, 0.92, 3.70, 4.95, ref=ctr, mullions=1)  # above porch, in gable
    # shed porch spanning front: deck, 4x4 posts, baluster rail, shed roof
    box("roof", u0 - 0.72, 0, 1.45, v1 - v0 + 0.3, 0.02, 0.20)
    for v in (v0 + 0.25, -1.1, 1.1, v1 - 0.25):
        box("trim", u0 - 1.36, v, 0.14, 0.14, 0.20, 2.72)
    for v0r, v1r in [(v0 + 0.25, -0.62), (0.62, v1 - 0.25)]:  # rails, center opening
        ra, rb = seg(u0 - 1.36, v1r, u0 - 1.36, v0r)
        B.strip(ra, rb, 0.98, 1.08, "trim", 0.0, ref=ctr)
        nbal = int((v1r - v0r) / 0.22)
        for i in range(nbal + 1):
            v = v0r + i * (v1r - v0r) / max(nbal, 1)
            box("trim", u0 - 1.36, v, 0.045, 0.045, 0.20, 0.98)
    quad("roof", (u0 + 0.05, v0 - 0.35, 3.18), (u0 + 0.05, v1 + 0.35, 3.18),
         (u0 - 1.68, v1 + 0.35, 2.76), (u0 - 1.68, v0 - 0.35, 2.76))
    B.steps(a, b, 0.5, w=1.5, top=0.20, nsteps=2, ref=ctr)
    # side windows: SE one (photo p.1), NW one small (photo p.5)
    a, b = es["se"]
    B.window(a, b, 0.55, 0.92, 1.0, 2.3, ref=ctr, mullions=1)
    a, b = es["nw"]
    B.window(a, b, 0.45, 0.78, 1.25, 2.3, ref=ctr, mullions=1)
    # chimney near ridge toward rear of front mass (photo p.1)
    box("roof", u1 - 0.85, 0, 0.62, 0.62, ridge - 1.3, ridge + 0.75)
    box("trim", u1 - 0.85, 0, 0.78, 0.78, ridge + 0.62, ridge + 0.78)

    # ---------- center original cabin (1863) ----------
    es, ctr = mass(CENTER, ov=0.30)
    a, b = es["se"]  # small window SE (photo p.3)
    B.window(a, b, 0.38, 0.72, 1.05, 1.95, ref=ctr, mullions=1)
    a, b = es["nw"]
    B.window(a, b, 0.55, 0.72, 1.05, 1.95, ref=ctr, mullions=1)
    # board-roof purlin ends under eaves (three log purlins, text)
    for v in (-1.7, 0.0, 1.7):
        box("wall", CENTER[1] + 0.18, v, 0.55, 0.16, CENTER[4] + 0.12, CENTER[4] + 0.30)
    # chimney (photo p.3, tall stack on center cabin)
    box("roof", CENTER[0] + 1.35, 0.4, 0.58, 0.58, CENTER[5] - 0.7, CENTER[5] + 1.35)
    box("trim", CENTER[0] + 1.35, 0.4, 0.74, 0.74, CENTER[5] + 1.22, CENTER[5] + 1.38)

    # ---------- rear stone root cellar ----------
    es, ctr = mass(CELLAR, wall_mat="roof", log_ends=False, ov=0.22)
    a, b = es["rear"]  # boarded opening in rear stone wall (photo p.7)
    B.rect(a, b, 0.5, 1.05, 0.25, 1.85, "accent", 0.06, ref=ctr)
    B.rect(a, b, 0.5, 1.2, 1.85, 2.0, "trim", 0.07, ref=ctr)
    a, b = es["se"]
    B.window(a, b, 0.5, 0.62, 1.15, 1.85, ref=ctr)
    return B

def main():
    B = build()
    write_model(REF, "Finney House", GERS, B,
                [0.50, 0.38, 0.27, 1],   # hewn log walls
                [0.45, 0.43, 0.40, 1],   # weathered shingle/board/metal + stone
                [0.14, 0.16, 0.18, 1],   # dark glass / boarded opening
                FRONT[4], FRONT[5],
                "Manual model from nomination Section 7 + Photos PDF pp.1,3,5,7; "
                "three masses (front 1.5-story log, center 1863 cabin 16x18ft, "
                "rear stone root cellar 11x12ft), ridge 6.0m by photo proportion. FOOTPRINT "
                "MISMATCH (major): ML polygon 6.78x9.24m too short for three "
                "masses; center+cellar built proud beyond NE edge. Outbuildings "
                "excluded. No generic generator, no photo textures.",
                texture="clapboard")

if __name__ == "__main__":
    main()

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
        _repo / "models/montana/by-gers/b40f7f62-438e-48f5-8640-9b62a5719dbb/model.gltf",
        _here.parent / "models-by-gers/b40f7f62-438e-48f5-8640-9b62a5719dbb.gltf",
        _repo / "public/models/montana/02000104.gltf",
        _here / "model.gltf",
        _here / "02000104.gltf",
        _here / "b40f7f62-438e-48f5-8640-9b62a5719dbb.gltf",
    ]
    _existing = [p for p in _cands if p.exists() and p.name != "candidate.gltf"]
    if not _existing:
        raise RuntimeError("county-package candidate: 02000104 wrote no model to any known legacy path: "
                           + ", ".join(str(p) for p in _cands))
    _src = max(_existing, key=lambda p: p.stat().st_mtime)
    if _time.time() - _src.stat().st_mtime > 3600:
        raise RuntimeError(f"county-package candidate: 02000104 freshest legacy model is stale "
                           f"({(_time.time()-_src.stat().st_mtime)/60:.0f} min old): {_src}")
    _sh.copyfile(_src, _here / "candidate.gltf")
    print("candidate.gltf <-", _src)
_county_package_candidate()
