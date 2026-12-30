#!/usr/bin/env python3
"""MANUAL bespoke: Brunswick Hotel, Missoula (90000645).
Read Section 7, viewed Photos p.1 (west facade + clipped corner balcony +
long side receding) and p.3 (long side + blank end, downspout), captions
pp.2,4 (cache-first, no NPS fetch).
Evidence: 2-story triangular painted stretcher-bond low-fire brick hotel,
length E-W parallel tracks, clipped corner, flat roof, four-tier
dentilated brick cornice, 7 north bays / 2 west bays / 6 south bays
separated by brick pilasters, mortar-covered stone foundation, upstairs
narrow 1-over-1 double-hung with two-tier header relief arches + sandstone
sills, south windows bricked in, arched window at SW corner, wood balcony
diagonal braces + metal railing second level SW corner, NW corner recessed
entry (642 Woody) wood door 3x3 lights + ornamental cinder block + wire
gate, fixed ribbon windows west+north with 'The Brunswick Block' painted
wood panels above, 223 Railroad north angled recessed entry door + large
flanking fixed window + protruding wood awning, east-end single door with
transom, large recessed two-pane window in clipped corner ground floor.
FOOTPRINT FLAG (major, provisional low match): Overture/OSM quadrilateral
26.5/10.7/25.3/5.6m has its clipped corner at the EAST/SE end, while text
+ photo p.1 put the clipped corner + balcony at the SW between west (2-bay)
and south (6-bay) facades. Model roots walls in given footprint and puts
balcony/arched door/storefront on the footprint clipped edge (recognition
feature, photo p.1 center) plus a small SW balcony per text; coordinator
should re-match/verify. Height Overture 7.69m kept as cornice top."""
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
 {'gersId':'32e4711f-c941-4473-8f40-a4317236a8e4','version':2,
  'outline':[[-113.9942857,46.8763119],[-113.9945682,46.8764517],[-113.9946258,46.8763631],[-113.9943232,46.8762685],[-113.9942857,46.8763119]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "90000645", "32e4711f-c941-4473-8f40-a4317236a8e4"
H, CORN = 7.69, 6.85   # cornice top / cornice base

def build():
    pts, _ = footprint(GERS); B = Builder(pts); g = B.g
    # edges: e0 north long (E tip->NW), e1 west, e2 south long (W->SE), e3 clipped E
    E = [(pts[i], pts[(i+1) % 4]) for i in range(4)]
    for a, b in E:
        B.wall(a, b, H)
        B.strip(a, b, 0, 0.55, "trim", 0.07)              # stone foundation
        B.strip(a, b, 3.55, 3.78, "trim", 0.10)           # string course
        B.strip(a, b, CORN, CORN+0.28, "wall", 0.16)      # cornice tiers
        B.strip(a, b, CORN+0.28, CORN+0.52, "wall", 0.24)
        B.strip(a, b, H-0.18, H, "trim", 0.30)            # cap
        n, L = B.outward(a, b)
        for i in range(max(3, int(L/0.55))):              # brick dentils
            B.poly(a, b, (i+0.5)/max(3, int(L/0.55)), 0.22,
                   [(-.5, CORN+0.52), (.5, CORN+0.52), (.5, H-0.18), (-.5, H-0.18)], "trim", 0.22)
    # flat roof slab (fan over convex quad) below parapet
    cen = [sum(p[0] for p in pts)/4, sum(p[1] for p in pts)/4]
    for i in range(4):
        g.triangle("roof", P(cen, H-0.22), P(pts[i], H-0.22), P(pts[(i+1) % 4], H-0.22), normal=[0, 1, 0])
    def pilasters(edge, count):
        a, b = E[edge]
        for i in range(count+1):
            t = i/count
            B.poly(a, b, t, 0.68, [(-.5, 0.55), (.5, 0.55), (.5, CORN), (-.5, CORN)], "wall", 0.24)
            B.poly(a, b, t, 0.70, [(-.5, CORN-0.35), (.5, CORN-0.35), (.5, CORN), (-.5, CORN)], "trim", 0.16)
    def upper(edge, count, bricked=False, skip=()):
        a, b = E[edge]
        for i in range(count):
            if i in skip: continue
            t = (i+0.5)/count
            if bricked:  # bricked-in: wall panel in trim arch outline
                B.arch(a, b, t, 0.95, 4.55, 6.55, "wall")
            else:
                B.arch(a, b, t, 0.95, 4.55, 6.55, "accent")
    # north 7 bays, west 2, south 6 bricked upstairs
    pilasters(0, 7); upper(0, 7)
    pilasters(1, 2); upper(1, 2)
    pilasters(2, 6); upper(2, 6, bricked=True, skip=(0,))
    # clipped edge: arched balcony door upstairs (photo p.1 center)
    a, b = E[3]
    B.arch(a, b, 0.5, 1.15, 3.85, 6.35, "accent")
    def balcony(edge, t, w=2.6):
        a, b = E[edge]; n, L = B.outward(a, b)
        cx = a[0]+(b[0]-a[0])*t; cy = a[1]+(b[1]-a[1])*t
        yaw = math.atan2(-(b[1]-a[1])/L, (b[0]-a[0])/L)
        g.box("trim", [cx+n[0]*0.62, 3.82, -(cy+n[1]*0.62)], [w, 0.14, 1.25], yaw=yaw)
        # metal railing: top rail + balusters on outer edge
        ox, oy = cx+n[0]*1.22, cy+n[1]*1.22
        g.box("accent", [ox, 4.78, -oy], [w, 0.07, 0.07], yaw=yaw)
        d = [(b[0]-a[0])/L, (b[1]-a[1])/L]
        for i in range(9):
            s = -w/2 + i*w/8
            g.box("accent", [ox+d[0]*s, 4.32, -(oy+d[1]*s)], [0.05, 0.92, 0.05], yaw=yaw)
        for s in (-w/2+0.25, w/2-0.25):  # diagonal braces (stepped approx)
            for k in range(3):
                off = 0.35+k*0.38
                g.box("trim", [cx+d[0]*s+n[0]*off, 3.55-k*0.28, -(cy+d[1]*s+n[1]*off)],
                      [0.12, 0.12, 0.45], yaw=yaw)
    balcony(3, 0.5, 3.0)
    # SW corner arched window + small balcony per text (e2 west end / e1 south end)
    B.arch(*E[2], 0.045, 0.95, 4.55, 6.55, "accent")
    balcony(2, 0.045, 2.2)
    # --- ground floor ---
    # west: ribbon windows + sign panel, recessed NW entry at north end
    a, b = E[1]
    B.rect(a, b, 0.52, 6.4, 2.45, 3.35, "accent", True, 4)
    B.poly(a, b, 0.52, 6.8, [(-.5, 3.38), (.5, 3.38), (.5, 3.95), (-.5, 3.95)], "accent", 0.09)
    B.door(a, b, 0.93, w=1.15, h0=0.10, h1=2.45, transom=True)
    B.poly(a, b, 0.93, 1.75, [(-.5, 0.05), (.5, 0.05), (.5, 2.95), (-.5, 2.95)], "trim", 0.04)
    B.door(a, b, 0.93, w=1.15, h0=0.10, h1=2.45, transom=True)
    # north: ribbon west portion + sign, 223 Railroad entry, east door
    a, b = E[0]   # t0 east tip .. t1 NW corner
    B.rect(a, b, 0.86, 7.5, 2.45, 3.35, "accent", True, 5)
    B.poly(a, b, 0.86, 7.9, [(-.5, 3.38), (.5, 3.38), (.5, 3.95), (-.5, 3.95)], "accent", 0.09)
    B.door(a, b, 0.52, w=1.10, h0=0.10, h1=2.55, transom=False)       # 223 Railroad
    B.rect(a, b, 0.60, 2.3, 0.55, 2.75, "accent", True, 1)            # flanking fixed window
    n, L = B.outward(a, b); cx = a[0]+(b[0]-a[0])*0.55; cy = a[1]+(b[1]-a[1])*0.55
    yaw = math.atan2(-(b[1]-a[1])/L, (b[0]-a[0])/L)
    g.box("trim", [cx+n[0]*0.55, 3.05, -(cy+n[1]*0.55)], [4.4, 0.10, 1.15], yaw=yaw)  # wood awning
    B.door(a, b, 0.10, w=1.05, h0=0.10, h1=2.45, transom=True)        # east-end door
    B.rect(a, b, 0.30, 1.5, 0.75, 2.75, "accent", True, 1)
    # south ground: mostly bricked panels, one window + door east
    a, b = E[2]
    for i in range(6):
        t = (i+0.5)/6
        if i == 4:
            B.rect(a, b, t, 1.35, 0.75, 2.75, "accent", True, 1)
        elif i == 5:
            B.door(a, b, t, w=1.05, h0=0.10, h1=2.45, transom=True)
        else:
            B.rect(a, b, t, 1.25, 0.85, 2.85, "wall", True, 0)
    # clipped corner ground: large recessed two-pane storefront (photo p.1)
    a, b = E[3]
    B.rect(a, b, 0.5, 2.7, 0.35, 3.15, "accent", True, 1)
    B.poly(a, b, 0.5, 3.1, [(-.5, 3.18), (.5, 3.18), (.5, 3.62), (-.5, 3.62)], "trim", 0.10)
    # downspout at clipped/south corner (photo p.3)
    px, py = pts[3]
    g.cylinder("accent", [px+0.35, 0, -(py-0.25)], 0.09, H-0.3, segments=8)
    return B

def main():
    B = build()
    write_model(REF, "Brunswick Hotel", GERS, B,
                [0.42, 0.27, 0.22, 1], [0.25, 0.24, 0.23, 1], [0.16, 0.20, 0.24, 1],
                H, H,
                "Manual bespoke from NRHP Section 7 and Photos pp.1,3 viewed; 2-story triangular "
                "painted brick, flat roof dentilated cornice 7.69m Overture height, 7N/2W/6S bays. "
                "FOOTPRINT FLAG: clipped corner east in footprint vs SW in text/photo. "
                "No generic generator, no photo textures, sign lettering as panel only.",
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
        _repo / "models/montana/by-gers/32e4711f-c941-4473-8f40-a4317236a8e4/model.gltf",
        _here.parent / "models-by-gers/32e4711f-c941-4473-8f40-a4317236a8e4.gltf",
        _repo / "public/models/montana/90000645.gltf",
        _here / "model.gltf",
        _here / "90000645.gltf",
        _here / "32e4711f-c941-4473-8f40-a4317236a8e4.gltf",
    ]
    _existing = [p for p in _cands if p.exists() and p.name != "candidate.gltf"]
    if not _existing:
        raise RuntimeError("county-package candidate: 90000645 wrote no model to any known legacy path: "
                           + ", ".join(str(p) for p in _cands))
    _src = max(_existing, key=lambda p: p.stat().st_mtime)
    if _time.time() - _src.stat().st_mtime > 3600:
        raise RuntimeError(f"county-package candidate: 90000645 freshest legacy model is stale "
                           f"({(_time.time()-_src.stat().st_mtime)/60:.0f} min old): {_src}")
    _sh.copyfile(_src, _here / "candidate.gltf")
    print("candidate.gltf <-", _src)
_county_package_candidate()
