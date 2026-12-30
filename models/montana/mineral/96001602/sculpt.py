#!/usr/bin/env python3
"""MANUAL bespoke model: Chadwick House (96001602), Alberton, 320 Railroad.

Hand-sculpted from nomination Section 7 + Photos PDF pp.1,3,5 viewed
(cache-first, no NPS fetch), NOT the generic generator. No photo textures.
Photo captions say "Kern House" -- same house: caption lots (Block 3,
Lots 18,19 + E1/2 17) match Section 10, and Section 8 says first owner
was M.F. Kern, associated owner Floyd Chadwick. Flagged, resolved.
Evidence: 1-story Bungalow, rectangular plan, gable roof facing street,
rusticated concrete block on concrete foundation, offset (3/4-width)
porch under projecting gable on square battered posts on block piers,
solid porch railing, entrance centered under porch flanked by large
fixed windows with sidelights, 6/1 double-hung elsewhere, moderately
pitched asphalt roof, wide eaves, exposed rafter ends, two interior
chimneys (brick + metal), protruding dining-room bay (Section 8).
Frame: footprint local U=NNE along long axis (rear +), V=ESE to street
side; main U[-6.05,6.34] V[-5.21,4.87] (12.4x10.1m), porch projection
U[-8.17,-6.05] V[-1.25,4.87], rear tab U[6.34,8.69] V[-2.35,1.86].
Heights: foundation 0.85, eave 3.35, ridge 5.55 by photo proportion
(Overture 5.14m ~ ridge, kept as check not eave).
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
 {'gersId':'72419ff4-adf9-4981-9068-dbae1a14b8df','version':2,
  'outline':[[-114.4801526,47.0040203],[-114.4801636,47.0040003],[-114.4801988,47.0040093],[-114.4802563,47.0039048],[-114.4802074,47.0038923],[-114.4802173,47.0038742],[-114.4801418,47.0038549],[-114.4800744,47.0039775],[-114.4801116,47.003987],[-114.4801006,47.004007],[-114.4801526,47.0040203]]},
]
footprints.use(FOOTPRINTS)
from manual_lib import footprint, plain_texture, P
from manual_common import Builder

ROOT = _REPO
REF, GERS = "96001602", "72419ff4-adf9-4981-9068-dbae1a14b8df"
U = (0.353, 0.935); V = (0.935, -0.353)  # NNE rear, ESE street
EAVE, RIDGE, FOUND = 3.25, 5.35, 0.85

def pt(u, v): return [U[0]*u + V[0]*v, U[1]*u + V[1]*v]

def build():
    pts, _ = footprint(GERS)
    B = Builder(pts); g = B.g
    def seg(u0, v0, u1, v1): return pt(u0, v0), pt(u1, v1)
    def vol(u0, u1, v0, v1, h0, h1, mat="wall"):
        ref = pt((u0+u1)/2, (v0+v1)/2)
        for a, b in [seg(u0, v0, u1, v0), seg(u1, v0, u1, v1),
                     seg(u1, v1, u0, v1), seg(u0, v1, u0, v0)]:
            B.wall(a, b, h1, mat, h0, 0.0, ref)
        return ref
    def win(u, v, du, dv, w, h0, h1, ref, mull=1):
        a, b = seg(u-du*3, v-dv*3, u+du*3, v+dv*3)
        B.window(a, b, 0.5, w, h0, h1, mullions=mull, transom=True, ref=ref)
    def roof_quad(a, b, c, d):  # (u,v,h) corners
        g.quad("roof", P(pt(a[0], a[1]), a[2]), P(pt(b[0], b[1]), b[2]),
               P(pt(c[0], c[1]), c[2]), P(pt(d[0], d[1]), d[2]), u=5, v=2)
    def tri(mat, a, b, c):
        g.triangle(mat, P(pt(a[0], a[1]), a[2]), P(pt(b[0], b[1]), b[2]),
                   P(pt(c[0], c[1]), c[2]))

    # main block + rear tab: concrete foundation, rusticated block above
    refM = vol(-6.05, 6.34, -5.21, 4.87, 0, FOUND, "trim")
    vol(-6.05, 6.34, -5.21, 4.87, FOUND, EAVE, "wall")
    refR = vol(6.34, 8.69, -2.35, 1.86, 0, FOUND, "trim")
    vol(6.34, 8.69, -2.35, 1.86, FOUND, 3.0, "wall")
    # watertable strip
    for (u0, v0, u1, v1, ref) in [(-6.05, 4.87, 6.34, 4.87, refM),
            (6.34, -5.21, -6.05, -5.21, refM), (-6.05, -5.21, -6.05, 4.87, refM)]:
        a, b = seg(u0, v0, u1, v1); B.strip(a, b, FOUND-0.07, FOUND+0.07, "trim", 0.06, ref)

    # porch: block deck, solid railing (gap at front steps), battered posts
    vol(-8.17, -6.05, -1.25, 4.87, 0, FOUND, "wall")
    refP = pt(-7.1, 1.8)
    for (u0, v0, u1, v1) in [(-8.17, -1.25, -8.17, 0.85), (-8.17, 2.75, -8.17, 4.87),
                             (-8.17, 4.87, -6.05, 4.87), (-8.17, -1.25, -6.05, -1.25)]:
        a, b = seg(u0, v0, u1, v1)
        B.wall(a, b, 1.72, "wall", FOUND, 0.0, refP)
        B.strip(a, b, 1.72, 1.82, "trim", 0.05, refP)  # railing cap
    for (u, v) in [(-7.88, -0.96), (-7.88, 4.58), (-6.34, 4.58)]:
        vol(u-0.30, u+0.30, v-0.30, v+0.30, FOUND, 1.82, "wall")   # block pier
        vol(u-0.24, u+0.24, v-0.24, v+0.24, 1.82, 2.55, "trim")    # battered post, wide base
        vol(u-0.18, u+0.18, v-0.18, v+0.18, 2.55, EAVE, "trim")    # post shaft
    a, b = seg(-8.17, -1.25, -8.17, 4.87)
    B.steps(a, b, (1.8+1.25)/6.12, w=1.9, top=FOUND, nsteps=4, ref=refP)

    # roof: single gable, ridge V=-0.17; ESE slope runs over porch,
    # WNW slope truncated at porch edge V=-1.25 for U<-6.05 (offset gable)
    roof_quad((-8.75, 5.42, EAVE), (6.95, 5.42, EAVE), (6.95, -0.17, RIDGE), (-8.75, -0.17, RIDGE))
    roof_quad((6.95, -5.76, EAVE), (-6.05, -5.76, EAVE), (-6.05, -0.17, RIDGE), (6.95, -0.17, RIDGE))
    roof_quad((-6.05, -1.25, 4.94), (-8.75, -1.25, 4.94), (-8.75, -0.17, RIDGE), (-6.05, -0.17, RIDGE))
    # front gable triangle over porch (asymmetric, peak offset) + rear gable
    tri("wall", (-8.45, -1.25, 4.94), (-8.45, 5.42, EAVE), (-8.45, -0.17, RIDGE))
    tri("wall", (6.34, -5.21, EAVE), (6.34, 4.87, EAVE), (6.34, -0.17, RIDGE))
    tri("wall", (-6.05, 4.87, EAVE), (-6.05, -5.21, EAVE), (-6.05, -0.17, RIDGE))
    # attic vent in front gable
    a, b = seg(-8.45, -1.25, -8.45, 4.87)
    B.window(a, b, (0.6+1.25)/6.12, 0.55, 4.15, 4.85, mullions=0, ref=refP)
    # rear tab roof: lower gable continuation
    roof_quad((6.1, 2.25, 3.0), (9.05, 2.25, 3.0), (9.05, -0.25, 4.35), (6.1, -0.25, 4.35))
    roof_quad((9.05, -2.75, 3.0), (6.1, -2.75, 3.0), (6.1, -0.25, 4.35), (9.05, -0.25, 4.35))
    tri("wall", (8.69, -2.35, 3.0), (8.69, 1.86, 3.0), (8.69, -0.25, 4.35))
    # exposed rafter ends along both eaves
    for i in range(19):
        u = -8.4 + i*0.82
        c = pt(u, 5.42); g.box("trim", [c[0], EAVE-0.09, -c[1]], [0.09, 0.13, 0.55],
                               yaw=math.atan2(-V[1], V[0]))
        if u > -6.0:
            c = pt(u, -5.76); g.box("trim", [c[0], EAVE-0.09, -c[1]], [0.09, 0.13, 0.55],
                                    yaw=math.atan2(-V[1], V[0]))
    # chimneys: brick at ridge rear, metal flue on ESE slope (photo p.1)
    vol(4.15, 4.85, -0.55, 0.15, 4.6, 6.35, "wall")
    vol(4.05, 4.95, -0.65, 0.25, 6.2, 6.38, "trim")
    c = pt(1.5, 2.1); g.cylinder("accent", [c[0], 4.3, -c[1]], 0.11, 1.75, segments=10)

    # fenestration: ESE street side two groups of three 6/1 + basement lights
    for uc in (-1.6, 3.7):
        for du in (-0.95, 0, 0.95):
            win(uc+du, 4.87, 1, 0, 0.78, 1.30, 2.88, refM)
        win(uc, 4.87, 1, 0, 0.85, 0.22, 0.68, refM, mull=0)
    # WNW side: three 6/1 (inferred rhythm, no photo)
    for u in (-3.4, 0.2, 3.8):
        win(u, -5.21, 1, 0, 0.85, 1.30, 2.88, refM)
    # front wall: exposed WNW window; under porch door flanked by fixed
    # windows with sidelights (text)
    win(-6.05, -3.3, 0, 1, 0.95, 1.30, 2.88, refM)
    a, b = seg(-6.05, -1.25, -6.05, 4.87)
    B.door(a, b, (1.8+1.25)/6.12, w=1.05, h0=FOUND, h1=2.95, ref=refM, transom_h=0.35)
    for v in (0.05, 3.55):
        win(-6.05, v, 0, 1, 1.35, 1.15, 2.95, refM, mull=2)
    # rear tab windows
    win(8.69, -0.25, 0, 1, 0.9, 1.30, 2.70, refR)
    win(7.5, 1.86, 1, 0, 0.85, 1.30, 2.70, refR)
    win(7.5, -2.35, 1, 0, 0.85, 1.30, 2.70, refR)
    return B

def main():
    B = build()
    bm.facade_texture = plain_texture("stone")  # rusticated concrete block
    bm.OUT = ROOT / "public/models/montana"
    model = {"slug": REF, "name": "Chadwick House", "nrhpRef": REF,
             "buildingId": GERS, "photoTitle": "",
             "photoCredit": "NRHP nomination Photos PDF", "photoPage": "",
             "photoPdfPage": 1,
             "wallColor": [0.72, 0.68, 0.60, 1],   # rusticated concrete block
             "roofColor": [0.34, 0.32, 0.30, 1],   # asphalt shingle / concrete
             "accentColor": [0.16, 0.18, 0.20, 1],
             "eaveHeightM": EAVE, "totalHeightM": 6.38,
             "heightNote": "Manual model from nomination S7+photos pp.1,3,5 (captioned Kern House, same lots/first owner); eave 3.25m ridge 5.35m by photo, Overture 5.14m ~ridge; offset porch under projecting gable, battered posts on block piers."}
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
        _repo / "models/montana/by-gers/72419ff4-adf9-4981-9068-dbae1a14b8df/model.gltf",
        _here.parent / "models-by-gers/72419ff4-adf9-4981-9068-dbae1a14b8df.gltf",
        _repo / "public/models/montana/96001602.gltf",
        _here / "model.gltf",
        _here / "96001602.gltf",
        _here / "72419ff4-adf9-4981-9068-dbae1a14b8df.gltf",
    ]
    _existing = [p for p in _cands if p.exists() and p.name != "candidate.gltf"]
    if not _existing:
        raise RuntimeError("county-package candidate: 96001602 wrote no model to any known legacy path: "
                           + ", ".join(str(p) for p in _cands))
    _src = max(_existing, key=lambda p: p.stat().st_mtime)
    if _time.time() - _src.stat().st_mtime > 3600:
        raise RuntimeError(f"county-package candidate: 96001602 freshest legacy model is stale "
                           f"({(_time.time()-_src.stat().st_mtime)/60:.0f} min old): {_src}")
    _sh.copyfile(_src, _here / "candidate.gltf")
    print("candidate.gltf <-", _src)
_county_package_candidate()
