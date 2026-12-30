#!/usr/bin/env python3
"""MANUAL bespoke: US Post Office--Livingston Main (86000685), 105 N Second St.
Read S7 + Photos pp.1,3,5. Evidence: 2 stories on raised sandstone basement,
buff brick + sandstone trim, Neo-classical; front (text 'east', actually NE)
7 bays: 5-bay central section recessed slightly from single-bay projecting
end wings, divided by 4 half-round engaged unfluted Doric sandstone columns
+ quarter columns at junctures; ground central semicircular-arched windows
flanking arched entry, molded arches w/ scrolled keystones, diamond brick
panels below sills; 2nd paired 3-light casements under architrave; molded
architrave, brick frieze (brass letters - omitted), dentil band, molded
cornice, solid brick parapet w/ sandstone coping; metal-clad hipped roof
behind parapet; small square louvered cupola toward S end of ridge (photo);
granite entry steps/landing/buttresses; sides identical 5 bays w/ flat brick
pilasters, wrought-iron fire escape on south side; rear central salient
5 tall segmental-arched windows, recessed end sections, enclosed loading
platform projecting center-rear (brick, overhead door rear, loading doors
north side under metal marquee).
Footprint uv (u along front SE->NW, v inward SW): main 24.3 x 17.4m,
S rear corner recessed to v15.9, loading projection u4.3-20.3 v17.4-19.9.
No Overture height (area-default 5.0/8.2 generic rejected): parapet 9.6m,
hip 12.6m, cupola cap 15.1m by photo proportion - flagged.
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
 {'gersId':'775dedea-690e-478d-bc98-543f16dcb250','version':1,
  'outline':[[-110.5614551,45.6608505],[-110.5616447,45.6610252],[-110.5618234,45.6609305],[-110.5617908,45.6609005],[-110.5618159,45.6608872],[-110.561691,45.6607721],[-110.561651,45.6607933],[-110.5616189,45.6607637],[-110.5614551,45.6608505]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "86000685", "775dedea-690e-478d-bc98-543f16dcb250"
EU = (-0.6052, 0.7961); EV = (-0.7961, -0.6052); ORIGIN = (15.0, -4.1)
def T(u, v): return [ORIGIN[0] + u*EU[0] + v*EV[0], ORIGIN[1] + u*EU[1] + v*EV[1]]
def S(u0, v0, u1, v1): return T(u0, v0), T(u1, v1)
U, V = 24.3, 17.4
PARA, HIP, CUP = 9.6, 12.6, 15.1

def build():
    pts, b = footprint(GERS); B = Builder(pts); g = B.g
    B.c = T(12.15, 8.7)
    # walls: end wings project to v=-0.35, central front at v=0.25
    for seg in [S(0,-0.35,3.6,-0.35), S(20.7,-0.35,U,-0.35)]:
        B.wall(seg[0], seg[1], PARA, "wall", 0, 0)
    seg = S(3.6, 0.25, 20.7, 0.25); B.wall(seg[0], seg[1], PARA, "wall", 0, 0)
    for seg in [S(3.6,-0.35,3.6,0.25), S(20.7,0.25,20.7,-0.35)]:
        B.wall(seg[0], seg[1], PARA, "wall", 0, 0)
    for seg in [S(0,V,0,-0.35), S(U,-0.35,U,V)]:       # sides
        B.wall(seg[0], seg[1], PARA, "wall", 0, 0)
    for seg in [S(U,V,20.3,V), S(4.3,V,0,15.9)]:       # rear ends (S recessed)
        B.wall(seg[0], seg[1], PARA, "wall", 0, 0)
    seg = S(20.3, V, 4.3, V); B.wall(seg[0], seg[1], PARA, "wall", 0, 0)  # rear salient
    # loading platform block
    for seg in [S(4.3,V,4.3,19.9), S(20.3,19.9,20.3,V), S(20.3,19.9,4.3,19.9)]:
        B.c = T(12.3, 18.6); B.wall(seg[0], seg[1], 3.9, "wall", 0, 0)
    B.c = T(12.15, 8.7)
    a,bb,c,d = T(4.3,V),T(20.3,V),T(20.3,19.9),T(4.3,19.9)
    g.quad("roof", P(a,3.9),P(bb,3.9),P(c,3.9),P(d,3.9),u=4,v=1,normal=[0,1,0])
    # hip roof behind parapet, ridge along u
    e, ry = 9.35, 8.7
    B.roof_quad("roof", (T(0.5,0.5),e),(T(U-0.5,0.5),e),(T(18.0,ry),HIP),(T(6.3,ry),HIP))
    B.roof_quad("roof", (T(U-0.5,V-0.5),e),(T(0.5,V-0.5),e),(T(6.3,ry),HIP),(T(18.0,ry),HIP))
    g.triangle("roof", P(T(U-0.5,0.5),e),P(T(U-0.5,V-0.5),e),P(T(18.0,ry),HIP))
    g.triangle("roof", P(T(0.5,V-0.5),e),P(T(0.5,0.5),e),P(T(6.3,ry),HIP))
    # basement sandstone + water table + basement windows
    outer = [S(0,-0.35,U,-0.35), S(U,-0.35,U,V), S(U,V,0,15.9), S(0,15.9,0,-0.35)]
    for seg in outer:
        B.strip(seg[0], seg[1], 0, 1.25, "trim", 0.07)
        B.strip(seg[0], seg[1], 1.25, 1.48, "trim", 0.15)
    front = S(0, -0.35, U, -0.35)
    for u in (2.0, 6.5, 17.8, 22.3):
        B.rect(front[0], front[1], u/U, 0.9, 0.35, 1.0, mullions=1)
    # entablature all around: architrave, frieze, dentils, cornice, parapet coping
    ring = [S(0,-0.4,U,-0.4), S(U,-0.4,U,V+0.05), S(U,V+0.05,0,15.95), S(0,15.95,0,-0.4)]
    for seg in ring:
        B.strip(seg[0], seg[1], 8.15, 8.5, "trim", 0.14)
        B.strip(seg[0], seg[1], 8.5, 9.05, "wall", 0.06)    # brick frieze, letters omitted
        B.strip(seg[0], seg[1], 9.05, 9.35, "trim", 0.26)   # cornice
        B.strip(seg[0], seg[1], 9.35, PARA, "wall", 0.02)   # parapet
        B.strip(seg[0], seg[1], PARA-0.12, PARA, "trim", 0.10)  # coping
    for i in range(52):
        B.rect(front[0], front[1], (i+0.5)/52, 0.18, 8.82, 9.05, mat="trim", trim=False, mullions=0)
    # engaged Doric columns (half-round, embedded) + quarter columns
    for u, r in [(3.6,0.30),(7.02,0.44),(10.44,0.44),(13.86,0.44),(17.28,0.44),(20.7,0.30)]:
        x, y = T(u, 0.18); B.column(x, y, 1.48, 8.15, r=r)
    # central bays: arched ground (entry center), casements above, diamond panels
    cen = S(3.6, 0.25, 20.7, 0.25)
    def ct(u): return (u-3.6)/17.1
    for u in (5.31, 8.73, 15.57, 18.99):
        B.arch(cen[0], cen[1], ct(u), 1.65, 2.1, 5.55, keystone=True)
        B.rect(cen[0], cen[1], ct(u), 1.35, 1.55, 1.95, mat="wall", trim=True, mullions=0)
    B.arch(cen[0], cen[1], ct(12.15), 1.9, 1.48, 5.55, mat="accent", keystone=True)
    B.door(cen[0], cen[1], ct(12.15), w=1.7, h0=1.48, h1=4.35, double=True, transom=False)
    for u in (5.31, 8.73, 12.15, 15.57, 18.99):
        B.rect(cen[0], cen[1], ct(u), 1.55, 6.15, 8.05, mullions=1)
    B.steps(cen[0], cen[1], ct(12.15), w=3.4, top=1.48, n=5)
    for u in (10.2, 14.1):  # granite buttresses flanking entry platform
        x, y = T(u, -1.15)
        g.box("trim", [x, 0.55, -y], [0.8, 1.1, 1.5], yaw=math.atan2(-EU[1], EU[0]))
    # end wings front
    for (u0, u1) in [(0, 3.6), (20.7, U)]:
        seg = S(u0, -0.35, u1, -0.35)
        B.rect(seg[0], seg[1], 0.5, 1.25, 2.3, 5.2, mullions=1)
        B.rect(seg[0], seg[1], 0.5, 1.45, 6.15, 8.05, mullions=1)
        for t in (0.08, 0.92):
            B.rect(seg[0], seg[1], t, 0.5, 1.48, 8.15, mat="wall", trim=False, mullions=0)
    # sides: 5 bays, pilasters, basement windows; fire escape south (u=0)
    for u_side, flip in [(0, False), (U, True)]:
        seg = S(u_side, -0.35, u_side, V) if not flip else S(u_side, V, u_side, -0.35)
        L = V + 0.35
        for v in (2.0, 5.3, 8.6, 11.9, 15.2):
            t = (v+0.35)/L if not flip else 1-(v+0.35)/L
            B.rect(seg[0], seg[1], t, 1.3, 2.3, 5.2, mullions=1)
            B.rect(seg[0], seg[1], t, 1.45, 6.15, 8.05, mullions=1)
            B.rect(seg[0], seg[1], t, 0.85, 0.35, 1.0, mullions=1)
        for v in (0.2, 3.65, 6.95, 10.25, 13.55, 16.8):
            t = (v+0.35)/L if not flip else 1-(v+0.35)/L
            B.rect(seg[0], seg[1], t, 0.55, 1.48, 8.15, mat="wall", trim=False, mullions=0)
    # fire escape: platform + ladder on south side at v~11.9 upper window
    x, y = T(-0.75, 11.9)
    g.box("accent", [x, 5.95, -y], [0.09, 0.09, 2.6], yaw=math.atan2(-EU[1], EU[0]))
    for dv in (-1.1, 0, 1.1):
        xx, yy = T(-0.75, 11.9+dv)
        g.box("accent", [xx, 5.6, -yy], [1.5, 0.07, 0.09], yaw=math.atan2(-EU[1], EU[0]))
    # rear salient tall windows + end sections
    rear = S(20.3, V, 4.3, V)
    for u in (5.8, 9.1, 12.3, 15.5, 18.8):
        B.arch(rear[0], rear[1], (20.3-u)/16.0, 1.7, 2.4, 7.6)
    for seg, u in [(S(U,V,20.3,V), 22.3), (S(4.3,V,0,15.9), 2.0)]:
        B.rect(seg[0], seg[1], 0.5, 1.25, 2.3, 5.2, mullions=1)
        B.rect(seg[0], seg[1], 0.5, 1.45, 6.15, 8.05, mullions=1)
    # loading platform doors: overhead rear, 3 hinged north side + marquee, ped door
    load = S(20.3, 19.9, 4.3, 19.9); B.c = T(12.3, 18.6)
    B.door(load[0], load[1], 0.5, w=3.2, h0=0.5, h1=3.5, double=True, transom=False)
    north = S(20.3, 19.9, 20.3, V)
    for t in (0.25, 0.55, 0.85):
        B.door(north[0], north[1], t, w=1.5, h0=0.5, h1=3.3, double=True, transom=False)
    a,bb,c,d = T(21.9,V),T(21.9,19.9),T(20.3,19.9),T(20.3,V)
    g.quad("accent", P(a,3.65),P(bb,3.65),P(c,3.85),P(d,3.85),u=1,v=2)
    south = S(4.3, V, 4.3, 19.9)
    for t in (0.2, 0.45, 0.7, 0.92):
        B.rect(south[0], south[1], t, 0.9, 1.9, 3.2, mullions=1)
    B.c = T(12.15, 8.7)
    # cupola near S end of ridge: square louvered, pyramid cap, disc finial
    cu, cv = 5.2, 8.7
    for seg in [S(cu-0.9,cv-0.9,cu+0.9,cv-0.9), S(cu+0.9,cv-0.9,cu+0.9,cv+0.9),
                S(cu+0.9,cv+0.9,cu-0.9,cv+0.9), S(cu-0.9,cv+0.9,cu-0.9,cv-0.9)]:
        B.c = T(cu, cv); B.wall(seg[0], seg[1], 14.15, "trim", 11.55, 0)
        B.rect(seg[0], seg[1], 0.5, 1.15, 12.25, 13.85, mat="accent", trim=True, mullions=0)
    B.c = T(12.15, 8.7)
    apex = T(cu, cv)
    corners = [T(cu-1.2,cv-1.2), T(cu+1.2,cv-1.2), T(cu+1.2,cv+1.2), T(cu-1.2,cv+1.2)]
    for i in range(4):
        g.triangle("roof", P(corners[i],14.15), P(corners[(i+1)%4],14.15), P(apex,CUP-0.35))
    x, y = apex; g.cylinder("accent", [x, CUP-0.35, -y], 0.34, 0.10, segments=12)
    g.cylinder("accent", [x, CUP-0.55, -y], 0.05, 0.35, segments=6)
    return B

if __name__ == "__main__":
    B = build()
    write_model(REF, "US Post Office--Livingston Main", GERS, B,
        [0.83,0.69,0.49,1], [0.30,0.30,0.31,1], [0.17,0.20,0.23,1], PARA, CUP,
        "Manual bespoke from S7+Photos pp.1,3,5 viewed. Buff brick, raised sandstone basement, 4 engaged Doric columns + quarter columns, arched central bays w/ scrolled keystones, dentil cornice + brick parapet, metal hip roof, louvered cupola, side fire escape, rear loading platform. No Overture height; parapet 9.6m/hip 12.6m/cupola 15.1m by photo proportion (flagged). No generator, no photo textures, no lettering.",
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
        _repo / "models/montana/by-gers/775dedea-690e-478d-bc98-543f16dcb250/model.gltf",
        _here.parent / "models-by-gers/775dedea-690e-478d-bc98-543f16dcb250.gltf",
        _repo / "public/models/montana/86000685.gltf",
        _here / "model.gltf",
        _here / "86000685.gltf",
        _here / "775dedea-690e-478d-bc98-543f16dcb250.gltf",
    ]
    _existing = [p for p in _cands if p.exists() and p.name != "candidate.gltf"]
    if not _existing:
        raise RuntimeError("county-package candidate: 86000685 wrote no model to any known legacy path: "
                           + ", ".join(str(p) for p in _cands))
    _src = max(_existing, key=lambda p: p.stat().st_mtime)
    if _time.time() - _src.stat().st_mtime > 3600:
        raise RuntimeError(f"county-package candidate: 86000685 freshest legacy model is stale "
                           f"({(_time.time()-_src.stat().st_mtime)/60:.0f} min old): {_src}")
    _sh.copyfile(_src, _here / "candidate.gltf")
    print("candidate.gltf <-", _src)
_county_package_candidate()
