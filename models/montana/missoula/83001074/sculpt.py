#!/usr/bin/env python3
"""MANUAL bespoke: Sterling, Fred T., House (83001074), Missoula, 1912, A.J. Gibson.
Read nomination S7 + Photos pp.1,3,5,7,9,11 (captions even pp.).
Evidence: two-story bungalow; rock-faced ashlar foundation w/ basement windows;
main story amber-rose brick veneer; second floor/attic half-timbered beige stucco;
west front three-pane plate glass either side of large covered porch, oak entrance,
stepped partial walls flanking wooden steps; hip roof, four gabled dormers w/
exposed rafter ends, red-toned asphalt shingles; porte-cochere on north half-drive,
side porch closed in; east dining doors to square patio now closed-in music room;
two exterior stepped chimneys w/ corbelled tops (south three-flue); sleeping porch
glassed in; leaded top lights throughout.
Photos: p.5/p.7 west front - gabled entry porch right-of-centre, porte-cochere
gabled canopy at north (left), big half-timbered front dormer, paired upper windows
between dark timbers, brick ground floor; p.11 south - long stucco upper, brick
lower, central dormer; p.9 east - 1-storey enclosed east range, tall chimney;
p.1/p.3 rear three-quarter views, two tall chimneys.
Footprint (OSM, 25.9x19.0m): complex polygon incl. west porch strip, south wing,
east enclosed-patio range and north porte-cochere strip. Massing subdivided by
hand inside that polygon (split inferred, flagged); heights Overture eave 6.25 /
total 9.43 kept. Local x=east, y=north, centroid origin.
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
 {'gersId':'c2ca611e-16f5-4743-9f26-8d090f27f3f3','version':2,
  'outline':[[-113.9953596,46.8587746],[-113.9954155,46.8587746],[-113.9954156,46.8587055],[-113.995355,46.8587055],[-113.9953551,46.8586695],[-113.9952119,46.8586694],[-113.9952118,46.8587148],[-113.9950754,46.8587146],[-113.9950753,46.8587507],[-113.9950969,46.8587507],[-113.9950968,46.8587827],[-113.9951632,46.8587827],[-113.9951632,46.8588092],[-113.9952235,46.8588092],[-113.9952235,46.858841],[-113.9953175,46.858841],[-113.9953176,46.8588083],[-113.9953596,46.8588083],[-113.9953596,46.8587746]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "83001074", "c2ca611e-16f5-4743-9f26-8d090f27f3f3"
EAVE, TOTAL = 6.25, 9.43

def build():
    pts, b = footprint(GERS); B = Builder(pts); g = B.g
    # --- main 2-storey L: central/north block A + south wing B-wing
    # A x[-7.6,7.3] y[-3.9,6.5]; south wing x[-7.3,3.6] y[-8.9,-3.9]
    blocks = [(-7.6, 7.3, -3.9, 6.5), (-7.3, 3.6, -8.9, -3.9)]
    faces = {}  # named exterior segments (a,b)
    faces["west"]  = ([-7.6, -8.9], [-7.6, 6.5])    # front, long N-S (approx; south wing face x-7.3)
    faces["south"] = ([-7.3, -8.9], [3.6, -8.9])
    faces["se_step"] = ([3.6, -8.9], [3.6, -3.9])   # notch face east of south wing
    faces["north"] = ([7.3, 6.5], [-7.6, 6.5])
    faces["east"]  = ([7.3, -3.9], [7.3, 6.5])
    for (x0, x1, y0, y1) in blocks:
        for a, bb in [([x0, y0], [x1, y0]), ([x1, y0], [x1, y1]),
                      ([x1, y1], [x0, y1]), ([x0, y1], [x0, y0])]:
            B.wall(a, bb, 0.75, "trim", 0, 0.04)          # ashlar foundation band
            B.wall(a, bb, 3.25, "wall", 0.75, 0)          # amber-rose brick main story
            B.wall(a, bb, EAVE, "trim", 3.25, 0.03)       # beige stucco upper (slight jetty)
            B.strip(a, bb, 3.18, 3.38, "accent", 0.09)    # dark timber sill band
            B.strip(a, bb, EAVE - 0.18, EAVE, "accent", 0.10)  # eaves timber
    # half-timber verticals on upper storey, west/south/north (photo p.5,7,11)
    for name, n in [("west", 9), ("south", 7), ("north", 9), ("east", 6)]:
        a, bb = faces[name]
        for i in range(n + 1):
            B.rect(a, bb, i / n, 0.20, 3.38, EAVE - 0.18, mat="accent", trim=False, mullions=0)
    # hip roof over main L bounding box, red-toned shingles; ridge E-W
    # custom single hip over L-plan (twin rectangular hips read as two roofs vs photos)
    NW,NE,EN,ST,SE,SW = (-8.1,7.0),(7.8,7.0),(7.8,-4.4),(4.1,-4.4),(4.1,-9.4),(-7.8,-9.4)
    RA,RB = (-2.0,0.8),(2.5,0.8)  # short E-W ridge
    B.roof_quad("roof",(list(NW),EAVE),(list(NE),EAVE),(list(RB),TOTAL),(list(RA),TOTAL))
    B.roof_quad("roof",(list(SW),EAVE),(list(NW),EAVE),(list(RA),TOTAL),(list(RA),TOTAL))
    B.roof_quad("roof",(list(SE),EAVE),(list(SW),EAVE),(list(RA),TOTAL),(list(RA),TOTAL))
    B.roof_quad("roof",(list(ST),EAVE),(list(SE),EAVE),(list(RA),TOTAL),(list(RB),TOTAL))
    B.roof_quad("roof",(list(EN),EAVE),(list(ST),EAVE),(list(RB),TOTAL),(list(RB),TOTAL))
    B.roof_quad("roof",(list(NE),EAVE),(list(EN),EAVE),(list(RB),TOTAL),(list(RB),TOTAL))
    # exposed rafter ends under west/south eaves
    for name in ("west", "south"):
        a, bb = faces[name]
        L = math.hypot(bb[0]-a[0], bb[1]-a[1]); n = int(L / 0.85)
        for i in range(n):
            B.rect(a, bb, (i + .5) / n, 0.13, EAVE - 0.42, EAVE - 0.05, mat="accent", trim=False, mullions=0)
    # --- four gabled dormers (W large half-timbered, S, N, E smaller)
    def dormer_west(yc, w=3.4):
        B.box("trim", -8.15, -6.2, yc - w/2, yc + w/2, 6.0, 7.85)
        B.gable(-8.35, -6.0, yc - w/2, yc + w/2, 7.85, 9.05, axis="x", mat="roof", over=0.18, gable_mat="trim")
        f = ([-8.15, yc - w/2], [-8.15, yc + w/2])
        for t in (0.28, 0.5, 0.72):
            B.rect(f[0], f[1], t, 0.62, 6.55, 7.65, mullions=0)
        for t in (0.08, 0.5, 0.92):  # timber studs + round ornaments (photo-synthesis)
            B.rect(f[0], f[1], t, 0.16, 6.1, 7.85, mat="accent", trim=False, mullions=0)
        B.disc(f[0], f[1], 0.5, 0.42, 8.25, mat="accent", ring=False)
    def dormer_side(xc, yface, sign, w=2.4):  # south sign=-1, north +1
        y0, y1 = (yface - 0.55, yface + 1.5) if sign < 0 else (yface - 1.5, yface + 0.55)
        B.box("trim", xc - w/2, xc + w/2, y0, y1, 6.0, 7.7)
        B.gable(xc - w/2, xc + w/2, y0, y1, 7.7, 8.75, axis="y", mat="roof", over=0.16, gable_mat="trim")
        f = ([xc - w/2, yface + sign*0.55], [xc + w/2, yface + sign*0.55])
        if sign > 0: f = (f[1], f[0])
        for t in (0.32, 0.68):
            B.rect(f[0], f[1], t, 0.6, 6.5, 7.5, mullions=0)
    dormer_west(-1.2)                 # front dormer above porch (p.5)
    dormer_side(-1.8, -8.9, -1)       # south dormer (p.11)
    dormer_side(1.5, 6.5, +1)         # north dormer
    # east dormer
    B.box("trim", 5.6, 7.85, 0.2, 2.6, 6.0, 7.7)
    B.gable(5.4, 8.05, 0.2, 2.6, 7.7, 8.75, axis="x", mat="roof", over=0.16, gable_mat="trim")
    ef = ([7.85, 2.6], [7.85, 0.2])
    for t in (0.32, 0.68):
        B.rect(ef[0], ef[1], t, 0.6, 6.5, 7.5, mullions=0)
    # --- west front fenestration: plate glass either side of porch, paired upper
    w = faces["west"]
    def tw(y): return (y + 8.9) / 15.4
    for y in (-6.9, 3.9):   # three-pane plate glass, leaded top (mullions+transom band)
        B.rect(w[0], w[1], tw(y), 2.7, 1.15, 3.0, mullions=2)
        B.rect(w[0], w[1], tw(y), 2.7, 2.62, 3.0, mat="trim", trim=False, mullions=3)
    for y in (-7.2, -4.9, 1.6, 4.3):  # upper paired windows between timbers
        B.rect(w[0], w[1], tw(y), 1.55, 3.95, 5.75, mullions=1)
    for y in (-6.9, -1.2, 3.9):       # basement muntined windows in ashlar
        B.rect(w[0], w[1], tw(y), 1.5, 0.18, 0.68, mullions=2)
    # --- large covered entry porch, west, right-of-centre (south of centre)
    # footprint west strip x[-11.88,-7.6] y[-4.95,2.69]; porch proper y[-4.6,0.4]
    py0, py1 = -4.6, 0.4
    B.box("trim", -11.7, -7.6, py0, py1, 0, 0.55)                    # porch deck/base
    for yy in (py0 + 0.25, -2.1, py1 - 0.25):                        # porch posts
        B.column(-11.35, yy, 0.55, 3.15, r=0.17, square=True, mat="accent")
    for yy in (py0 + 0.1, py1 - 0.1):                                # stepped partial cheek walls
        B.box("wall", -11.7, -9.6, yy - 0.18, yy + 0.18, 0.55, 1.35)
        B.box("wall", -9.6, -8.2, yy - 0.18, yy + 0.18, 0.55, 1.0)
    B.gable(-11.95, -7.45, py0 - 0.25, py1 + 0.25, 3.15, 4.35, axis="x",
            mat="roof", over=0.22, gable_mat="trim")                  # gabled porch roof (p.7)
    pf = ([-11.95, py0 - 0.25], [-11.95, py1 + 0.25])
    B.rect(pf[0], pf[1], 0.5, 3.6, 3.35, 3.6, mat="accent", trim=False, mullions=4)  # porch frieze/timbers
    B.door(w[0], w[1], tw(-2.1), w=1.25, h0=0.55, h1=2.85, double=False, transom=True)  # oak entrance
    B.steps(w[0], w[1], tw(-2.1), w=2.2, top=0.55, n=3)
    # steps actually descend west from porch deck edge
    sf = ([-11.7, py0], [-11.7, py1])
    B.steps(sf[0], sf[1], 0.5, w=2.2, top=0.55, n=3)
    # --- porte-cochere, north half-drive: open gabled canopy x[-4.4,2.7] y[6.5,10.03]
    for xx in (-4.15, -0.85, 2.45):
        B.column(xx, 9.7, 0, 3.0, r=0.16, square=True, mat="accent")
    for xx in (-4.15, 2.45):
        B.column(xx, 7.0, 0, 3.0, r=0.16, square=True, mat="accent")
    B.gable(-4.65, 2.95, 6.35, 10.25, 3.0, 3.95, axis="y", mat="roof", over=0.25, gable_mat="trim")
    nf = faces["north"]
    B.door(nf[0], nf[1], 0.62, w=1.1, h0=0.15, h1=2.6, transom=False)  # closed-in side porch door zone
    for t in (0.18, 0.38, 0.82):
        B.rect(nf[0], nf[1], t, 1.45, 3.95, 5.75, mullions=1)
    B.rect(nf[0], nf[1], 0.15, 2.2, 1.15, 2.95, mullions=2)
    for t in (0.38, 0.82):
        B.rect(nf[0], nf[1], t, 1.9, 1.15, 2.95, mullions=2)  # north ground plate glass
    # --- east enclosed patio / music room range (1 storey, brick + glass)
    B.box("wall", 7.3, 13.9, -3.9, 0.05, 0, 3.05)
    B.box("wall", 7.3, 12.35, 0.05, 3.55, 0, 3.05)
    B.hip(7.3, 13.9, -3.9, 3.55, 3.05, 4.15, inset=2.6, mat="roof", over=0.3)
    eastf = ([13.9, -3.9], [13.9, 0.05])
    for t in (0.3, 0.7):
        B.rect(eastf[0], eastf[1], t, 1.7, 0.9, 2.7, mullions=2)   # stained-glass end windows
    sf2 = ([7.3, -3.9], [13.9, -3.9])
    for t in (0.25, 0.55, 0.85):
        B.rect(sf2[0], sf2[1], t, 1.6, 0.95, 2.7, mullions=1)
    nf2 = ([12.35, 3.55], [7.3, 3.55])
    for t in (0.3, 0.7):
        B.rect(nf2[0], nf2[1], t, 1.5, 0.95, 2.7, mullions=1)
    # glassed sleeping porch, upper north-east (band of windows under eave)
    B.rect(nf[0], nf[1], 0.30, 3.4, 4.1, 5.9, mullions=3)
    # --- south + east upper/lower windows
    s = faces["south"]
    for t in (0.22, 0.52, 0.82):
        B.rect(s[0], s[1], t, 1.5, 3.95, 5.75, mullions=1)
        B.rect(s[0], s[1], t, 1.7, 1.1, 2.95, mullions=2)
    e = faces["east"]
    for t in (0.72, 0.9):
        B.rect(e[0], e[1], t, 1.4, 3.95, 5.7, mullions=1)
    # --- two exterior stepped chimneys, corbelled tops (south three-flue + north)
    def chimney(x, y):
        B.box("wall", x - 0.44, x + 0.44, y - 0.34, y + 0.34, 0, 5.2)
        B.box("wall", x - 0.37, x + 0.37, y - 0.30, y + 0.30, 5.2, 8.4)
        B.box("wall", x - 0.32, x + 0.32, y - 0.27, y + 0.27, 8.4, 9.95)
        B.box("trim", x - 0.42, x + 0.42, y - 0.36, y + 0.36, 9.85, 10.08)  # corbel cap
    chimney(1.8, -9.15)    # south exterior stack (p.11 right / p.1)
    chimney(4.6, 6.75)     # north/east stack (p.5 right, p.9 tall stack)
    return B

if __name__ == "__main__":
    B = build()
    write_model(REF, "Sterling, Fred T., House", GERS, B,
        [0.60, 0.35, 0.27, 1], [0.40, 0.24, 0.19, 1], [0.23, 0.16, 0.12, 1],
        EAVE, TOTAL,
        "Manual bespoke from S7+Photos pp.1,3,5,7,9,11 viewed. Amber-rose brick main story, "
        "beige stucco half-timbered upper, ashlar foundation, hip roof red-toned shingles, "
        "four gabled dormers, gabled west entry porch, north porte-cochere canopy, east "
        "enclosed patio/music-room range, two stepped corbelled chimneys. Eave/total "
        "Overture 6.25/9.43m kept (chimney caps 10.08m above ridge per photos). Footprint "
        "polygon subdivided by hand (porch/porte/patio split inferred, flagged). "
        "No generator, no photo textures.", texture="brick")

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
        _repo / "models/montana/by-gers/c2ca611e-16f5-4743-9f26-8d090f27f3f3/model.gltf",
        _here.parent / "models-by-gers/c2ca611e-16f5-4743-9f26-8d090f27f3f3.gltf",
        _repo / "public/models/montana/83001074.gltf",
        _here / "model.gltf",
        _here / "83001074.gltf",
        _here / "c2ca611e-16f5-4743-9f26-8d090f27f3f3.gltf",
    ]
    _existing = [p for p in _cands if p.exists() and p.name != "candidate.gltf"]
    if not _existing:
        raise RuntimeError("county-package candidate: 83001074 wrote no model to any known legacy path: "
                           + ", ".join(str(p) for p in _cands))
    _src = max(_existing, key=lambda p: p.stat().st_mtime)
    if _time.time() - _src.stat().st_mtime > 3600:
        raise RuntimeError(f"county-package candidate: 83001074 freshest legacy model is stale "
                           f"({(_time.time()-_src.stat().st_mtime)/60:.0f} min old): {_src}")
    _sh.copyfile(_src, _here / "candidate.gltf")
    print("candidate.gltf <-", _src)
_county_package_candidate()
