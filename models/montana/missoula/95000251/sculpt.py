#!/usr/bin/env python3
"""MANUAL bespoke model: Thomas J. Christie House (95000251), Missoula.

Hand-sculpted from nomination Section 7 + continuation + Photos PDF
pp.1,3,5,7,9 viewed (cache-first, no NPS fetch), NOT the generic
generator. No photo textures.
Evidence: large 2.5-story irregular wood-frame simplified Queen Anne
(Free Classic), hip roof with lower cross gables enclosed with pent
roofs, asphalt shingles, enclosed eaves/simple cornice, full basement
stone foundation, narrow clapboard, board surrounds. North open porch
wraps west side, flat roof on three classical columns, entry offset
west of center, large two-light fixed windows flanking entry and
mirrored in 2nd story, half-story north gable ribbon of five vertical
lights + semicircular window above, shingle gable wall with vertical
boards. West: pair 1/1 1st, basement entry south, cutaway bay midway
between stories (two-light fixed flanked by 1/1), pair 1/1 + smaller
1/1 2nd, pair 1/1 in shingled gable. East: pair 1/1 north both
stories, rectangular bay with half-hipped roof south (two-light fixed
flanked by 1/1), single 1/1 over bay. South: partially enclosed porch
half-hipped over east 2/3, turned column SE, rear entry + small 1/1,
large fixed window west, two 1/1 2nd, pair 1/1 in shingled gable.
Frame: footprint rectangle x[-6.23,6.23] y[-7.68,7.68], north front;
main block inset for porches/bays inside that extent (FLAG: ML
rectangle simplifies irregular plan, porch/bay projections restored
inside it). Heights: stone foundation 0.75, eave 6.6 (Overture 6.47m
~eave), hip ridge 9.2, cross-gable peaks 8.7 by photo.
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
sys.path.insert(0, str((_REPO / 'pipeline')))
import build_nrhp_models as bm
import footprints
FOOTPRINTS=[
 {'gersId':'3e43d389-2377-46a3-be07-e3388fb2e916','version':2,
  'outline':[[-113.9921732,46.8589199],[-113.9923359,46.8589205],[-113.992337,46.8587821],[-113.9921743,46.8587815],[-113.9921732,46.8589199]]},
]
footprints.use(FOOTPRINTS)
from manual_lib import footprint, plain_texture, P
from manual_common import Builder

ROOT = _REPO
REF, GERS = "95000251", "3e43d389-2377-46a3-be07-e3388fb2e916"
EAVE, RIDGE = 6.6, 9.2
F1, F2 = (1.35, 3.35), (4.45, 6.25)  # window bands 1st/2nd

def build():
    pts, _ = footprint(GERS)
    B = Builder(pts); g = B.g
    def vol(x0, x1, y0, y1, h0, h1, mat="wall", top=False):
        ref = [(x0+x1)/2, (y0+y1)/2]
        for a, b in [([x0, y0], [x1, y0]), ([x1, y0], [x1, y1]),
                     ([x1, y1], [x0, y1]), ([x0, y1], [x0, y0])]:
            B.wall(a, b, h1, mat, h0, 0.0, ref)
        if top:
            g.quad(mat, P([x0, y0], h1), P([x1, y0], h1), P([x1, y1], h1),
                   P([x0, y1], h1), u=4, v=4)
        return ref
    def win_x(x, y, w, band, ref, mull=0):  # on N/S wall (wall runs x)
        B.window([x-3, y], [x+3, y], 0.5, w, band[0], band[1], mullions=mull, ref=ref)
    def win_y(x, y, w, band, ref, mull=0):  # on E/W wall
        B.window([x, y-3], [x, y+3], 0.5, w, band[0], band[1], mullions=mull, ref=ref)
    def rq(mat, a, b, c, d):
        g.quad(mat, P(a[:2], a[2]), P(b[:2], b[2]), P(c[:2], c[2]), P(d[:2], d[2]), u=4, v=2)
    def tri(mat, a, b, c):
        g.triangle(mat, P(a[:2], a[2]), P(b[:2], b[2]), P(c[:2], c[2]))

    # main block: stone foundation, clapboard above
    refM = vol(-4.4, 5.5, -6.0, 5.6, 0, 0.75, "roof")
    vol(-4.4, 5.5, -6.0, 5.6, 0.75, EAVE, "wall")
    # cornice band at eave
    for a, b in [([-4.4, 5.6], [5.5, 5.6]), ([5.5, 5.6], [5.5, -6.0]),
                 ([5.5, -6.0], [-4.4, -6.0]), ([-4.4, -6.0], [-4.4, 5.6])]:
        B.strip(a, b, EAVE-0.28, EAVE, "trim", 0.10, refM)

    # hip roof over main block, ridge along y
    x0, x1, y0, y1, ov = -4.4, 5.5, -6.0, 5.6, 0.38
    rx, ry0, ry1 = 0.55, -2.6, 2.4
    rq("roof", (x1+ov, y0-ov, EAVE), (x1+ov, y1+ov, EAVE), (rx, ry1, RIDGE), (rx, ry0, RIDGE))
    rq("roof", (x0-ov, y1+ov, EAVE), (x0-ov, y0-ov, EAVE), (rx, ry0, RIDGE), (rx, ry1, RIDGE))
    tri("roof", (x0-ov, y1+ov, EAVE), (x1+ov, y1+ov, EAVE), (rx, ry1, RIDGE))
    tri("roof", (x1+ov, y0-ov, EAVE), (x0-ov, y0-ov, EAVE), (rx, ry0, RIDGE))
    # brick chimney near ridge south (photo p.5)
    vol(0.1, 1.0, -1.6, -0.7, 8.2, 9.85, "roof")
    vol(0.0, 1.1, -1.7, -0.6, 9.7, 9.88, "trim")

    # cross gables N/W/S: shingled gable face, pent-roof cheeks, windows
    def cross_gable_north():
        vol(-1.7, 2.8, 3.6, 5.62, EAVE-0.4, 7.85, "wall")
        rq("roof", (-2.05, 5.95, 7.85), (3.15, 5.95, 7.85), (0.55, 3.4, 8.75), (0.55, 3.4, 8.75))
        tri("roof", (-1.7, 5.64, 7.85), (2.8, 5.64, 7.85), (0.55, 5.64, 8.72))  # shingle gable
        # ribbon of five vertical lights + semicircular window above
        for i in range(5):
            win_x(-0.85+i*0.7, 5.62, 0.5, (6.85, 7.7), refM)
        B.arch([-1.7, 5.62], [2.8, 5.62], 0.5, 1.15, 7.78, 8.42, ref=refM)
        tri("roof", (-2.05, 5.95, 7.85), (-1.7, 3.6, EAVE), (0.55, 3.4, 8.75))
        tri("roof", (2.8, 3.6, EAVE), (3.15, 5.95, 7.85), (0.55, 3.4, 8.75))
        for x in (-1.45, 2.55):  # vertical boards flanking ribbon
            B.rect([x-1, 5.62], [x+1, 5.62], 0.5, 0.16, 6.7, 7.85, "trim", 0.09, refM)
    def cross_gable_side(sign):  # sign -1 west, +1 south handled separately
        pass
    cross_gable_north()
    # west gable
    vol(-4.42, -2.6, -1.9, 1.7, EAVE-0.4, 7.85, "wall")
    rq("roof", (-4.75, 2.05, 7.85), (-4.75, -2.25, 7.85), (-2.4, -0.1, 8.75), (-2.4, -0.1, 8.75))
    tri("roof", (-4.44, -1.9, 7.85), (-4.44, 1.7, 7.85), (-4.44, -0.1, 8.72))
    for y in (-0.75, 0.55):
        win_y(-4.42, y, 0.8, (6.85, 7.7), refM)
    # south gable
    vol(-1.2, 2.6, -6.02, -4.0, EAVE-0.4, 7.85, "wall")
    rq("roof", (2.95, -6.35, 7.85), (-1.55, -6.35, 7.85), (0.7, -3.8, 8.75), (0.7, -3.8, 8.75))
    tri("roof", (2.6, -6.04, 7.85), (-1.2, -6.04, 7.85), (0.7, -6.04, 8.72))
    for x in (0.05, 1.35):
        win_x(x, -6.02, 0.8, (6.85, 7.7), refM)

    # north porch (wraps west): deck, flat roof, 3 classical columns,
    # balustrade with opening at steps before offset-west entry
    vol(-6.23, 5.95, 5.6, 7.68, 0, 0.85, "trim", top=True)
    vol(-6.23, -4.4, 1.5, 5.6, 0, 0.85, "trim", top=True)
    g.box("trim", [-0.14, 3.72, -6.64], [12.5, 0.22, 2.35])   # porch roof slab N
    g.box("roof", [-0.14, 3.86, -6.64], [12.3, 0.08, 2.15])
    g.box("trim", [-5.32, 3.72, -3.55], [2.15, 0.22, 4.35])   # wrap roof W
    g.box("roof", [-5.32, 3.86, -3.55], [1.95, 0.08, 4.15])
    for (x, y) in [(-5.85, 7.32), (-1.9, 7.32), (5.55, 7.32), (-5.85, 1.85)]:
        B.column([x, y], 0.14, 0.85, 3.62, "trim", seg=12)
        g.box("trim", [x, 3.52, -y], [0.42, 0.18, 0.42])
        g.box("trim", [x, 0.95, -y], [0.4, 0.18, 0.4])
    def railing(a, b):
        B.strip(a, b, 1.62, 1.72, "trim", 0.0, refM)
        import math as _m
        L = _m.hypot(b[0]-a[0], b[1]-a[1]); n = max(2, int(L/0.32))
        for i in range(n+1):
            x = a[0]+(b[0]-a[0])*i/n; y = a[1]+(b[1]-a[1])*i/n
            g.box("trim", [x, 1.24, -y], [0.05, 0.76, 0.05])
    railing([-5.85, 7.32], [-2.0, 7.32]); railing([0.1, 7.32], [5.55, 7.32])
    railing([-5.85, 1.85], [-5.85, 7.32]); railing([5.55, 7.32], [5.9, 5.7])
    B.steps([-3, 7.68], [3, 7.68], 0.5-0.95/6, w=1.9, top=0.85, nsteps=4, ref=refM)
    # entry offset west + flanking two-light fixed, mirrored above
    B.door([-3, 5.6], [3, 5.6], 0.5-0.95/6, w=1.05, h0=0.85, h1=3.15, ref=refM)
    for x in (-3.55, 2.75):
        win_x(x, 5.6, 1.5, (1.25, 3.3), refM, mull=1)
        win_x(x, 5.6, 1.5, (4.35, 6.3), refM, mull=1)
    win_x(-0.95, 5.6, 0.9, F2, refM)

    # west elevation: pair 1/1, cutaway bay mid-story, pair + smaller 2nd,
    # basement entry south
    for y in (3.6, 4.65):
        win_y(-4.4, y, 0.82, F1, refM)
    vol(-5.2, -4.4, -1.1, 1.5, 2.3, 4.95, "wall")  # cutaway bay
    rq("roof", (-5.42, 1.72, 4.95), (-5.42, -1.32, 4.95), (-4.35, 0.2, 5.6), (-4.35, 0.2, 5.6))
    tri("trim", (-5.2, -1.1, 2.3), (-5.2, 1.5, 2.3), (-4.4, 0.2, 2.3))
    win_y(-5.2, 0.2, 1.1, (2.8, 4.7), refM, mull=1)
    win_y(-4.8, -0.85, 0.65, (2.8, 4.7), refM); win_y(-4.8, 1.25, 0.65, (2.8, 4.7), refM)
    for y in (3.6, 4.65):
        win_y(-4.4, y, 0.82, F2, refM)
    win_y(-4.4, -2.6, 0.7, (4.6, 6.1), refM)
    win_y(-4.4, -3.4, 0.85, F1, refM)
    B.door([-4.4, -6.5], [-4.4, -3.5], 0.28, w=0.9, h0=0.1, h1=2.0, ref=refM)

    # east elevation: pair north both stories, rectangular bay south
    for y in (3.7, 4.75):
        win_y(5.5, y, 0.82, F1, refM); win_y(5.5, y, 0.82, F2, refM)
    refBay = vol(5.5, 6.23, -5.3, -2.1, 0, 3.55, "wall")
    rq("roof", (6.45, -5.55, 3.55), (6.45, -1.85, 3.55), (5.45, -3.7, 4.35), (5.45, -3.7, 4.35))
    win_y(6.23, -3.7, 1.05, (1.3, 3.25), refBay, mull=1)
    win_x(5.87, -5.3, 0.55, (1.3, 3.25), refBay); win_x(5.87, -2.1, 0.55, (1.3, 3.25), refBay)
    win_y(5.5, -3.7, 0.85, F2, refM)
    win_y(5.5, 0.4, 0.85, F1, refM); win_y(5.5, 0.4, 0.85, F2, refM)

    # south porch: enclosed west part, open east, half-hip roof, steps
    vol(-0.6, 5.5, -7.68, -6.0, 0, 0.8, "trim", top=True)
    vol(-0.6, 1.6, -7.68, -6.0, 0.8, 3.3, "wall")  # enclosed portion
    win_x(0.5, -7.68, 0.7, (1.5, 2.7), refM)
    rq("roof", (5.8, -7.95, 3.35), (-0.9, -7.95, 3.35), (0.6, -5.9, 4.25), (4.3, -5.9, 4.25))
    tri("roof", (5.8, -7.95, 3.35), (5.5, -5.9, 3.35), (4.3, -5.9, 4.25))
    B.column([5.25, -7.4], 0.11, 0.8, 3.35, "trim", seg=10)  # turned column SE
    railing([1.7, -7.5], [5.25, -7.5])
    B.steps([2.5, -6.0], [5.5, -6.0], 0.82, w=1.3, top=0.8, nsteps=4, ref=refM)
    B.door([2.5, -6.0], [5.5, -6.0], 0.62, w=0.95, h0=0.8, h1=2.95, ref=refM)
    win_x(2.9, -6.0, 0.65, (1.6, 2.8), refM)
    # south wall west of porch: large fixed; 2nd two 1/1
    win_x(-2.9, -6.0, 1.45, (1.25, 3.3), refM, mull=1)
    for x in (-2.6, 3.6):
        win_x(x, -6.0, 0.85, F2, refM)
    return B

def main():
    B = build()
    bm.facade_texture = plain_texture("clapboard")
    bm.OUT = ROOT / "public/models/montana"
    model = {"slug": REF, "name": "Thomas J. Christie House", "nrhpRef": REF,
             "buildingId": GERS, "photoTitle": "",
             "photoCredit": "NRHP nomination Photos PDF", "photoPage": "",
             "photoPdfPage": 1,
             "wallColor": [0.88, 0.86, 0.80, 1],   # white narrow clapboard
             "roofColor": [0.46, 0.45, 0.42, 1],   # asphalt shingle / stone / shingle gables
             "accentColor": [0.15, 0.18, 0.21, 1],
             "eaveHeightM": EAVE, "totalHeightM": 9.88,
             "heightNote": "Manual model from nomination S7+continuation+photos pp.1,3,5,7,9; 2.5-story Queen Anne hip+cross gables, eave 6.6m (Overture 6.47m), ridge 9.2m; ML rectangle simplifies irregular plan, porches/bays restored inside it."}
    print(bm.write_gltf(model, B.g, b""))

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
        _repo / "models/montana/by-gers/3e43d389-2377-46a3-be07-e3388fb2e916/model.gltf",
        _here.parent / "models-by-gers/3e43d389-2377-46a3-be07-e3388fb2e916.gltf",
        _repo / "public/models/montana/95000251.gltf",
        _here / "model.gltf",
        _here / "95000251.gltf",
        _here / "3e43d389-2377-46a3-be07-e3388fb2e916.gltf",
    ]
    _existing = [p for p in _cands if p.exists() and p.name != "candidate.gltf"]
    if not _existing:
        raise RuntimeError("county-package candidate: 95000251 wrote no model to any known legacy path: "
                           + ", ".join(str(p) for p in _cands))
    _src = max(_existing, key=lambda p: p.stat().st_mtime)
    if _time.time() - _src.stat().st_mtime > 3600:
        raise RuntimeError(f"county-package candidate: 95000251 freshest legacy model is stale "
                           f"({(_time.time()-_src.stat().st_mtime)/60:.0f} min old): {_src}")
    _sh.copyfile(_src, _here / "candidate.gltf")
    print("candidate.gltf <-", _src)
_county_package_candidate()
