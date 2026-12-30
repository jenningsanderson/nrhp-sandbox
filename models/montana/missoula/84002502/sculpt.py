#!/usr/bin/env python3
"""MANUAL bespoke: John S. Johnston House (84002502), 412 W. Alder, Missoula.
Read S7 + Photos pp.1,3,5,7 (captions 2,4,6,8: looking NW, N, NE, S).
Evidence: modest Queen Anne; original 1-story gable-roofed rear extension
(rubble stone foundation, wide shiplap, enclosed soffits, gable returns,
corner boards, 1/1 windows) now kitchen; 1902-12 two-story wood-frame Queen
Anne front addition, irregular plan, two-story corner turret w/ conical roof
+ finial + two rows decorative bracketing, triple intersecting two-story
gabled masses under hipped roof, two first-floor bay windows (three-part w/
diamond sash transom over central fixed glass, single double-hung above),
wide balustraded porch w/ roof balcony wraps SE corner surrounding turret
(Doric columns, lattice below deck), all 1/1 double-hung, turret curved
windows 3 first floor + pair above, interior chimney centre roof, cedar
shingle roof, narrow clapboard front portion.
Footprint (OSM, rotated -22deg): in local uv (u east along front, v north)
front block 11.4x11.7m incl. porch, rear wing u2.3-9.1 v11.4-21.3 - fits
text/photos well. Front = south edge (Alder St, porch/turret SE corner).
Heights: main eave 6.6m, hip/gable top 9.1m, turret cone 10.4m by photo
proportion; manifest generic total 15.59m rejected. Overture height 7.2m
approx eave. Local origin = SW footprint corner."""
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
 {'gersId':'60ed2286-8ddb-45f6-81cc-7a6dd7ba9247','version':2,
  'outline':[[-113.9968498,46.8767335],[-113.9968776,46.8767414],[-113.9969353,46.8766464],[-113.9967978,46.8766074],[-113.9967385,46.876705],[-113.9967671,46.8767132],[-113.9967187,46.876793],[-113.9967998,46.876816],[-113.9968498,46.8767335]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "84002502", "60ed2286-8ddb-45f6-81cc-7a6dd7ba9247"
EU = (0.924, -0.382); EV = (0.382, 0.924); ORIGIN = (-8.8, -6.4)
def T(u, v): return [ORIGIN[0]+u*EU[0]+v*EV[0], ORIGIN[1]+u*EU[1]+v*EV[1]]
def S(u0, v0, u1, v1): return T(u0, v0), T(u1, v1)
YAW = math.atan2(-EU[1], EU[0])
EAVE, TOP = 6.6, 9.1
def build():
    pts, b = footprint(GERS); B = Builder(pts); g = B.g
    def box_uv(mat, u0, u1, v0, v1, h0, h1):
        c = T((u0+u1)/2, (v0+v1)/2)
        g.box(mat, [c[0], (h0+h1)/2, -c[1]], [u1-u0, h1-h0, v1-v0], yaw=YAW)
    def roof_quad_uv(mat, a, bb, c, d):  # (u,v,h) corners
        B.roof_quad(mat, (T(a[0],a[1]),a[2]), (T(bb[0],bb[1]),bb[2]),
                    (T(c[0],c[1]),c[2]), (T(d[0],d[1]),d[2]))
    def tri_uv(mat, a, bb, c):
        g.triangle(mat, P(T(a[0],a[1]),a[2]), P(T(bb[0],bb[1]),bb[2]), P(T(c[0],c[1]),c[2]))
    def hip_uv(u0, u1, v0, v1, eave, top, inset, over=0.35):
        u0-=over; u1+=over; v0-=over; v1+=over
        if (u1-u0) >= (v1-v0):
            rv=(v0+v1)/2; ru0,ru1=u0+inset,u1-inset
            roof_quad_uv("roof",(u0,v0,eave),(u1,v0,eave),(ru1,rv,top),(ru0,rv,top))
            roof_quad_uv("roof",(u1,v1,eave),(u0,v1,eave),(ru0,rv,top),(ru1,rv,top))
            tri_uv("roof",(u1,v0,eave),(u1,v1,eave),(ru1,rv,top))
            tri_uv("roof",(u0,v1,eave),(u0,v0,eave),(ru0,rv,top))
        else:
            ru=(u0+u1)/2; rv0,rv1=v0+inset,v1-inset
            roof_quad_uv("roof",(u1,v0,eave),(u1,v1,eave),(ru,rv1,top),(ru,rv0,top))
            roof_quad_uv("roof",(u0,v1,eave),(u0,v0,eave),(ru,rv0,top),(ru,rv1,top))
            tri_uv("roof",(u0,v1,eave),(u1,v1,eave),(ru,rv1,top))
            tri_uv("roof",(u1,v0,eave),(u0,v0,eave),(ru,rv0,top))
    def gable_uv(u0, u1, v0, v1, eave, top, axis, over=0.35):
        # axis 'v': ridge along v, gable faces south/north; axis 'u': ridge along u
        if axis == 'v':
            ru=(u0+u1)/2
            roof_quad_uv("roof",(u1,v0-over,eave),(u1,v1+over,eave),(ru,v1+over,top),(ru,v0-over,top))
            roof_quad_uv("roof",(u0,v1+over,eave),(u0,v0-over,eave),(ru,v0-over,top),(ru,v1+over,top))
            tri_uv("wall",(u0,v0,eave),(u1,v0,eave),(ru,v0,top))
            tri_uv("wall",(u1,v1,eave),(u0,v1,eave),(ru,v1,top))
        else:
            rv=(v0+v1)/2
            roof_quad_uv("roof",(u0-over,v0,eave),(u1+over,v0,eave),(u1+over,rv,top),(u0-over,rv,top))
            roof_quad_uv("roof",(u1+over,v1,eave),(u0-over,v1,eave),(u0-over,rv,top),(u1+over,rv,top))
            tri_uv("wall",(u0,v1,eave),(u0,v0,eave),(u0,rv,top))
            tri_uv("wall",(u1,v0,eave),(u1,v1,eave),(u1,rv,top))
    # --- main front block walls (porch zone south/east of turret left open)
    # south wall u0.4-8.2 at v1.7; west wall v1.7-11.7 at u0.4; north v11.7;
    # east wall u10.3 v3.6-11.7 (turret/porch occupy SE)
    walls = {"south": S(0.4,1.7,8.2,1.7), "west": S(0.4,11.7,0.4,1.7),
             "north": S(10.3,11.7,0.4,11.7), "east": S(10.3,3.6,10.3,11.7),
             "se1": S(8.2,1.7,8.2,3.6), "se2": S(8.2,3.6,10.3,3.6)}
    for seg in walls.values():
        B.wall(seg[0], seg[1], EAVE, "wall", 0, 0)
        B.strip(seg[0], seg[1], 0, 0.55, "roof", 0.05)       # foundation
        B.strip(seg[0], seg[1], 3.28, 3.45, "trim", 0.06)    # belt course
        B.strip(seg[0], seg[1], EAVE-0.28, EAVE, "trim", 0.14)  # boxed eave/frieze
    # corner boards
    for u, v in [(0.4,1.7),(0.4,11.7),(10.3,11.7)]:
        box_uv("trim", u-0.11, u+0.11, v-0.11, v+0.11, 0.55, EAVE-0.28)
    # --- roofs: hip over main + intersecting gabled masses
    hip_uv(0.4, 10.3, 1.7, 11.7, EAVE, TOP, 3.4)
    gable_uv(0.7, 4.7, 1.55, 7.5, EAVE, 9.25, 'v')          # SW front gable (photo p.3 left)
    gable_uv(5.2, 10.45, 5.6, 9.4, EAVE, 8.95, 'u')         # east cross gable
    gable_uv(2.2, 6.2, 8.2, 11.85, EAVE, 9.0, 'v')          # NW gable mass (photo p.5)
    # interior chimney centre roof
    box_uv("wall", 5.0, 5.75, 6.6, 7.35, 8.2, 10.05)
    box_uv("trim", 4.96, 5.79, 6.56, 7.39, 9.94, 10.08)
    # --- corner turret SE: cylinder, curved windows, bracketing, conical roof
    tc = T(9.55, 2.45)
    g.cylinder("wall", [tc[0], 0.45, -tc[1]], 1.78, EAVE-0.45, segments=20)
    g.cylinder("roof", [tc[0], 0, -tc[1]], 1.86, 0.5, segments=20)
    for hh in (3.28, EAVE-0.55):  # belt + bracketing bands
        g.cylinder("trim", [tc[0], hh, -tc[1]], 1.86, 0.2, segments=20)
    for i in range(16):  # decorative brackets under cone
        ang = 2*math.pi*i/16
        p = [tc[0]+1.88*math.cos(ang), tc[1]+1.88*math.sin(ang)]
        g.box("trim", [p[0], EAVE-0.22, -p[1]], [0.16, 0.34, 0.16], yaw=-ang)
    g.cylinder("roof", [tc[0], EAVE, -tc[1]], 2.08, 3.55, segments=20, radius_top=0.06)
    g.cylinder("trim", [tc[0], EAVE+3.55, -tc[1]], 0.05, 0.55, segments=8)  # finial
    g.sphere("trim", [tc[0], EAVE+3.72, -tc[1]], 0.13, segments=10, rings=6)
    # turret windows on south/east arc: 3 first floor, pair above (flat panes on arc)
    for du, dv in [(-1.28,-1.32),(0.3,-1.86),(1.72,-0.72)]:
        seg = S(9.55+du-0.42, 2.45+dv, 9.55+du+0.42, 2.45+dv)
        B.rect(seg[0], seg[1], 0.5, 0.78, 1.15, 3.05, mullions=0)
    for du, dv in [(-0.5,-1.84),(1.32,-1.3)]:
        seg = S(9.55+du-0.4, 2.45+dv, 9.55+du+0.4, 2.45+dv)
        B.rect(seg[0], seg[1], 0.5, 0.75, 4.15, 6.15, mullions=0)
    # --- wraparound porch SE: deck, lattice skirt, Doric columns, balcony roof+rail
    box_uv("trim", 0.4, 11.35, 0.05, 1.75, 0.72, 0.92)      # south deck
    box_uv("trim", 10.25, 11.35, 0.05, 6.4, 0.72, 0.92)     # east deck
    box_uv("trim", 0.45, 11.3, 0.08, 0.22, 0.05, 0.72)    # lattice skirt S (dark panel)
    box_uv("trim", 11.16, 11.3, 0.1, 6.35, 0.05, 0.72)    # lattice skirt E
    box_uv("roof", 0.25, 11.5, -0.05, 1.85, 3.32, 3.52)     # porch roof / balcony floor S
    box_uv("roof", 10.15, 11.5, -0.05, 6.55, 3.32, 3.52)    # E
    col_u = [0.75, 2.9, 5.05, 7.2, 8.9]
    for u in col_u:
        p = T(u, 0.35); B.column(p[0], p[1], 0.92, 3.32, r=0.13)
    for v in (2.2, 4.1, 6.05):
        p = T(11.05, v); B.column(p[0], p[1], 0.92, 3.32, r=0.13)
    def railing(u0, v0, u1, v1, hbase):
        seg = S(u0, v0, u1, v1); n, L = B.outward(seg[0], seg[1])
        B.strip(seg[0], seg[1], hbase+0.78, hbase+0.9, "trim", 0)
        B.strip(seg[0], seg[1], hbase+0.08, hbase+0.16, "trim", 0)
        cnt = max(2, int(L/0.32))
        for i in range(cnt+1):
            t = i/cnt
            p = [seg[0][0]+(seg[1][0]-seg[0][0])*t, seg[0][1]+(seg[1][1]-seg[0][1])*t]
            g.box("trim", [p[0], hbase+0.45, -p[1]], [0.07, 0.72, 0.07])
    railing(0.5, 0.22, 11.25, 0.22, 0.92); railing(11.22, 0.22, 11.22, 6.3, 0.92)
    railing(0.4, 0.12, 11.35, 0.12, 3.52); railing(11.35, 0.12, 11.35, 6.4, 3.52)
    # entry door south behind porch + steps (photo p.3 centre-left)
    s_ = walls["south"]
    B.door(s_[0], s_[1], 0.30, w=1.05, h0=0.92, h1=3.1, transom=True)
    B.steps(s_[0], s_[1], 0.30, w=1.7, top=0.92, n=4)
    # --- bay windows: south (u~5.6) and east (v~7.6), tripartite + diamond transom
    def bay_south(u):
        box_uv("wall", u-1.05, u+1.05, 1.05, 1.75, 0.55, 3.3)
        box_uv("roof", u-1.18, u+1.18, 0.92, 1.8, 3.3, 3.48)
        seg = S(u-1.05, 1.05, u+1.05, 1.05)
        B.rect(seg[0], seg[1], 0.5, 1.15, 1.15, 2.55, mullions=2)
        for t in (0.14, 0.86): B.rect(seg[0], seg[1], t, 0.42, 1.15, 2.55, mullions=0)
        B.poly(seg[0], seg[1], 0.5, 0.55, [(-0.5,2.68),(0,3.08),(0.5,2.68),(0,2.32)], "accent", 0.09)
        B.rect(s_[0], s_[1], (u-0.4)/7.8, 0.95, 4.3, 6.1, mullions=0)  # double-hung above
    def bay_east(v):
        box_uv("wall", 10.3, 11.0, v-1.05, v+1.05, 0.55, 3.3)
        box_uv("roof", 10.25, 11.13, v-1.18, v+1.18, 3.3, 3.48)
        seg = S(11.0, v-1.05, 11.0, v+1.05)
        B.rect(seg[0], seg[1], 0.5, 1.15, 1.15, 2.55, mullions=2)
        for t in (0.14, 0.86): B.rect(seg[0], seg[1], t, 0.42, 1.15, 2.55, mullions=0)
        B.poly(seg[0], seg[1], 0.5, 0.55, [(-0.5,2.68),(0,3.08),(0.5,2.68),(0,2.32)], "accent", 0.09)
        e_ = walls["east"]
        B.rect(e_[0], e_[1], (v-3.6)/8.1, 0.95, 4.3, 6.1, mullions=0)
    bay_south(5.7); bay_east(7.7)
    # --- remaining fenestration 1/1 double-hung
    w_ = walls["west"]  # segment runs north->south; t from north
    for v, hh in [(3.2,(1.2,3.0)),(3.2,(4.3,6.1)),(6.2,(1.2,3.0)),(6.2,(4.3,6.1)),
                  (9.6,(1.2,3.0)),(9.6,(4.3,6.1))]:
        B.rect(w_[0], w_[1], (11.7-v)/10.0, 0.95, hh[0], hh[1], mullions=0)
    # gable-end attic windows south-west gable + west
    B.rect(s_[0], s_[1], (2.7-0.4)/7.8, 0.85, 6.85, 8.35, mullions=0)
    e_ = walls["east"]
    for v in (5.0, 10.4):
        B.rect(e_[0], e_[1], (v-3.6)/8.1, 0.95, 4.3, 6.1, mullions=0)
        B.rect(e_[0], e_[1], (v-3.6)/8.1, 0.95, 1.2, 3.0, mullions=0)
    n_ = walls["north"]
    for u in (1.6, 8.8):
        B.rect(n_[0], n_[1], (10.3-u)/9.9, 0.95, 4.3, 6.1, mullions=0)
    # --- original rear wing: 1-story, shiplap, gable roof ridge N-S
    rw = {"west": S(2.3,21.3,2.3,11.4), "east": S(9.1,11.4,9.1,21.3),
          "north": S(9.1,21.3,2.3,21.3)}
    for seg in rw.values():
        B.wall(seg[0], seg[1], 3.25, "wall", 0, 0)
        B.strip(seg[0], seg[1], 0, 0.5, "roof", 0.06)        # rubble stone foundation
        B.strip(seg[0], seg[1], 3.02, 3.25, "trim", 0.12)    # enclosed soffit/frieze
    gable_uv(2.3, 9.1, 11.4, 21.3, 3.25, 5.55, 'v', over=0.4)
    for v in (14.2, 17.4, 20.0):
        B.rect(rw["west"][0], rw["west"][1], (21.3-v)/9.9, 0.95, 1.15, 2.75, mullions=0)
    for v in (13.6, 19.6):
        B.rect(rw["east"][0], rw["east"][1], (v-11.4)/9.9, 0.95, 1.15, 2.75, mullions=0)
    B.door(rw["east"][0], rw["east"][1], (16.6-11.4)/9.9, w=1.0, h0=0.55, h1=2.7, transom=False)
    B.steps(rw["east"][0], rw["east"][1], (16.6-11.4)/9.9, w=1.6, top=0.55, n=3)
    B.rect(rw["north"][0], rw["north"][1], 0.5, 0.95, 1.15, 2.75, mullions=0)
    B.rect(rw["north"][0], rw["north"][1], 0.5, 0.7, 3.7, 4.9, mullions=0)  # gable window
    return B
if __name__ == "__main__":
    B = build()
    write_model(REF, "Johnston, John S., House", GERS, B,
      [0.86,0.83,0.76,1],[0.40,0.38,0.36,1],[0.20,0.24,0.28,1], EAVE, 10.75,
      "Manual bespoke from S7+Photos pp.1,3,5,7 viewed. Queen Anne front block on OSM footprint (local uv), SE corner turret conical roof+finial+bracketing to 10.75m, wraparound porch w/ Doric columns/lattice/balustraded roof balcony, hip + intersecting gables, two tripartite bays w/ diamond transoms, 1-story shiplap rear wing gable roof. Eave 6.6m; generic total 15.59m rejected. No generator, no photo textures.",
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
        _repo / "models/montana/by-gers/60ed2286-8ddb-45f6-81cc-7a6dd7ba9247/model.gltf",
        _here.parent / "models-by-gers/60ed2286-8ddb-45f6-81cc-7a6dd7ba9247.gltf",
        _repo / "public/models/montana/84002502.gltf",
        _here / "model.gltf",
        _here / "84002502.gltf",
        _here / "60ed2286-8ddb-45f6-81cc-7a6dd7ba9247.gltf",
    ]
    _existing = [p for p in _cands if p.exists() and p.name != "candidate.gltf"]
    if not _existing:
        raise RuntimeError("county-package candidate: 84002502 wrote no model to any known legacy path: "
                           + ", ".join(str(p) for p in _cands))
    _src = max(_existing, key=lambda p: p.stat().st_mtime)
    if _time.time() - _src.stat().st_mtime > 3600:
        raise RuntimeError(f"county-package candidate: 84002502 freshest legacy model is stale "
                           f"({(_time.time()-_src.stat().st_mtime)/60:.0f} min old): {_src}")
    _sh.copyfile(_src, _here / "candidate.gltf")
    print("candidate.gltf <-", _src)
_county_package_candidate()
