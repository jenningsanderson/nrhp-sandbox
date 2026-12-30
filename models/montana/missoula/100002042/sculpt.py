#!/usr/bin/env python3
"""MANUAL bespoke: Mineral Peak Lookout (100002042), Lolo NF, 1936-pattern L-4.
Read S7 + Text-PDF Photos pp.17-20 (Photos PDF fetch returned placeholder image).
Evidence: 14x14ft wood-frame house, pyramidal roof sawn cedar shingles stained
green, atop 53-ft straight timber tower, four-section straight-leg tower braced
with four guy wires attached at top of third section, drop (V-Rustic) siding lower
walls, galvanized stovepipe above south roof slope, entry east end of south wall
original wood door 4 lights over panel, ribbon of four 9-light windows west of
door on south, other three walls ribbon of five 4-light sashes (centre casement),
most original top-hinged shutters retained (closed; south next-to-door removed),
frame outriggers all sides, 3-ft catwalk all four walls, 2x6 deck, 4x4 posts +
2x4 rails, concrete step south to four-flight stair, board treads, 2x4 handrails,
landings top of flights 1-3, catwalk opening west side at top of flight 4.
Noncontributing radio repeater 25ft NW NOT modeled. Footprint 5.2m square OSM
approx catwalk extent (14ft house + 3ft catwalk = 6.1m); house/tower evidence
dims used, centred on footprint. Heights: tower top/catwalk 16.15m (53ft),
house eave 18.8m, roof peak 20.4m. Local x east, y north, door south-east.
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
 {'gersId':'6c9716f0-b2d5-4e4a-a0b6-65cbf7cc3b69','version':1,
  'outline':[[-113.8131456,47.0035364],[-113.8132129,47.0035356],[-113.8132118,47.0034894],[-113.8131445,47.0034902],[-113.8131456,47.0035364]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "100002042", "6c9716f0-b2d5-4e4a-a0b6-65cbf7cc3b69"
TOWER, EAVE, TOTAL = 16.15, 18.8, 20.4
HH = 2.13          # house half-width (14ft)
CH = 3.05          # catwalk half-width (house + 3ft)

def build():
    pts, b = footprint(GERS); B = Builder(pts); g = B.g
    def beam(p1, p2, w, mat="accent"):
        # ribbon beam between plan/height points (x,y,h), width w, double-sided material
        d = [p2[0]-p1[0], p2[1]-p1[1], p2[2]-p1[2]]; L = math.sqrt(sum(v*v for v in d)) or 1
        d = [v/L for v in d]
        # perpendicular: cross with horizontal radial approx (use z axis unless parallel)
        perp = [d[1]*1-d[2]*0, d[2]*0-d[0]*1, 0]  # cross(d,[0,0,1]) in plan coords
        pl = math.hypot(perp[0], perp[1])
        if pl < 0.2: perp = [1, 0, 0]; pl = 1
        perp = [perp[0]/pl*w/2, perp[1]/pl*w/2, 0]
        a = [p1[0]+perp[0], p1[2], -(p1[1]+perp[1])]
        bb = [p1[0]-perp[0], p1[2], -(p1[1]-perp[1])]
        c = [p2[0]-perp[0], p2[2], -(p2[1]-perp[1])]
        dd = [p2[0]+perp[0], p2[2], -(p2[1]+perp[1])]
        g.quad(mat, a, bb, c, dd, u=1, v=1)
        # second ribbon rotated 90deg around axis approx via vertical offset
        a2 = [p1[0], p1[2]+w/2, -p1[1]]; b2 = [p1[0], p1[2]-w/2, -p1[1]]
        c2 = [p2[0], p2[2]-w/2, -p2[1]]; d2 = [p2[0], p2[2]+w/2, -p2[1]]
        g.quad(mat, a2, b2, c2, d2, u=1, v=1)
    def leg_half(h):  # slight splay: base half 2.95 -> top 2.25
        return 2.95 - 0.70 * (h / TOWER)
    corners = [(1, 1), (1, -1), (-1, -1), (-1, 1)]
    # legs (beam segments per section) + concrete footings
    for (sx, sy) in corners:
        B.box("trim", sx*2.95-0.35, sx*2.95+0.35, sy*2.95-0.35, sy*2.95+0.35, 0, 0.45)
        for i in range(4):
            h0, h1 = i*TOWER/4, (i+1)*TOWER/4
            beam((sx*leg_half(h0), sy*leg_half(h0), h0), (sx*leg_half(h1), sy*leg_half(h1), h1), 0.30)
    # horizontal girts + X bracing each face each section
    for i in range(4):
        h0, h1 = i*TOWER/4, (i+1)*TOWER/4
        for k in range(4):
            s1, s2 = corners[k], corners[(k+1) % 4]
            p = lambda s, h: (s[0]*leg_half(h), s[1]*leg_half(h), h)
            beam(p(s1, h1), p(s2, h1), 0.18)                    # girt
            beam(p(s1, h0+0.15), p(s2, h1-0.15), 0.13)         # X
            beam(p(s2, h0+0.15), p(s1, h1-0.15), 0.13)
    # guy wires from top of third section to ground anchors
    hg = 3*TOWER/4
    for (sx, sy) in corners:
        beam((sx*leg_half(hg), sy*leg_half(hg), hg), (sx*8.6, sy*8.6, 0.7), 0.045, mat="accent")
        B.column(sx*8.6, sy*8.6, 0, 0.9, r=0.09, mat="accent", square=True)
    # four-flight switchback stair inside tower: S flight E-ward, E, N, W to catwalk opening
    flights = [((-2.2, -2.45), (2.2, -2.45)), ((2.45, -2.2), (2.45, 2.2)),
               ((2.2, 2.45), (-2.2, 2.45)), ((-2.45, 2.2), (-2.45, -0.6))]
    B.box("trim", -2.9, -1.9, -3.3, -2.5, 0, 0.35)              # concrete step south
    for fi, ((x0, y0), (x1, y1)) in enumerate(flights):
        hbase = fi * TOWER/4; n = 13
        for i in range(n):
            t = (i+0.5)/n; x, y = x0+(x1-x0)*t, y0+(y1-y0)*t
            h = hbase + (i+1)/n * TOWER/4
            if abs(x1-x0) > abs(y1-y0):
                B.box("accent", x-0.17, x+0.17, y-0.42, y+0.42, h-0.09, h)
            else:
                B.box("accent", x-0.42, x+0.42, y-0.17, y+0.17, h-0.09, h)
        # handrail: sloped beam offset outward
        ox = 0.45 if x0 == x1 and x0 > 0 else (-0.45 if x0 == x1 else 0)
        oy = 0.45 if y0 == y1 and y0 > 0 else (-0.45 if y0 == y1 else 0)
        beam((x0+ox, y0+oy, hbase+0.95), (x1+ox, y1+oy, hbase+TOWER/4+0.95), 0.09)
        if fi < 3:  # landing
            B.box("accent", x1-0.55, x1+0.55, y1-0.55, y1+0.55, hbase+TOWER/4-0.12, hbase+TOWER/4)
    # catwalk deck + railing (opening west side approximated by gap in west rail)
    B.box("accent", -CH, CH, -CH, CH, TOWER-0.14, TOWER)
    for seg in [([-CH, -CH], [CH, -CH]), ([CH, -CH], [CH, CH]), ([CH, CH], [-CH, CH])]:
        for h in (TOWER+0.5, TOWER+0.95):
            B.strip(seg[0], seg[1], h, h+0.09, "accent", 0)
        for i in range(7):
            t = i/6; x = seg[0][0]+(seg[1][0]-seg[0][0])*t; y = seg[0][1]+(seg[1][1]-seg[0][1])*t
            B.column(x, y, TOWER, TOWER+1.0, r=0.06, mat="accent", square=True)
    for seg in [([-CH, CH], [-CH, 0.7]), ([-CH, -0.9], [-CH, -CH])]:   # west rail w/ stair opening
        for h in (TOWER+0.5, TOWER+0.95):
            B.strip(seg[0], seg[1], h, h+0.09, "accent", 0)
        for i in range(4):
            t = i/3; x = seg[0][0]; y = seg[0][1]+(seg[1][1]-seg[0][1])*t
            B.column(x, y, TOWER, TOWER+1.0, r=0.06, mat="accent", square=True)
    # house walls: lower V-rustic siding + upper wall to eave
    faces = {"south": ([-HH, -HH], [HH, -HH]), "east": ([HH, -HH], [HH, HH]),
             "north": ([HH, HH], [-HH, HH]), "west": ([-HH, HH], [-HH, -HH])}
    for name, (a, bb) in faces.items():
        B.wall(a, bb, EAVE, "wall", TOWER, 0)
        B.strip(a, bb, TOWER+1.02, TOWER+1.14, "trim", 0.05)    # sill band under ribbon
    # window ribbons: south 4x 9-light west of door; others 5x 4-light
    s = faces["south"]
    for i in range(4):
        B.rect(s[0], s[1], 0.10+i*0.155, 0.58, TOWER+1.18, TOWER+2.42, mat="accent", trim=True, mullions=2)
    B.door(s[0], s[1], 0.84, w=0.85, h0=TOWER, h1=TOWER+2.05, transom=False)
    for name in ("east", "north", "west"):
        f = faces[name]
        for i in range(5):
            B.rect(f[0], f[1], 0.11+i*0.195, 0.66, TOWER+1.18, TOWER+2.42, mat="accent", trim=True, mullions=1)
    # top-hinged shutters propped open above ribbons + outrigger struts (photo pp.17,20)
    for name, (a, bb) in faces.items():
        # shutter panel as sloped quad above ribbon
        n, L = B.outward(a, bb)
        p1 = [a[0]+n[0]*0.06, a[1]+n[1]*0.06]; p2 = [bb[0]+n[0]*0.06, bb[1]+n[1]*0.06]
        q1 = [a[0]+n[0]*0.95, a[1]+n[1]*0.95]; q2 = [bb[0]+n[0]*0.95, bb[1]+n[1]*0.95]
        if name == "south":  # shutter next to door removed: shorten panel to west portion
            p2 = [a[0]+(bb[0]-a[0])*0.68+n[0]*0.06, a[1]+n[1]*0.06]
            q2 = [a[0]+(bb[0]-a[0])*0.68+n[0]*0.95, a[1]+n[1]*0.95]
        g.quad("trim", P(p1, TOWER+2.52), P(p2, TOWER+2.52), P(q2, TOWER+2.95), P(q1, TOWER+2.95), u=3, v=1)
        for t in (0.15, 0.5, 0.85):
            x = a[0]+(bb[0]-a[0])*t; y = a[1]+(bb[1]-a[1])*t
            beam((x, y, TOWER+1.25), (x+n[0]*0.9, y+n[1]*0.9, TOWER+2.9), 0.06)
    # pyramidal roof (green-stained cedar) + stovepipe south slope
    B.hip(-HH, HH, -HH, HH, EAVE, TOTAL, inset=HH+0.28, mat="roof", over=0.42)
    B.column(0.7, -1.15, TOTAL-0.85, TOTAL+0.55, r=0.11, mat="accent")
    g.cylinder("accent", [0.7, TOTAL+0.55, 1.15], 0.17, 0.12, segments=10)
    return B

if __name__ == "__main__":
    B = build()
    write_model(REF, "Mineral Peak Lookout", GERS, B,
        [0.68, 0.63, 0.54, 1], [0.32, 0.42, 0.34, 1], [0.30, 0.24, 0.18, 1], EAVE, TOTAL,
        "Manual bespoke from S7 + Text-PDF Photos pp.17-20 viewed (Photos PDF placeholder). "
        "14x14ft L-4 lookout house, pyramidal green-cedar roof, ribbon windows + top-hinged shutters/outriggers, "
        "3ft catwalk w/ railing, atop 53ft four-section timber tower w/ X bracing, four-flight stair, guy wires. "
        "Eave 18.8m total 20.4m incl stovepipe approx. Noncontributing radio repeater excluded. "
        "Footprint 5.2m sq approx catwalk. No generator, no photo textures.",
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
        _repo / "models/montana/by-gers/6c9716f0-b2d5-4e4a-a0b6-65cbf7cc3b69/model.gltf",
        _here.parent / "models-by-gers/6c9716f0-b2d5-4e4a-a0b6-65cbf7cc3b69.gltf",
        _repo / "public/models/montana/100002042.gltf",
        _here / "model.gltf",
        _here / "100002042.gltf",
        _here / "6c9716f0-b2d5-4e4a-a0b6-65cbf7cc3b69.gltf",
    ]
    _existing = [p for p in _cands if p.exists() and p.name != "candidate.gltf"]
    if not _existing:
        raise RuntimeError("county-package candidate: 100002042 wrote no model to any known legacy path: "
                           + ", ".join(str(p) for p in _cands))
    _src = max(_existing, key=lambda p: p.stat().st_mtime)
    if _time.time() - _src.stat().st_mtime > 3600:
        raise RuntimeError(f"county-package candidate: 100002042 freshest legacy model is stale "
                           f"({(_time.time()-_src.stat().st_mtime)/60:.0f} min old): {_src}")
    _sh.copyfile(_src, _here / "candidate.gltf")
    print("candidate.gltf <-", _src)
_county_package_candidate()
