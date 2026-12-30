#!/usr/bin/env python3
"""MANUAL bespoke: Roundup Central School (07001243), 1911 west wing +
1913 east wing. TEXT ONLY: Photos PDF is the NPS not-digitized placeholder
(1 page, viewed). Read nomination S7 in full. Evidence: massive rectangular
two-story sandstone building; west wing rectangular hipped-roof, east wing
equal size added 1913 (1911 building 50x74 ft, nine rooms); tall corbelled
brick chimney pierces north (rear) slope west of center; wood-frame bell
tower topped with Queen Anne flared pyramidal roof protrudes from south
slope above main centered entry; Mission-style parapet walls above north
and south entries; quarry-faced cut stone, wide eaves, low-slung hipped
roof; south: centered two-story recessed entry, metal double doors, canopy,
large arched stair window (3 one-over-one below 3 vertically-divided lights
capped with 4 lights in arch), ribbon of 3 two-light windows above, single
three-light windows flanking both stories, parapet atop central bay; west
wing south 7 evenly-spaced three-light windows both stories; east wing
3 single three-light flanked by tripled three-light both stories, basement
one-light windows (5 east wing + 1 each side entry); north elevation mirrors
south; west elevation 3 single windows either side of centered entry both
stories; east elevation 3 windows either side of centered recessed entry,
6 concrete steps, canopy on poles, fire escape from centered pair.
FOOTPRINT FLAG (MAJOR): Overture polygon is the merged whole complex
(65x48m: 1911-13 school + 1962 one-story brick addition NW via breezeway +
1974 annex north, gaps filled). Model is ONLY the 1911-13 sandstone school:
41.5m long (footprint south edge x -8.7..32.8) x 15.4m deep (50 ft text
dimension) along the south edge; 1962/1974 additions NOT modeled, flagged.
Heights estimated from 2 tall stories + raised basement, no photo: eave
8.6m, hip ridge 11.8m, bell tower cap 15.0m (Overture ML 6.08m rejected
as too low for 2 stories + basement + hip roof).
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
 {'gersId':'f2993d1c-39f3-4fab-a838-d9c1ddea70dc','version':2,
  'outline':[[-108.5440645,46.4477389],[-108.544469,46.4477436],[-108.5444704,46.4476877],[-108.5446868,46.4476902],[-108.5446937,46.4474123],[-108.5443853,46.4474087],[-108.5443876,46.4473147],[-108.5438533,46.4473085],[-108.5438474,46.4475489],[-108.5440691,46.4475515],[-108.5440645,46.4477389]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "07001243", "f2993d1c-39f3-4fab-a838-d9c1ddea70dc"
X0, X1, Y0, Y1 = -8.7, 32.8, -23.0, -7.6   # main school only, south strip
CX = (X0 + X1) / 2
EAVE, RIDGE, TOTAL = 8.6, 11.8, 15.0

def build():
    pts, b = footprint(GERS)
    rect = [[X0, Y0], [X1, Y0], [X1, Y1], [X0, Y1]]
    B = Builder(rect); g = B.g
    faces = {"south": ([X0, Y0], [X1, Y0]), "north": ([X1, Y1], [X0, Y1]),
             "west": ([X0, Y1], [X0, Y0]), "east": ([X1, Y0], [X1, Y1])}
    for seg in faces.values():
        B.wall(seg[0], seg[1], EAVE, "wall")
        B.strip(seg[0], seg[1], 0, 1.05, "trim", 0.08)       # raised basement
        B.strip(seg[0], seg[1], 4.35, 4.58, "trim", 0.07)    # floor band
        B.strip(seg[0], seg[1], 8.05, EAVE, "wall", 0.16)    # eaves frieze
    B.hip(X0, X1, Y0, Y1, EAVE, RIDGE, inset=7.2, over=0.75)  # wide eaves, low hip
    def win(seg, t, w=1.15):
        for h0, h1 in ((1.7, 3.65), (5.05, 7.0)):
            B.rect(seg[0], seg[1], t, w, h0, h1, mat="accent", mullions=0)
            # three-light horizontal divisions
            for hh in (h0 + 0.65, h0 + 1.3):
                B.rect(seg[0], seg[1], t, w, hh, hh + 0.07, mat="trim", trim=False, mullions=0)
    def entry_bay(seg, flip):
        """Centered recessed 2-story entry + arched stair window + Mission parapet."""
        at = (lambda x: (X1 - x) / (X1 - X0)) if flip else (lambda x: (x - X0) / (X1 - X0))
        # recess frame pilasters + parapet panel with shaped (Mission) top
        for dx in (-2.7, 2.7):
            B.rect(seg[0], seg[1], at(CX + dx), 0.65, 1.05, 8.6, mat="wall", trim=False, mullions=0)
        B.poly(seg[0], seg[1], at(CX), 5.9,
               [(-0.5, 8.55), (0.5, 8.55), (0.5, 9.35), (0.30, 9.35), (0.22, 9.95),
                (-0.22, 9.95), (-0.30, 9.35), (-0.5, 9.35)], "wall", 0.14)
        B.door(seg[0], seg[1], at(CX), w=1.9, h0=1.05, h1=3.55, double=True, transom=False)
        B.steps(seg[0], seg[1], at(CX), w=2.6, top=1.05, n=5)
        # metal canopy
        n, L = B.outward(seg[0], seg[1])
        a = [CX - 1.7, seg[0][1]]; bb = [CX + 1.7, seg[0][1]]
        g.quad("accent", P([a[0] + n[0]*0.1, a[1] + n[1]*0.1], 3.85),
               P([bb[0] + n[0]*0.1, bb[1] + n[1]*0.1], 3.85),
               P([bb[0] + n[0]*1.15, bb[1] + n[1]*1.15], 3.65),
               P([a[0] + n[0]*1.15, a[1] + n[1]*1.15], 3.65), u=2, v=1, normal=[0, 1, 0])
        # large arched stair window + ribbon of 3 two-light windows above
        B.arch(seg[0], seg[1], at(CX), 3.1, 4.35, 7.55, mat="accent")
        for dx in (-1.05, 0, 1.05):
            B.rect(seg[0], seg[1], at(CX + dx), 0.72, 7.72, 8.35, mat="accent", mullions=0)
        for dx in (-3.9, 3.9):  # flanking single windows both stories
            win(seg, at(CX + dx))
        for dx in (-3.9, 3.9):  # basement lights beside entry
            B.rect(seg[0], seg[1], at(CX + dx), 0.85, 0.35, 0.9, mat="accent", mullions=0)
    # south (main) + north (rear, mirrors south per text)
    for name, flip in (("south", False), ("north", True)):
        seg = faces[name]
        at = (lambda x: (X1 - x) / (X1 - X0)) if flip else (lambda x: (x - X0) / (X1 - X0))
        entry_bay(seg, flip)
        for i in range(7):  # west wing: 7 evenly spaced
            win(seg, at(X0 + 2.6 + i * 2.55))
        east_xs = [CX + 6.2, CX + 7.7, CX + 9.2, CX + 11.6, CX + 14.0,
                   CX + 16.4, CX + 18.0, CX + 19.6]  # triple + singles + triple-ish
        for x in east_xs:
            if x < X1 - 0.8:
                win(seg, at(x), w=1.0)
        for i in range(5):  # east wing basement lights
            B.rect(seg[0], seg[1], at(CX + 7.0 + i * 3.1), 0.8, 0.35, 0.9,
                   mat="accent", mullions=0)
    # west + east ends: 3 windows either side of centered entry
    for name in ("west", "east"):
        seg = faces[name]; D = Y1 - Y0
        for i, dy in enumerate((-6.0, -4.0, -2.0, 2.0, 4.0, 6.0)):
            win(seg, 0.5 + dy / D, w=1.05)
        B.door(seg[0], seg[1], 0.5, w=1.8, h0=1.05, h1=3.5, double=True, transom=False)
        B.steps(seg[0], seg[1], 0.5, w=2.4, top=1.05, n=6 if name == "east" else 4)
        for dy in (-6.0, -4.0, -2.0, 2.0, 4.0, 6.0):
            B.rect(seg[0], seg[1], 0.5 + dy / D, 0.8, 0.35, 0.9, mat="accent", mullions=0)
    # east fire escape from centered upper pair (text)
    seg = faces["east"]
    for i in range(8):
        B.rect(seg[0], seg[1], 0.5 + (1.2 + i * 0.55) / (Y1 - Y0), 0.95,
               4.75 - i * 0.5, 4.9 - i * 0.5, mat="accent", trim=False, mullions=0)
    # tall corbelled brick chimney, north slope west of center
    g.box("wall", [CX - 11.5, 10.6, -(-9.6)], [1.15, 4.6, 1.15])
    g.box("trim", [CX - 11.5, 12.75, 9.6], [1.45, 0.35, 1.45])
    g.box("trim", [CX - 11.5, 12.35, 9.6], [1.32, 0.25, 1.32])
    # wood-frame bell tower on south slope above main entry, flared pyramid cap
    tx, ty, tw = CX, Y0 + 3.4, 1.25
    tower = [[tx-tw, ty-tw], [tx+tw, ty-tw], [tx+tw, ty+tw], [tx-tw, ty+tw]]
    for i in range(4):
        a, bb = tower[i], tower[(i+1) % 4]
        B.wall(a, bb, 12.55, "trim", h0=9.3)
        B.arch(a, bb, 0.5, 1.15, 10.55, 12.25, mat="accent")
        B.strip(a, bb, 12.35, 12.62, "wall", 0.14)
    # flared pyramidal roof: two-stage (flare skirt + steep pyramid)
    for (h0, s0, h1, s1) in ((12.6, 1.85, 13.25, 1.35), (13.25, 1.35, TOTAL - 0.25, 0.06)):
        lo = [[tx-s0, ty-s0], [tx+s0, ty-s0], [tx+s0, ty+s0], [tx-s0, ty+s0]]
        hi = [[tx-s1, ty-s1], [tx+s1, ty-s1], [tx+s1, ty+s1], [tx-s1, ty+s1]]
        for i in range(4):
            B.roof_quad("roof", (lo[i], h0), (lo[(i+1) % 4], h0),
                        (hi[(i+1) % 4], h1), (hi[i], h1))
    g.box("accent", [tx, TOTAL - 0.1, -ty], [0.14, 0.55, 0.14])  # finial
    return B

if __name__ == "__main__":
    B = build()
    write_model(REF, "Roundup Central School", GERS, B,
        [0.81, 0.70, 0.53, 1], [0.30, 0.29, 0.28, 1], [0.18, 0.22, 0.27, 1],
        EAVE, TOTAL,
        "Manual bespoke TEXT ONLY (Photos PDF not digitized). 1911-13 two-story "
        "quarry-faced sandstone, low hipped roof wide eaves eave 8.6m ridge 11.8m "
        "estimated (Overture ML 6.08m rejected), Mission parapets over N+S entries, "
        "arched stair windows, wood bell tower with flared pyramidal cap 15.0m on "
        "south slope, corbelled chimney north slope. Footprint is merged complex "
        "incl 1962+1974 additions - model is main school only 41.5x15.4m on south "
        "edge (major mismatch flagged). No generator, no photo textures.",
        texture="ashlar")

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
        _repo / "models/montana/by-gers/f2993d1c-39f3-4fab-a838-d9c1ddea70dc/model.gltf",
        _here.parent / "models-by-gers/f2993d1c-39f3-4fab-a838-d9c1ddea70dc.gltf",
        _repo / "public/models/montana/07001243.gltf",
        _here / "model.gltf",
        _here / "07001243.gltf",
        _here / "f2993d1c-39f3-4fab-a838-d9c1ddea70dc.gltf",
    ]
    _existing = [p for p in _cands if p.exists() and p.name != "candidate.gltf"]
    if not _existing:
        raise RuntimeError("county-package candidate: 07001243 wrote no model to any known legacy path: "
                           + ", ".join(str(p) for p in _cands))
    _src = max(_existing, key=lambda p: p.stat().st_mtime)
    if _time.time() - _src.stat().st_mtime > 3600:
        raise RuntimeError(f"county-package candidate: 07001243 freshest legacy model is stale "
                           f"({(_time.time()-_src.stat().st_mtime)/60:.0f} min old): {_src}")
    _sh.copyfile(_src, _here / "candidate.gltf")
    print("candidate.gltf <-", _src)
_county_package_candidate()
