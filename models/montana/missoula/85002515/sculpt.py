#!/usr/bin/env python3
"""MANUAL bespoke: Prescott, Clarence R., House (85002515), Missoula, 1898.
Read Section 7 + Photos pp.1,3,5,7,9,11,13,15,17 (11/13/15 = stone shed,
privy, garage outbuildings; 17 setting). Evidence: '"L"-shaped,
two-and-one-half story wood frame residence... uncoursed stone foundation...
hip roof with intersecting gables in each facade facing north, south, east
and west'; Queen Anne/Neo-Classical; wide clapboard, wood shingles in
gables; decorative string course at top of 1st-floor and below 2nd-story
windows; rear frame shed-roof vestibule; 'hip roof porch... wraps fully
around the north and west (front) facades', round Doric columns on square
paneled piers, railing square balusters, lattice, denticulated cornice;
west portico double columns each side of formal entrance; 1/1 sash, 2nd
floor main facade doubled, attic tripled separated by shingled round
columns, scalloped trim, small semicircular attic window; bay windows
north and south; two corbeled brick chimneys, cedar shingle roof.
Photos: p.1/3 west front steep gable, triple attic + semicircular window,
paired 2nd, wraparound porch, tall chimney; p.3 north bay; p.5 east gable
+ rear shed vestibule; p.7 south 2-story bay with gable, east gable, rear
vestibule, dark string courses.
FOOTPRINT FLAG: OSM rectangle 18.5x9.0m E-W, no L notch/porch/bay detail.
Model fits inside it: main house x[-6.2,9.24] y[-4.51,2.6] + NE wing
x[2.5,9.24] y[2.6,4.51] (L), porch L west strip x[-9.24,-6.2] + north
strip y[2.6,4.51] x[-9.24,2.5]. Bays protrude slightly beyond N/S edges
(photo/text; OSM simplified). Site outbuildings (stone shed E, garage NE,
privy) NOT modeled - separate buildings outside footprint.
Heights: 2.5 story, eave 6.3, intersecting gable peaks 10.0, chimneys
11.0 by photo proportion; Overture height null, manifest area-default
total 8.92 too low for steep gables (flagged). Confidence low/provisional
match in manifest - name in OSM footprint supports identity.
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
 {'gersId':'eee6f413-02d5-416e-85c4-163d35225910','version':1,
  'outline':[[-113.9810838,46.8615216],[-113.9810838,46.86144],[-113.9808411,46.86144],[-113.9808411,46.8615216],[-113.9810838,46.8615216]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "85002515", "eee6f413-02d5-416e-85c4-163d35225910"
EAVE, PEAK = 6.3, 10.0

def build():
    pts, b = footprint(GERS); B = Builder(pts); g = B.g
    # main house + NE wing (L plan inside footprint rectangle)
    blocks = [(-6.2, 9.24, -4.51, 2.6), (2.5, 9.24, 2.6, 4.51)]
    for (x0, x1, y0, y1) in blocks:
        for seg in [([x0, y0], [x1, y0]), ([x1, y0], [x1, y1]),
                    ([x1, y1], [x0, y1]), ([x0, y1], [x0, y0])]:
            B.wall(seg[0], seg[1], EAVE, "wall")
            B.strip(seg[0], seg[1], 0, 0.55, "trim", 0.06)      # stone foundation
            B.strip(seg[0], seg[1], 3.05, 3.28, "accent", 0.09)  # string courses
            B.strip(seg[0], seg[1], 5.75, 5.98, "accent", 0.09)
            B.strip(seg[0], seg[1], EAVE - 0.22, EAVE, "trim", 0.12)
    # hip roof main + intersecting gables W/E (ridge E-W) and N/S over bays
    B.hip(-6.2, 9.24, -4.51, 4.51, EAVE, 9.0, inset=4.2, mat="roof", over=0.4)
    B.gable(-6.2, 1.2, -4.51, 2.6, EAVE, PEAK, axis="x", mat="roof", over=0.35,
            gable_mat="wall")   # west front gable
    B.gable(4.2, 9.24, -4.51, 4.51, EAVE, 9.7, axis="x", mat="roof", over=0.35,
            gable_mat="wall")   # east gable
    B.gable(3.4, 7.4, -0.5, 4.51, EAVE, 9.3, axis="y", mat="roof", over=0.35,
            gable_mat="wall")   # north gable
    B.gable(2.8, 6.8, -4.51, 0.5, EAVE, 9.3, axis="y", mat="roof", over=0.35,
            gable_mat="wall")   # south gable over bay
    # west front facade: paired 2nd, triple attic, semicircular window, door
    wf = ([-6.2, 2.6], [-6.2, -4.51])   # north->south so outward = west
    for t in (0.42, 0.58):
        B.rect(wf[0], wf[1], t, 0.95, 3.9, 5.6, mullions=0)
    for t in (0.38, 0.5, 0.62):
        B.rect(wf[0], wf[1], t, 0.8, 6.9, 8.1, mullions=0)
    B.arch(wf[0], wf[1], 0.5, 0.55, 8.55, 9.35)     # semicircular attic light
    B.door(wf[0], wf[1], 0.5, w=1.25, h0=0.6, h1=2.85, transom=True)
    for t in (0.2, 0.8):
        B.rect(wf[0], wf[1], t, 0.95, 1.15, 2.75, mullions=0)
    # east facade: paired attic + 2nd windows
    ef = ([9.24, -4.51], [9.24, 4.51])
    for t in (0.42, 0.58):
        B.rect(ef[0], ef[1], t, 0.9, 3.9, 5.6, mullions=0)
        B.rect(ef[0], ef[1], t, 0.8, 6.8, 7.9, mullions=0)
        B.rect(ef[0], ef[1], t, 0.95, 1.15, 2.75, mullions=0)
    # north facade windows + bay; south facade windows + 2-story bay
    nf = ([2.5, 4.51], [9.24, 4.51])
    for t in (0.15, 0.85):
        B.rect(nf[0], nf[1], t, 0.95, 3.9, 5.6, mullions=0)
        B.rect(nf[0], nf[1], t, 0.95, 1.15, 2.75, mullions=0)
    sf = ([9.24, -4.51], [-6.2, -4.51])
    for t in (0.12, 0.72, 0.9):
        B.rect(sf[0], sf[1], t, 0.95, 3.9, 5.6, mullions=0)
        B.rect(sf[0], sf[1], t, 0.95, 1.15, 2.75, mullions=0)
    def bay(cx, cy, facing):
        # angled bay approximated as shallow box + 3 window faces, 2 stories
        if facing > 0:
            B.box("wall", cx - 1.5, cx + 1.5, cy, cy + 0.75, 0, 6.05)
            seg = ([cx - 1.5, cy + 0.75], [cx + 1.5, cy + 0.75])
        else:
            B.box("wall", cx - 1.5, cx + 1.5, cy - 0.75, cy, 0, 6.05)
            seg = ([cx + 1.5, cy - 0.75], [cx - 1.5, cy - 0.75])
        for t in (0.22, 0.5, 0.78):
            B.rect(seg[0], seg[1], t, 0.8, 1.15, 2.8, mullions=0)
            B.rect(seg[0], seg[1], t, 0.8, 3.9, 5.6, mullions=0)
        B.strip(seg[0], seg[1], 3.05, 3.28, "accent", 0.09)
    bay(5.4, 4.51, 1); bay(4.8, -4.51, -1)
    B.rect([3.4, 4.51], [7.4, 4.51], 0.5, 0.8, 6.9, 8.0, mullions=0)   # N gable attic
    B.rect([6.8, -4.51], [2.8, -4.51], 0.5, 0.8, 6.9, 8.0, mullions=0)  # S gable attic
    # main-block north wall behind porch: windows seen through colonnade
    mnf = ([-6.2, 2.6], [2.5, 2.6])
    for t in (0.18, 0.42, 0.66, 0.9):
        B.rect(mnf[0], mnf[1], t, 0.95, 1.15, 2.75, mullions=0)
        B.rect(mnf[0], mnf[1], t, 0.95, 3.9, 5.6, mullions=0)
    # rear (east) shed-roof vestibule, photo p.5/7 (protrudes past footprint)
    B.box("wall", 9.24, 10.5, -1.6, 0.6, 0, 2.7)
    B.roof_quad("roof", ([9.1, -1.8], 3.25), ([9.1, 0.8], 3.25),
                ([10.65, 0.8], 2.65), ([10.65, -1.8], 2.65))
    B.door([10.5, -1.6], [10.5, 0.6], 0.5, w=1.0, h0=0.15, h1=2.3, transom=False)
    # --- wraparound porch: west + north L, deck, Doric columns on piers ---
    B.box("trim", -9.24, -6.2, -4.51, 4.51, 0, 0.55)     # west deck
    B.box("trim", -9.24, 2.5, 2.6, 4.51, 0, 0.55)        # north deck
    # lattice skirt
    for seg in [([-9.24, -4.51], [-9.24, 4.51]), ([-9.24, 4.51], [2.5, 4.51]),
                ([-9.24, -4.51], [-6.2, -4.51])]:
        B.strip(seg[0], seg[1], 0.05, 0.5, "accent", 0.04)
    cols = []
    for yy in (-4.25, -2.6, -0.95, 0.7, 2.35, 4.25): cols.append((-8.95, yy))
    for xx in (-7.3, -5.4, -3.5, -1.6, 0.3, 2.2): cols.append((xx, 4.25))
    for (cx, cy) in cols:
        B.box("trim", cx - 0.24, cx + 0.24, cy - 0.24, cy + 0.24, 0.55, 1.25)  # pier
        B.column(cx, cy, 1.25, 3.25, r=0.13, mat="trim")                       # Doric
    # railing: top rail + balusters between columns (west & north edges)
    def railing(a, b):
        B.strip(a, b, 1.18, 1.32, "trim", 0.02)
        import math
        L = math.hypot(b[0]-a[0], b[1]-a[1]); n = max(2, int(L / 0.55))
        for i in range(n + 1):
            t = i / n
            B.rect(a, b, t, 0.07, 0.6, 1.18, mat="trim", trim=False, mullions=0)
    railing([-8.95, -4.25], [-8.95, -1.75]); railing([-8.95, -0.15], [-8.95, 4.25])
    railing([-8.95, 4.25], [2.2, 4.25])
    # porch hip roofs (two slabs forming L) + denticulated cornice strip
    B.hip(-9.45, -6.0, -4.72, 4.72, 3.35, 4.25, inset=1.5, mat="roof", over=0.12)
    B.hip(-9.45, 2.7, 2.4, 4.72, 3.35, 4.25, inset=1.0, mat="roof", over=0.12)
    for seg in [([-9.4, -4.65], [-9.4, 4.65]), ([-9.4, 4.65], [2.6, 4.65])]:
        B.strip(seg[0], seg[1], 3.08, 3.35, "trim", 0.05)
    # west portico pediment + double columns flanking entrance steps
    for cy in (-1.75, -1.35, 0.15, 0.55):
        B.column(-8.95, cy, 0.55, 3.3, r=0.12, mat="trim")
    g.triangle("trim", P([-9.55, -2.1], 3.35), P([-9.55, 0.9], 3.35),
               P([-9.55, -0.6], 4.35))
    B.steps([-9.24, -1.6], [-9.24, 0.4], 0.5, w=2.0, top=0.55, n=3)
    # two corbeled brick chimneys
    B.chimney(0.5, -0.9, 7.5, 11.0, w=0.8, mat="accent")
    B.chimney(7.6, 1.2, 7.2, 10.6, w=0.8, mat="accent")
    return B

if __name__ == "__main__":
    B = build()
    write_model(REF, "Prescott, Clarence R., House", GERS, B,
                [0.93, 0.89, 0.80, 1], [0.33, 0.31, 0.29, 1],
                [0.28, 0.24, 0.22, 1], EAVE, 11.0,
                "Manual bespoke from Section 7 + Photos pp.1,3,5,7,9 viewed "
                "(outbuildings pp.11,13,15 not modeled). L-shaped 2.5-story "
                "clapboard, eave 6.3m, hip + intersecting W/E/N/S gables to "
                "10.0m, shingled gables, string courses, wraparound N+W porch "
                "with Doric columns/piers/railing/lattice, west portico, N+S "
                "bays, triple attic + semicircular window, 2 brick chimneys "
                "to 11.0m. OSM rectangle footprint simplified (flagged). "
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
        _repo / "models/montana/by-gers/eee6f413-02d5-416e-85c4-163d35225910/model.gltf",
        _here.parent / "models-by-gers/eee6f413-02d5-416e-85c4-163d35225910.gltf",
        _repo / "public/models/montana/85002515.gltf",
        _here / "model.gltf",
        _here / "85002515.gltf",
        _here / "eee6f413-02d5-416e-85c4-163d35225910.gltf",
    ]
    _existing = [p for p in _cands if p.exists() and p.name != "candidate.gltf"]
    if not _existing:
        raise RuntimeError("county-package candidate: 85002515 wrote no model to any known legacy path: "
                           + ", ".join(str(p) for p in _cands))
    _src = max(_existing, key=lambda p: p.stat().st_mtime)
    if _time.time() - _src.stat().st_mtime > 3600:
        raise RuntimeError(f"county-package candidate: 85002515 freshest legacy model is stale "
                           f"({(_time.time()-_src.stat().st_mtime)/60:.0f} min old): {_src}")
    _sh.copyfile(_src, _here / "candidate.gltf")
    print("candidate.gltf <-", _src)
_county_package_candidate()
