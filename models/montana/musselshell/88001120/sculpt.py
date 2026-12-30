#!/usr/bin/env python3
"""MANUAL bespoke: St. Benedict's Catholic School (88001120), Roundup.
Read nomination S7 + Photos pp.1,3,5,7,9 (captions 2,4,6,8,10).
Evidence: two-story buff brick, full daylight basement, basically rectangular,
facade symmetrically 3 bays central bay (text: recessed slightly; photos show
it projecting slightly with raised parapet -- photo followed, flagged),
concrete belt course at 1st-floor sill, belt at 2nd-floor lintel defining
parapet, concrete coping, flat roof, one large off-center chimney, brick
crosses above main/side entries, name panel over central entry, wooden
6-over-1 windows in 3-3-3 facade pattern, central entry concrete steps,
6-light pointed-arch transom over double 12-light doors in brick architrave
flanked by narrow 6-over-1 units, 3 sets 6-over-12 fixed above entry,
north side entry double 12-light doors + 15/9-light pairs above, basement
door east rear, end walls 4 evenly spaced 6-over-6 both floors, rear east
only 2 windows, basement smaller 3-over-1 rhythm, header-brick sills/lintels
darker buff, ceilings basement 9ft / floors 12ft, wooden board-and-batten
shed east side noncontributing.
Footprint (OSM w333933840): main block x-6.7..3.5, y-11.4..11.4 (10.2x22.8m)
plus east protrusion x3.5..7.2,y-9.2..9.0 = the noncontributing shed, modeled
low and labeled. Heights: parapet 10.0m from ceiling heights+photo proportion;
Overture ML height 5.29m rejected (about one story+basement), flagged.
Plan coords x=east,y=north. West facade x=-6.7, north end y=11.4.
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
 {'gersId':'4fa346df-811b-4ed0-a1ef-d4f2281252cd','version':2,
  'outline':[[-108.5430228,46.4466879],[-108.5431596,46.4466879],[-108.5431569,46.4464846],[-108.5430308,46.4464791],[-108.5430282,46.4464994],[-108.5429773,46.4465018],[-108.5429773,46.4466663],[-108.5430255,46.4466658],[-108.5430228,46.4466879]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "88001120", "4fa346df-811b-4ed0-a1ef-d4f2281252cd"
PARAPET = 10.0

def build():
    pts, b = footprint(GERS); B = Builder(pts); g = B.g
    B.c = (-1.6, 0.0)  # main block centre for outward normals
    XW, XE, YS, YN = -6.7, 3.5, -11.4, 11.4
    # main walls: west wings + projecting central bay, ends, rear
    faces = {
        "westS": ([XW, YS], [XW, -3.8]), "westN": ([XW, 3.8], [XW, YN]),
        "central": ([-7.05, -3.8], [-7.05, 3.8]),
        "centS": ([-7.05, -3.8], [XW, -3.8]), "centN": ([XW, 3.8], [-7.05, 3.8]),
        "north": ([XW, YN], [XE, YN]), "south": ([XE, YS], [XW, YS]),
        "rear": ([XE, YN], [XE, YS]),
    }
    for name, (a, bb) in faces.items():
        h = 10.35 if name in ("central", "centS", "centN") else PARAPET
        B.wall(a, bb, h, "wall", 0, 0)
        B.strip(a, bb, 0, 0.35, "trim", 0.05)          # concrete base
        if name != "rear":
            B.strip(a, bb, 1.82, 2.02, "trim", 0.09)   # belt at 1st sill
        B.strip(a, bb, 8.78, 8.98, "trim", 0.09)       # belt defining parapet
        B.strip(a, bb, h - 0.22, h, "trim", 0.07)      # concrete coping
    # flat roof slab behind parapet
    g.quad("roof", P([XW, YS], 9.55), P([XE, YS], 9.55), P([XE, YN], 9.55),
           P([XW, YN], 9.55), u=5, v=8, normal=[0, 1, 0])
    # corner piers on west facade (photo: slightly projecting corners)
    for y in (-11.15, 11.15):
        B.box("wall", XW - 0.18, XW + 0.25, y - 0.32, y + 0.32, 0, PARAPET)
    def win(face, t, w=1.18, h0=2.15, h1=4.75):
        B.rect(face[0], face[1], t, w, h0, h1, mullions=1)
    # west wings: 3 windows per wing per floor + basement rhythm
    for name in ("westS", "westN"):
        f = faces[name]
        for t in (0.18, 0.5, 0.82):
            win(f, t); win(f, t, h0=5.95, h1=8.55)
            B.rect(f[0], f[1], t, 0.95, 0.55, 1.65, mullions=1)  # basement 3/1
    # central bay: entry, flanking narrow units, fixed sets above, panel, cross
    f = faces["central"]
    B.arch(f[0], f[1], 0.5, 2.1, 4.55, 5.65)                    # pointed transom
    B.door(f[0], f[1], 0.5, w=1.9, h0=1.95, h1=4.55, double=True, transom=False)
    B.steps(f[0], f[1], 0.5, w=2.8, top=1.95, n=7)
    for yy in (-1.55, 1.55):  # concrete cheek walls (photo p.3)
        B.box("trim", -9.3, -7.0, yy - 0.14, yy + 0.14, 0, 1.15)
    for t in (0.16, 0.84):
        B.rect(f[0], f[1], t, 0.62, 2.15, 4.75, mullions=0)
        B.rect(f[0], f[1], t, 0.85, 0.55, 1.65, mullions=0)
    for t in (0.28, 0.5, 0.72):                                  # 6-over-12 fixed
        B.rect(f[0], f[1], t, 1.15, 6.05, 8.55, mullions=2)
    B.rect(f[0], f[1], 0.5, 3.4, 5.72, 5.98, mat="trim", trim=False, mullions=0)  # name panel
    B.rect(f[0], f[1], 0.5, 0.16, 9.15, 9.95, mat="trim", trim=False, mullions=0)  # brick cross
    B.rect(f[0], f[1], 0.5, 0.62, 9.55, 9.71, mat="trim", trim=False, mullions=0)
    # end walls: 4 evenly spaced windows both floors + basement
    for name in ("north", "south"):
        f = faces[name]
        for i, t in enumerate((0.14, 0.38, 0.62, 0.86)):
            if name == "north" and i == 0:
                continue  # side entry bay (below)
            win(f, t); win(f, t, h0=5.95, h1=8.55)
            B.rect(f[0], f[1], t, 0.95, 0.55, 1.65, mullions=1)
    # north side entry (text): double doors, stair windows above, cross.
    # NOTE photo p.7 north elevation reads as 4 plain windows; placement at
    # west end of north wall is the text-led reading, flagged in REVIEW.
    f = faces["north"]
    B.door(f[0], f[1], 0.14, w=1.7, h0=1.95, h1=4.5, double=True, transom=False)
    B.steps(f[0], f[1], 0.14, w=2.4, top=1.95, n=7)
    for t in (0.09, 0.19):
        B.rect(f[0], f[1], t, 0.72, 5.95, 8.55, mullions=1)     # 15/9-light pair
    B.rect(f[0], f[1], 0.14, 0.15, 4.75, 5.5, mat="trim", trim=False, mullions=0)
    B.rect(f[0], f[1], 0.14, 0.55, 5.12, 5.27, mat="trim", trim=False, mullions=0)
    # south basement door near east corner (photo p.1)
    B.door(faces["south"][0], faces["south"][1], 0.10, w=0.95, h0=0.1, h1=1.75,
           transom=False)
    # rear east: only two windows + basement door (photo p.9)
    f = faces["rear"]
    for t in (0.62, 0.72):
        B.arch(f[0], f[1], t, 0.95, 5.6, 8.1)
        B.rect(f[0], f[1], t, 0.85, 0.45, 1.5, mullions=0)
    B.door(f[0], f[1], 0.5, w=1.0, h0=0.1, h1=2.1, transom=False)
    # large off-center chimney on flat roof
    B.chimney(-0.5, 4.5, 9.4, 11.3, w=1.1)
    # noncontributing board-and-batten shed, east side (footprint protrusion)
    B.c = (5.35, -0.1)
    shed = [([XE, -9.2], [7.2, -9.2]), ([7.2, -9.2], [7.2, 9.0]),
            ([7.2, 9.0], [XE, 9.0])]
    for a, bb in shed:
        B.wall(a, bb, 2.9, "roof", 0, 0)
    B.roof_quad("roof", ([XE, -9.3], 3.6), ([XE, 9.1], 3.6),
                ([7.35, 9.1], 2.9), ([7.35, -9.3], 2.9))
    B.door(shed[1][0], shed[1][1], 0.5, w=1.6, h0=0.05, h1=2.3, transom=False)
    return B

if __name__ == "__main__":
    B = build()
    write_model(REF, "St. Benedict's Catholic School", GERS, B,
                [0.78, 0.65, 0.48, 1], [0.35, 0.33, 0.30, 1], [0.24, 0.29, 0.33, 1],
                PARAPET, 11.3,
                "Manual bespoke from S7+Photos pp.1,3,5,7,9 viewed. Buff brick "
                "2-story+daylight basement, flat roof/parapet 10.0m (12ft ceilings; "
                "Overture ML 5.29m rejected, flagged), 3-3-3 facade, pointed-arch "
                "entry transom, belt courses, crosses, end-wall 4-window rhythm, "
                "rear 2 windows, low noncontributing east shed in footprint "
                "protrusion. No generator, no photo textures.",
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
        _repo / "models/montana/by-gers/4fa346df-811b-4ed0-a1ef-d4f2281252cd/model.gltf",
        _here.parent / "models-by-gers/4fa346df-811b-4ed0-a1ef-d4f2281252cd.gltf",
        _repo / "public/models/montana/88001120.gltf",
        _here / "model.gltf",
        _here / "88001120.gltf",
        _here / "4fa346df-811b-4ed0-a1ef-d4f2281252cd.gltf",
    ]
    _existing = [p for p in _cands if p.exists() and p.name != "candidate.gltf"]
    if not _existing:
        raise RuntimeError("county-package candidate: 88001120 wrote no model to any known legacy path: "
                           + ", ".join(str(p) for p in _cands))
    _src = max(_existing, key=lambda p: p.stat().st_mtime)
    if _time.time() - _src.stat().st_mtime > 3600:
        raise RuntimeError(f"county-package candidate: 88001120 freshest legacy model is stale "
                           f"({(_time.time()-_src.stat().st_mtime)/60:.0f} min old): {_src}")
    _sh.copyfile(_src, _here / "candidate.gltf")
    print("candidate.gltf <-", _src)
_county_package_candidate()
