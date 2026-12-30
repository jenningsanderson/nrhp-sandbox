#!/usr/bin/env python3
"""MANUAL bespoke: Billy Miles & Bros. Grain Elevator (100005604), Livingston.
NPS Text/Photos PDFs are the not-digitized placeholder (1965-byte PNG, checked
2026-12-17); sculpted from Montana SHPO/Historic Montana nomination-derived text
+ photos viewed (looking NW, June 2020 nomination photo; winter SE view).
Evidence: 1906, 75,000-bushel, wooden cribbed lower stories, metal sheeting
(iron-clad wooden elevator), headhouse reached by three 'legs', Teslow ghost
sign 'Grain, Seed, Feed, and Hay', chop house originally at NE end. Photos:
tall white metal-clad main crib, blank SE face with TESLOW INC. GRAIN HAY
sign and one small dark window, sloping shoulders to narrower headhouse with
slit windows on SW face and gabled cap, dark-brown gabled drive shed at SE
base, low white shed annex SW. Height 75 ft = 22.86m (Teslow Preservation
Group) overrides Overture ML 14.39m. Footprint polygon (27x24m hexagon)
includes annexes/sheds; main crib modeled 12x11m at NE portion, u SW->NE
along SE (Park St) facade, v inward NW. Sign letters as dark geometry strokes.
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
 {'gersId':'606d596f-b6b1-4ef3-a7c8-5db44b77fbc2','version':2,
  'outline':[[-110.5541655,45.6664364],[-110.5543893,45.6663211],[-110.5542817,45.6662187],[-110.5541888,45.666266],[-110.5541691,45.6662478],[-110.5540381,45.6663158],[-110.5541655,45.6664364]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "100005604", "606d596f-b6b1-4ef3-a7c8-5db44b77fbc2"
EU = (0.809, 0.588); EV = (-0.588, 0.809); ORIGIN = (2.5, -3.5)
def T(u, v): return [ORIGIN[0] + u*EU[0] + v*EV[0], ORIGIN[1] + u*EU[1] + v*EV[1]]
def S(u0, v0, u1, v1): return T(u0, v0), T(u1, v1)

# stroke letters in unit box (x right, y up), segments as (x0,y0,x1,y1)
L = {
 'T': [(0,1,1,1),(.5,0,.5,1)], 'E': [(0,0,0,1),(0,1,1,1),(0,.5,.8,.5),(0,0,1,0)],
 'S': [(1,1,0,1),(0,1,0,.5),(0,.5,1,.5),(1,.5,1,0),(1,0,0,0)],
 'L': [(0,0,0,1),(0,0,1,0)], 'O': [(0,0,0,1),(0,1,1,1),(1,1,1,0),(1,0,0,0)],
 'W': [(0,1,.25,0),(.25,0,.5,.7),(.5,.7,.75,0),(.75,0,1,1)],
 'I': [(.5,0,.5,1),(0,1,1,1),(0,0,1,0)], 'N': [(0,0,0,1),(0,1,1,0),(1,0,1,1)],
 'C': [(1,1,0,1),(0,1,0,0),(0,0,1,0)], 'G': [(1,1,0,1),(0,1,0,0),(0,0,1,0),(1,0,1,.5),(.5,.5,1,.5)],
 'R': [(0,0,0,1),(0,1,1,1),(1,1,1,.5),(1,.5,0,.5),(.4,.5,1,0)],
 'A': [(0,0,.5,1),(.5,1,1,0),(.25,.45,.75,.45)], 'H': [(0,0,0,1),(1,0,1,1),(0,.5,1,.5)],
 'Y': [(0,1,.5,.5),(1,1,.5,.5),(.5,.5,.5,0)], 'D': [(0,0,0,1),(0,1,.7,.75),(.7,.75,.7,.25),(.7,.25,0,0)],
 'F': [(0,0,0,1),(0,1,1,1),(0,.5,.8,.5)], ' ': [],
}

def build():
    pts, b = footprint(GERS); B = Builder(pts); g = B.g
    def block(u0, u1, v0, v1, h, mat="wall", h0=0.0):
        for seg in [S(u0, v0, u1, v0), S(u1, v0, u1, v1), S(u1, v1, u0, v1), S(u0, v1, u0, v0)]:
            B.wall(seg[0], seg[1], h, mat, h0, 0)
    def sign(text, u_c, h_base, letter_h):
        w = letter_h * 0.72; total = len(text) * w * 1.25
        front = S(-6, 0, 6, 0)
        for i, ch in enumerate(text):
            u0 = u_c - total/2 + i * w * 1.25
            for (x0, y0, x1, y1) in L[ch]:
                # stroke as thin rect along segment (axis-aligned approx for diagonals: midpoint block)
                um, hm = u0 + (x0+x1)/2*w, h_base + (y0+y1)/2*letter_h
                du = max(abs(x1-x0)*w, 0.16); dh = max(abs(y1-y0)*letter_h, 0.16)
                B.poly(front[0], front[1], (um+6)/12, du,
                       [(-.5, hm-dh/2), (.5, hm-dh/2), (.5, hm+dh/2), (-.5, hm+dh/2)], "accent", 0.08)
    # main crib 12x11, eave/shoulder 15.5
    block(-6, 6, 0, 11, 15.5)
    # sloping shoulders to headhouse rect
    outer = [T(-6, 0), T(6, 0), T(6, 11), T(-6, 11)]
    inner = [T(-4.2, 2.6), T(4.2, 2.6), T(4.2, 10.2), T(-4.2, 10.2)]
    for k in range(4):
        B.roof_quad("roof", (outer[k], 15.5), (outer[(k+1) % 4], 15.5),
                    (inner[(k+1) % 4], 17.3), (inner[k], 17.3))
    # headhouse
    block(-4.2, 4.2, 2.6, 10.2, 20.8, h0=17.3)
    # gable cap ridge front-back (v), top 22.86
    um = 0.0
    B.roof_quad("roof", (T(-4.55, 2.3), 20.8), (T(-4.55, 10.5), 20.8), (T(um, 10.5), 22.86), (T(um, 2.3), 22.86))
    B.roof_quad("roof", (T(4.55, 10.5), 20.8), (T(4.55, 2.3), 20.8), (T(um, 2.3), 22.86), (T(um, 10.5), 22.86))
    for v in (2.6, 10.2):
        g.triangle("wall", P(T(-4.2, v), 20.8), P(T(4.2, v), 20.8), P(T(um, v), 22.86))
    front = S(-6, 0, 6, 0)
    # ghost sign + small window SE face
    sign("TESLOW", 0, 13.4, 1.35)
    sign("INC", 0, 12.15, 0.85)
    sign("GRAIN", 0, 10.55, 1.05)
    sign("HAY", 0, 8.15, 1.05)
    B.rect(front[0], front[1], 0.5, 0.65, 9.35, 10.3, mullions=0)
    # slit windows headhouse SW face + main SW small windows
    sw_h = S(-4.2, 2.6, -4.2, 10.2)
    for v in (4.0, 5.6, 7.2, 8.8):
        B.rect(sw_h[0], sw_h[1], (v-2.6)/7.6, 0.32, 18.3, 20.1, mullions=0)
    sw = S(-6, 0, -6, 11)
    for v, h in [(3, 6), (7, 10), (9.5, 4)]:
        B.rect(sw[0], sw[1], v/11, 0.7, h, h+1.1, mullions=0)
    ne = S(6, 11, 6, 0)
    for v, h in [(3, 8), (7, 12)]:
        B.rect(ne[0], ne[1], 1-v/11, 0.7, h, h+1.1, mullions=0)
    rear = S(6, 11, -6, 11)
    B.rect(rear[0], rear[1], 0.5, 0.8, 12, 13.2, mullions=0)
    B.door(rear[0], rear[1], 0.3, w=1.1, h0=0.1, h1=2.4, transom=False)
    # dark-brown gabled drive shed at SE base
    block(-1.6, 6.2, -4.2, 0.1, 3.1, mat="roof")
    B.roof_quad("roof", (T(-1.9, -4.5), 3.1), (T(-1.9, 0.2), 3.1), (T(2.3, 0.2), 5.3), (T(2.3, -4.5), 5.3))
    B.roof_quad("roof", (T(6.5, 0.2), 3.1), (T(6.5, -4.5), 3.1), (T(2.3, -4.5), 5.3), (T(2.3, 0.2), 5.3))
    g.triangle("roof", P(T(-1.6, -4.2), 3.1), P(T(6.2, -4.2), 3.1), P(T(2.3, -4.2), 5.3))
    shed = S(-1.6, -4.2, 6.2, -4.2)
    B.rect(shed[0], shed[1], 0.5, 3.4, 0.15, 2.7, mat="accent", trim=False, mullions=1)
    for t in (0.14, 0.86):
        B.rect(shed[0], shed[1], t, 0.8, 1.5, 2.4, mullions=0)
    # low white annex SW with overhead door facing SE
    block(-10.6, -6.1, -0.5, 6.5, 4.0)
    B.roof_quad("roof", (T(-10.8, -0.7), 4.0), (T(-5.9, -0.7), 4.0), (T(-5.9, 6.7), 4.35), (T(-10.8, 6.7), 4.35))
    annex = S(-10.6, -0.5, -6.1, -0.5)
    B.rect(annex[0], annex[1], 0.5, 3.2, 0.15, 3.3, mat="trim", trim=False, mullions=0)
    return B

if __name__ == "__main__":
    B = build()
    write_model(REF, "Billy Miles & Bros. Grain Elevator", GERS, B,
      [0.88, 0.87, 0.84, 1], [0.30, 0.26, 0.22, 1], [0.10, 0.10, 0.11, 1], 15.5, 22.86,
      "Manual bespoke. NPS PDFs not-digitized placeholder; SHPO/Historic Montana text + NW/SE photos viewed. 1906 iron-clad wooden crib elevator, white metal sheeting, sloping shoulders, headhouse with slit windows, TESLOW sign as geometry, dark drive shed, white annex. Total 22.86m (75ft) overrides Overture ML 14.39m; footprint polygon includes annexes, main crib 12x11m. No generator, no photo textures.",
      texture="clapboard")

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
        _repo / "models/montana/by-gers/606d596f-b6b1-4ef3-a7c8-5db44b77fbc2/model.gltf",
        _here.parent / "models-by-gers/606d596f-b6b1-4ef3-a7c8-5db44b77fbc2.gltf",
        _repo / "public/models/montana/100005604.gltf",
        _here / "model.gltf",
        _here / "100005604.gltf",
        _here / "606d596f-b6b1-4ef3-a7c8-5db44b77fbc2.gltf",
    ]
    _existing = [p for p in _cands if p.exists() and p.name != "candidate.gltf"]
    if not _existing:
        raise RuntimeError("county-package candidate: 100005604 wrote no model to any known legacy path: "
                           + ", ".join(str(p) for p in _cands))
    _src = max(_existing, key=lambda p: p.stat().st_mtime)
    if _time.time() - _src.stat().st_mtime > 3600:
        raise RuntimeError(f"county-package candidate: 100005604 freshest legacy model is stale "
                           f"({(_time.time()-_src.stat().st_mtime)/60:.0f} min old): {_src}")
    _sh.copyfile(_src, _here / "candidate.gltf")
    print("candidate.gltf <-", _src)
_county_package_candidate()
