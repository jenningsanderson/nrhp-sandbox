#!/usr/bin/env python3
"""MANUAL bespoke: Potomac School (92000244), 1913, Kennedy partnership.
Read Section 7 + continuation, Photos pp.1,3,5,7,9,11 (captions 2,4,6...:
north, west ca.1910, west, SW oblique, south, east).
Evidence: 'raised 1-1/2-story, brick school'; 'gently-pitched hipped roof,
wide eaves'; 'central tower with a steeple dominates the primary facade'
(west); red dressed brick first story over darker red basement soldier
course; west 'five windows grouped on the first story, above groups of
three on the basement' each side of tower; tower doorway pair slab doors,
8-light transom, narrow sidelights, segmental arches; shingled upper tower
'three round-headed windows', center larger; square belfry panelled wood,
round-arched louver vents, 'steep, pyramidal roof with slender metal finial
capped by a metal knob'; hipped dormers paired (west) / triple (N,S);
north side entrance projecting, hipped roof; south single tall window;
east echoes west, 1991 square addition center-east, flat roof, recessed
double doors; brick chimney(s) rear/east roof (photo p.11 two).
FOOTPRINT: OSM polygon main x[-10.5,7.55] y[-13,13] + east addition bump
x[7.5,14.1] y[-4.9,4.9] - good fit. West edge straight (no tower bump), so
tower front at x=-10.55 and west wing planes inset to x=-9.0, i.e. tower
projects from facade plane within footprint. North entrance projection
extends ~1.2m beyond straight north edge (OSM simplification, flagged).
Small gabled shed south (photos) is separate, NOT modeled.
Heights: Overture height 6.40 = eave (fits raised basement+first story);
hip ridge 8.7, belfry cornice 10.7, pyramidal top 12.7, finial 13.9 by
photo proportion. Manifest total 16.78 (generator spire) rejected.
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
 {'gersId':'d6808904-605c-490e-baec-30d6f8f710fb','version':2,
  'outline':[[-113.5795672,46.881687],[-113.5798049,46.8816859],[-113.5798026,46.881451],[-113.5795664,46.8814521],[-113.5795671,46.8815249],[-113.5794803,46.8815253],[-113.5794812,46.8816132],[-113.5795664,46.8816128],[-113.5795672,46.881687]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "92000244", "d6808904-605c-490e-baec-30d6f8f710fb"
EAVE, RIDGE = 6.4, 9.0

def build():
    pts, b = footprint(GERS); B = Builder(pts); g = B.g
    x0, x1, y0, y1 = -9.0, 7.55, -13.0, 13.0   # main block (west plane inset)
    faces = {"west": ([x0, y0], [x0, y1]), "north": ([x0, y1], [x1, y1]),
             "east": ([x1, y1], [x1, y0]), "south": ([x1, y0], [x0, y0])}
    for seg in faces.values():
        B.wall(seg[0], seg[1], EAVE, "wall")
        B.strip(seg[0], seg[1], 0, 2.0, "accent", 0.04)     # darker basement brick
        B.strip(seg[0], seg[1], 2.0, 2.22, "trim", 0.09)    # soldier-course band
        B.strip(seg[0], seg[1], 5.85, EAVE, "trim", 0.14)   # wide-eave cornice/frieze
    B.hip(x0, x1, y0, y1, EAVE, RIDGE, inset=6.2, mat="roof", over=0.55)
    # west wings: 5 tall segmental-arch windows + 3 basement, each side
    w = faces["west"]
    for sgn in (1, -1):
        for i in range(5):
            yy = sgn * (3.9 + i * 1.85)
            B.arch(w[0], w[1], (yy - y0) / (y1 - y0), 1.05, 2.65, 5.45)
        for i in range(3):
            yy = sgn * (4.8 + i * 2.7)
            B.rect(w[0], w[1], (yy - y0) / (y1 - y0), 1.0, 0.75, 1.65, mullions=1)
    # east wings: 4 tall + basement each side (addition covers center)
    e = faces["east"]
    for sgn in (1, -1):
        for i in range(4):
            yy = sgn * (6.2 + i * 1.95)
            B.arch(e[0], e[1], (y1 - yy) / (y1 - y0), 1.05, 2.65, 5.45)
            B.rect(e[0], e[1], (y1 - yy) / (y1 - y0), 1.0, 0.75, 1.65, mullions=1)
    # south: single centered tall window (text/photo p.9)
    s = faces["south"]
    B.arch(s[0], s[1], 0.52, 1.1, 2.65, 5.45)
    B.rect(s[0], s[1], 0.52, 1.0, 0.75, 1.65, mullions=1)
    # north: plain, small windows flanking side entrance
    n = faces["north"]
    for t in (0.18, 0.82):
        B.arch(n[0], n[1], t, 1.05, 2.65, 5.45)
    # --- central west tower ---
    tx0, tx1, ty = -10.55, -7.7, 2.35
    tfaces = {"front": ([tx0, -ty], [tx0, ty]), "north": ([tx0, ty], [tx1, ty]),
              "south": ([tx1, -ty], [tx0, -ty])}
    for seg in tfaces.values():
        B.wall(seg[0], seg[1], EAVE, "wall")
        B.strip(seg[0], seg[1], 0, 2.0, "accent", 0.04)
        B.strip(seg[0], seg[1], 5.85, EAVE, "trim", 0.14)
    f = tfaces["front"]
    B.door(f[0], f[1], 0.5, w=1.7, h0=1.05, h1=3.35, double=True, transom=True)
    B.steps(f[0], f[1], 0.5, w=2.4, top=1.05, n=4)
    for t in (0.16, 0.84):  # narrow 8-light sidelights
        B.rect(f[0], f[1], t, 0.42, 1.35, 3.5, mullions=0)
    B.rect(f[0], f[1], 0.5, 1.2, 4.35, 5.5, mullions=1)  # tower window above door
    # shingled upper tower (light, dormer-like into roof)
    ux0, ux1, uy = -10.3, -7.9, 2.1
    ufaces = {"front": ([ux0, -uy], [ux0, uy]), "north": ([ux0, uy], [ux1, uy]),
              "south": ([ux1, -uy], [ux0, -uy]), "back": ([ux1, uy], [ux1, -uy])}
    for seg in ufaces.values():
        B.wall(seg[0], seg[1], 8.35, "trim", EAVE, 0)
    uf = ufaces["front"]
    B.arch(uf[0], uf[1], 0.5, 1.05, 6.75, 8.05)            # center round-head, larger
    for t in (0.15, 0.85):
        B.arch(uf[0], uf[1], t, 0.55, 6.85, 7.85)
    B.arch(ufaces["north"][0], ufaces["north"][1], 0.5, 0.8, 6.85, 7.95)
    B.arch(ufaces["south"][0], ufaces["south"][1], 0.5, 0.8, 6.85, 7.95)
    B.hip(ux0, ux1, -uy, uy, 8.35, 8.95, inset=1.15, mat="roof", over=0.35)
    # square belfry, panelled wood (light), arched louver vents all faces
    bx0, bx1, by = -9.95, -8.25, 1.5
    bfaces = {"front": ([bx0, -by], [bx0, by]), "north": ([bx0, by], [bx1, by]),
              "south": ([bx1, -by], [bx0, -by]), "back": ([bx1, by], [bx1, -by])}
    for seg in bfaces.values():
        B.wall(seg[0], seg[1], 10.65, "trim", 8.9, 0)
        B.strip(seg[0], seg[1], 10.45, 10.7, "trim", 0.16)  # prominent cornice
        B.arch(seg[0], seg[1], 0.5, 1.25, 9.25, 10.35, mat="accent")
    B.hip(bx0, bx1, -by, by, 10.7, 12.7, inset=1.45, mat="roof", over=0.32)
    g.cylinder("accent", [(-9.1), 12.65, 0], 0.035, 1.25, segments=8)  # finial
    g.sphere("accent", [-9.1, 13.9, 0], 0.11, segments=10, rings=6)    # knob
    # --- hipped dormers: paired west x2, triple north & south ---
    def dormer(cx, cy, facing, nw):
        # shingled box + hip cap; facing = outward unit (dx,dy)
        wdt, dep, h0, h1 = 1.35 * nw, 1.7, 6.55, 7.85
        if facing[0]:  # faces E/W: width along y
            B.box("trim", cx - dep/2, cx + dep/2, cy - wdt/2, cy + wdt/2, h0, h1)
            B.hip(cx - dep/2, cx + dep/2, cy - wdt/2, cy + wdt/2, h1, h1 + 0.55,
                  inset=wdt/2 - 0.2, mat="roof", over=0.22)
            seg = ([cx + facing[0]*dep/2, cy - wdt/2], [cx + facing[0]*dep/2, cy + wdt/2])
            if facing[0] < 0: seg = (seg[1], seg[0])
        else:
            B.box("trim", cx - wdt/2, cx + wdt/2, cy - dep/2, cy + dep/2, h0, h1)
            B.hip(cx - wdt/2, cx + wdt/2, cy - dep/2, cy + dep/2, h1, h1 + 0.55,
                  inset=wdt/2 - 0.2, mat="roof", over=0.22)
            seg = ([cx - wdt/2, cy + facing[1]*dep/2], [cx + wdt/2, cy + facing[1]*dep/2])
            if facing[1] < 0: seg = (seg[1], seg[0])
        for i in range(nw):
            B.rect(seg[0], seg[1], (i + 0.5) / nw, 0.85, 6.85, 7.65, mullions=1)
    dormer(-7.1, 6.8, (-1, 0), 2); dormer(-7.1, -6.8, (-1, 0), 2)
    dormer(-0.7, 10.6, (0, 1), 3); dormer(-0.7, -10.6, (0, -1), 3)
    dormer(5.2, 6.8, (1, 0), 2); dormer(5.2, -6.8, (1, 0), 2)  # east, inferred echo
    # --- north side entrance projection, hipped roof ---
    B.box("wall", -2.1, 0.7, 12.6, 14.15, 0, 3.5)
    B.box("accent", -2.14, 0.74, 12.6, 14.19, 0, 1.4)
    B.hip(-2.1, 0.7, 12.6, 14.15, 3.5, 4.35, inset=0.9, mat="roof", over=0.3)
    nf = ([-2.1, 14.15], [0.7, 14.15])
    B.door(nf[0], nf[1], 0.5, w=1.5, h0=0.55, h1=2.85, double=True, transom=False)
    B.steps(nf[0], nf[1], 0.5, w=2.0, top=0.55, n=2)
    # --- 1991 east addition (footprint bump), flat roof ---
    ax0, ax1, ay = 7.55, 14.08, 4.87
    afaces = {"east": ([ax1, -ay], [ax1, ay]), "north": ([ax0, ay], [ax1, ay]),
              "south": ([ax1, -ay], [ax0, -ay])}
    for seg in afaces.values():
        B.wall(seg[0], seg[1], 5.55, "wall")
        B.strip(seg[0], seg[1], 0, 1.9, "accent", 0.04)
        B.strip(seg[0], seg[1], 5.3, 5.6, "trim", 0.13)   # wooden cornice, flat roof
    B.box("roof", ax0, ax1, -ay, ay, 5.5, 5.68)
    af = afaces["east"]
    B.door(af[0], af[1], 0.5, w=1.8, h0=0.35, h1=2.75, double=True, transom=False)
    for t in (0.18, 0.82):
        B.arch(af[0], af[1], t, 0.95, 2.5, 4.7)
    B.rect(afaces["north"][0], afaces["north"][1], 0.55, 0.9, 2.4, 4.3, mullions=1)
    B.rect(afaces["south"][0], afaces["south"][1], 0.45, 0.9, 2.4, 4.3, mullions=1)
    # brick chimneys on east roof plane (photo p.11, two)
    B.chimney(5.3, 3.6, 7.2, 9.7, w=0.75, mat="wall")
    B.chimney(5.3, -3.6, 7.2, 9.7, w=0.75, mat="wall")
    return B

if __name__ == "__main__":
    B = build()
    write_model(REF, "Potomac School", GERS, B,
                [0.55, 0.30, 0.24, 1], [0.36, 0.34, 0.32, 1],
                [0.33, 0.25, 0.23, 1], EAVE, 13.9,
                "Manual bespoke from Section 7 + Photos pp.1,3,5,7,9,11 viewed. "
                "Red brick raised 1.5-story, eave 6.4m (Overture height), gently "
                "pitched hip ridge 9.0m, darker basement band, 5+5 tall west "
                "windows, central west tower with shingled upper stage, white "
                "belfry, pyramidal roof + finial to 13.9m, hipped dormers, north "
                "entrance, 1991 east addition in footprint bump. No generator, "
                "no photo textures.", texture="brick")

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
        _repo / "models/montana/by-gers/d6808904-605c-490e-baec-30d6f8f710fb/model.gltf",
        _here.parent / "models-by-gers/d6808904-605c-490e-baec-30d6f8f710fb.gltf",
        _repo / "public/models/montana/92000244.gltf",
        _here / "model.gltf",
        _here / "92000244.gltf",
        _here / "d6808904-605c-490e-baec-30d6f8f710fb.gltf",
    ]
    _existing = [p for p in _cands if p.exists() and p.name != "candidate.gltf"]
    if not _existing:
        raise RuntimeError("county-package candidate: 92000244 wrote no model to any known legacy path: "
                           + ", ".join(str(p) for p in _cands))
    _src = max(_existing, key=lambda p: p.stat().st_mtime)
    if _time.time() - _src.stat().st_mtime > 3600:
        raise RuntimeError(f"county-package candidate: 92000244 freshest legacy model is stale "
                           f"({(_time.time()-_src.stat().st_mtime)/60:.0f} min old): {_src}")
    _sh.copyfile(_src, _here / "candidate.gltf")
    print("candidate.gltf <-", _src)
_county_package_candidate()
