#!/usr/bin/env python3
"""MANUAL bespoke model: Missoula Mercantile (90000647), 114 N Higgins.
Read Section 7 (.cache-nrhp-text/90000647.txt) + viewed Photos PDF pp.1
(SW corner),3 (west entry),5 (SE corner/east side),7 (north rear) (sheet 8pp;
cache-first, no NPS fetch). No generic generator, no photo textures.
Evidence: large rectangular two-story stretcher-bond brick, flat parapeted
roof, arcaded+dentilated cornice, eight south bays, five west bays, metal
commercial windows, brick infill some upstairs, south canvas awnings, fixed
metal awning + semicircular fan canopy over recessed cast-iron west entry
flanked by massive Ionic pilasters, projecting hip-roof commercial bay west
with leaded-glass bands, ornamental cast-iron SW corner pier; south cornice
arcaded corbelling+dentilation over concrete belt, two large 2nd-story
windows bricked west half, narrow vertical windows Colonial Revival hoods,
commercial bays brick pilasters + round cast-iron posts, granite bases;
east half south ~1ft taller, four bays, fan terra-cotta hoods, molded metal
banding, two recessed entries, canvas awning on iron frame; north three
sections 60ft Garden City Drug / 50ft middle six bays header-arch / 120ft
east 14 bays narrow header-arch + hanging iron plates, arched ground entries
iron-covered, corrugated shed loading enclosure rear; east Pattee St
three-tier header-arch 2nd, two-tier 1st, 2/2 wood windows.
FOOTPRINT MISMATCH (major, flagged): Overture polygon/name/height are the
modern Residence Inn Missoula Downtown (96.6x47.7m local u=-18deg frame,
height 13.78m). Historic 2-story building modeled at parapet 10.8m on the
polygon street edges (south v~-23, west u~-46, east u~48, north v~20-25);
polygon is oversized vs historic (north sections text total 230ft=70m vs
~94m edge) and north/east fenestration is mapped proportionally. Coordinator
review before manifest merge.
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
from manual_lib import Builder, footprint, write_model
import footprints
FOOTPRINTS=[
 {'gersId':'513ab424-a9b3-4ae2-9c3a-6c38e8f3584c','version':2,
  'outline':[[-113.9948072,46.8705659],[-113.9950412,46.8701649],[-113.9938632,46.8699067],[-113.9936612,46.8702598],[-113.9943652,46.8704588],[-113.9948072,46.8705659]]},
]
footprints.use(FOOTPRINTS)

REF, GERS = "90000647", "513ab424-a9b3-4ae2-9c3a-6c38e8f3584c"
PARAPET, CORNICE = 10.8, 9.9
ANG = math.radians(-18); U = (math.cos(ANG), math.sin(ANG)); V = (-math.sin(ANG), math.cos(ANG))
# local polygon (u along south facade ESE, v NNE)
POLY = [[-44.2, 24.7], [-47.5, -23.0], [46.6, -22.4], [49.2, 19.5], [-8.6, 23.8]]

def rotate(B):
    for bucket in B.g.materials.values():
        for key in ("positions", "normals"):
            a = bucket[key]
            for i in range(0, len(a), 3):
                u, h, v = a[i], a[i+1], -a[i+2]
                if key == "positions":
                    a[i] = u*U[0] + v*V[0]; a[i+2] = -(u*U[1] + v*V[1])
                else:
                    a[i] = u*U[0] + v*V[0]; a[i+2] = -(u*U[1] + v*V[1]); a[i+1] = h

def cornice(B, a, b, arcaded=True):
    B.strip(a, b, CORNICE, CORNICE+0.30, "wall", 0.22)
    n, L = B.outward(a, b); count = max(4, int(L/1.55))
    for i in range(count):
        t = (i+0.5)/count
        if arcaded:
            B.disc(a, b, t, 0.72, CORNICE+0.55, "trim", 0.26, seg=10)
        B.rect(a, b, t, 0.20, CORNICE-0.28, CORNICE, mat="trim", trim=False, mullions=0)  # dentil
    B.strip(a, b, PARAPET-0.22, PARAPET, "trim", 0.30)

def awning(B, a, b, t0, t1, h=4.35):
    n, L = B.outward(a, b)
    def pt(t, off, hh):
        return ([a[0]+(b[0]-a[0])*t + n[0]*off, a[1]+(b[1]-a[1])*t + n[1]*off], hh)
    B.roof_quad("roof", pt(t0, 0.05, h), pt(t1, 0.05, h), pt(t1, 2.0, h-0.95), pt(t0, 2.0, h-0.95))

def build():
    pts, _b = footprint(GERS)
    B = Builder(POLY); g = B.g
    west, south, east = (POLY[0], POLY[1]), (POLY[1], POLY[2]), (POLY[2], POLY[3])
    north_e, north_w = (POLY[3], POLY[4]), (POLY[4], POLY[0])
    for a, b in (west, south, east, north_e, north_w):
        B.wall(a, b, PARAPET, "wall")
    for i in range(len(POLY)):  # flat roof fan (star-shaped polygon)
        a, b = POLY[i], POLY[(i+1) % len(POLY)]
        g.triangle("roof", [0, PARAPET-0.25, 0], [a[0], PARAPET-0.25, -a[1]],
                   [b[0], PARAPET-0.25, -b[1]], normal=[0, 1, 0])
    # ---------- south facade (Front St): 8 bays, many narrow windows ----------
    cornice(B, south[0], south[1])
    B.strip(south[0], south[1], 5.55, 5.85, "trim", 0.14)       # concrete belt
    B.strip(south[0], south[1], 9.45, 9.58, "trim", 0.10)
    for i in range(24):                                          # upper narrow windows
        t = 0.035 + i*(0.93/23)
        if i in (3, 5):                                          # bricked-in, west half
            B.rect(south[0], south[1], t, 1.35, 6.05, 9.35, mat="wall", mullions=0)
        else:
            B.rect(south[0], south[1], t, 1.08, 6.05, 9.35, mat="accent")
            B.rect(south[0], south[1], t, 1.34, 9.35, 9.58, mat="trim", trim=False, mullions=0)  # hood
    for i in range(9):                                           # brick pilasters
        t = 0.015 + i*(0.97/8)
        B.rect(south[0], south[1], t, 0.85, 0.0, 5.55, mat="wall", trim=False, mullions=0)
        B.rect(south[0], south[1], t, 0.95, 0.0, 0.85, mat="trim", trim=False, mullions=0)  # granite base
    for i in range(8):                                           # commercial bays
        t = 0.075 + i*(0.86/7)
        if i in (2, 5):                                          # recessed entries
            B.door(south[0], south[1], t, w=1.5, h0=0.1, h1=3.3, double=True, transom=True)
        else:
            B.rect(south[0], south[1], t, 6.4, 0.75, 4.15, mat="accent", mullions=4)
            B.rect(south[0], south[1], t, 6.4, 0.15, 0.75, mat="wall", trim=False, mullions=0)
    awning(B, south[0], south[1], 0.03, 0.47)
    awning(B, south[0], south[1], 0.52, 0.97)
    # ---------- west facade (Higgins): 5 bays, entry, hip bay ----------
    cornice(B, west[1], west[0], arcaded=False)                  # wooden cornice
    B.strip(west[1], west[0], 5.55, 5.82, "trim", 0.12)
    for i in range(5):                                           # upstairs bricked-in
        t = 0.14 + i*0.18
        B.rect(west[1], west[0], t, 2.1, 6.2, 8.8, mat="wall", mullions=0)
        B.arch(west[1], west[0], t, 1.15, 6.45, 8.55, mat="wall") if i == 0 else None
    # recessed cast-iron entry center + Ionic pilasters + fan canopy (p.3)
    B.rect(west[1], west[0], 0.50, 4.6, 0.1, 5.5, mat="accent", trim=False, mullions=0)
    B.door(west[1], west[0], 0.50, w=2.0, h0=0.1, h1=3.6, double=True, transom=True)
    for t in (0.425, 0.575):
        B.rect(west[1], west[0], t, 0.75, 0.0, 5.5, mat="accent", trim=False, mullions=0)
        B.rect(west[1], west[0], t, 1.0, 5.05, 5.55, mat="trim", trim=False, mullions=0)  # Ionic capital
    B.rect(west[1], west[0], 0.50, 5.6, 5.5, 6.05, mat="accent", trim=False, mullions=0)  # molded cornice
    # semicircular fan canopy: horizontal half-disc + spokes
    n, L = B.outward(west[1], west[0])
    cx = west[1][0] + (west[0][0]-west[1][0])*0.5; cy = west[1][1] + (west[0][1]-west[1][1])*0.5
    d = [(west[0][0]-west[1][0])/L, (west[0][1]-west[1][1])/L]
    cen = [cx + n[0]*0.15, 4.55, -(cy + n[1]*0.15)]
    for i in range(10):
        a0, a1 = math.pi*i/10, math.pi*(i+1)/10
        def rim(ang):
            px = cx + d[0]*math.cos(ang)*2.9 + n[0]*(0.15+math.sin(ang)*2.9)
            py = cy + d[1]*math.cos(ang)*2.9 + n[1]*(0.15+math.sin(ang)*2.9)
            return [px, 4.55-math.sin(ang)*0.45, -py]
        g.triangle("accent", cen, rim(a0), rim(a1), normal=[0, 1, 0])
    # projecting hip-roof commercial bay, south part of west facade
    bx0, bx1 = -49.6, -46.9; by0, by1 = -19.5, -10.5
    B.box("wall", bx0, bx1, by0, by1, 0.35, 4.3)
    B.rect([bx0, by1], [bx0, by0], 0.5, 7.6, 0.75, 3.45, mat="accent", mullions=4)
    B.box("trim", bx0-0.05, bx1+0.05, by0-0.05, by1+0.05, 3.55, 4.05)  # leaded band
    B.box("accent", bx0-0.08, bx1+0.08, by0-0.08, by1+0.08, 0.0, 0.35)
    B.hip(bx0, bx1, by0, by1, 4.3, 5.35, 1.1, mat="roof", over=0.25)
    B.rect(west[1], west[0], 0.82, 5.5, 0.75, 4.15, mat="accent", mullions=3)  # north storefront
    # ornamental cast-iron SW corner pier
    B.box("accent", -48.15, -47.35, -23.55, -22.75, 0.0, 5.6)
    B.box("trim", -48.3, -47.2, -23.7, -22.6, 5.6, 6.05)
    # ---------- east facade (Pattee): header-arch windows both floors ----------
    cornice(B, east[0], east[1], arcaded=False)
    for i in range(8):
        t = 0.09 + i*(0.82/7)
        B.arch(east[0], east[1], t, 0.95, 6.2, 8.8)
        B.arch(east[0], east[1], t, 0.95, 1.5, 4.3)
    B.rect(east[0], east[1], 0.5, 2.2, 3.9, 4.55, mat="accent", trim=False, mullions=0)  # sign panel
    # ---------- north rear: 60/50/120ft sections mapped proportionally ----------
    for a, b in (north_e, north_w):
        B.strip(a, b, PARAPET-0.35, PARAPET, "wall", 0.14)
        B.strip(a, b, 5.5, 5.78, "trim", 0.10)
    # east section (120ft, 14 bays): narrow header-arch + iron plates
    for i in range(14):
        t = 0.05 + i*(0.90/13)
        B.arch(north_e[0], north_e[1], t, 0.85, 6.25, 8.75)
        B.rect(north_e[0], north_e[1], t, 0.95, 8.85, 9.25, mat="accent", trim=False, mullions=0)
        if i % 2 == 0:
            B.arch(north_e[0], north_e[1], t, 1.15, 0.15, 3.6, mat="accent")
    # middle+west sections on north_w: 6 bays header-arch, ground infill
    for i in range(10):
        t = 0.07 + i*(0.86/9)
        B.arch(north_w[0], north_w[1], t, 0.95, 6.2, 8.8)
        B.rect(north_w[0], north_w[1], t, 1.5, 0.4, 3.4, mat="trim", mullions=0)  # concrete-block infill
    # corrugated shed loading enclosure attached rear (north-east)
    B.box("roof", 24.0, 40.0, 20.0, 24.2, 0.0, 2.6)
    B.roof_quad("roof", ([24.0, 24.4], 2.6), ([40.0, 24.4], 2.6),
                ([40.0, 19.8], 3.4), ([24.0, 19.8], 3.4))
    rotate(B)
    return B

def main():
    B = build()
    write_model(REF, "Missoula Mercantile", GERS, B,
                wall=[0.52, 0.34, 0.26, 1], roof=[0.34, 0.32, 0.30, 1],
                accent=[0.16, 0.18, 0.20, 1], eave=CORNICE, total=PARAPET,
                note="Manual model from nomination Section 7 + Photos pp.1,3,5,7; "
                     "historic 2-story parapet 10.8m. MAJOR footprint mismatch: "
                     "Overture polygon/name/height 13.78m are modern Residence Inn; "
                     "historic facades modeled on polygon street edges, north/east "
                     "fenestration proportional. Flagged for coordinator review.",
                texture="brick")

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
        _repo / "models/montana/by-gers/513ab424-a9b3-4ae2-9c3a-6c38e8f3584c/model.gltf",
        _here.parent / "models-by-gers/513ab424-a9b3-4ae2-9c3a-6c38e8f3584c.gltf",
        _repo / "public/models/montana/90000647.gltf",
        _here / "model.gltf",
        _here / "90000647.gltf",
        _here / "513ab424-a9b3-4ae2-9c3a-6c38e8f3584c.gltf",
    ]
    _existing = [p for p in _cands if p.exists() and p.name != "candidate.gltf"]
    if not _existing:
        raise RuntimeError("county-package candidate: 90000647 wrote no model to any known legacy path: "
                           + ", ".join(str(p) for p in _cands))
    _src = max(_existing, key=lambda p: p.stat().st_mtime)
    if _time.time() - _src.stat().st_mtime > 3600:
        raise RuntimeError(f"county-package candidate: 90000647 freshest legacy model is stale "
                           f"({(_time.time()-_src.stat().st_mtime)/60:.0f} min old): {_src}")
    _sh.copyfile(_src, _here / "candidate.gltf")
    print("candidate.gltf <-", _src)
_county_package_candidate()
