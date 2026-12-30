#!/usr/bin/env python3
"""Ebert Ranch (Home Ranch house), Livingston vicinity (1892). Bespoke model.
Evidence: nomination Text description p.62 (read); Photos p.1 viewed
(front elevation looking west).
Form: 1.5-story Queen Anne, irregular compact rectilinear plan 32 x 56 ft,
main-floor rock-faced random ashlar local sandstone w/ red mortar, flat-crowned
HIP roof main+back blocks, THREE dormers w/ shingled gables, THREE brick
chimneys, large OCTAGONAL bay w/ TENT roof on one side (photo: SE corner tower
bay, conical shingled cap, finial), front wooden porch w/ shingled 'mansard'
roof + FOUR box posts, rear wood screen porch, garage behind excluded.
Footprint 19.8(E-W) x 10.1(N-S)m: e0 = east front (10.1m ~ 32ft), e3 south, e1 north, e2 west."""
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
import sys, math
from pathlib import Path
sys.path.insert(0, str((_REPO / 'pipeline/manual')))
from _batch2_builder import B
import footprints
FOOTPRINTS=[
 {'gersId':'6acdf9ba-25fc-4691-899c-2961e915624c','version':5,
  'outline':[[-110.520428,45.70068],[-110.520428,45.700771],[-110.520683,45.700771],[-110.520683,45.70068],[-110.520428,45.70068]]},
]
footprints.use(FOOTPRINTS, name='Ebert Ranch')
from _batch2_finish import finish, panels

def openings(b, edge_idx, count, h0, h1, w=0.9, arch=False, door_at=None):
    """Bespoke openings with deeper offsets than builder default so trim/glass
    do not z-fight in painter renders (render1 bowtie artifact)."""
    a, c = b.edges()[edge_idx]; n, L = b.outward(a, c)
    d = [(c[0]-a[0])/L, (c[1]-a[1])/L]
    for k in range(count):
        t = (k+1)/(count+1); m = "door" if door_at is not None and k == door_at else "glass"
        hh0 = 0.05 if m == "door" else h0
        pts2 = [(-w/2, hh0), (w/2, hh0), (w/2, h1)]
        if arch:
            for i in range(1, 7):
                ang = math.pi*i/6; pts2.append((w/2*math.cos(ang), h1+w/2*math.sin(ang)*0.8))
            pts2.append((-w/2, h1))
        else:
            pts2.append((-w/2, h1))
        for scale, mm, off in [(1.28, "trim", 0.05), (1.0, m, 0.16)]:
            cx2 = a[0]+(c[0]-a[0])*t+n[0]*off; cy2 = a[1]+(c[1]-a[1])*t+n[1]*off
            poly = [[cx2+d[0]*u*scale, h, -(cy2+d[1]*u*scale)] for u, h in pts2]
            cen = [sum(p[i] for p in poly)/len(poly) for i in range(3)]
            for i in range(len(poly)):
                b.tri(mm, cen, poly[i], poly[(i+1) % len(poly)])

def prism_roof(b, eave, ridge, axis):
    """True gable prism over footprint rectangle: 2 slopes + gable triangles,
    replacing builder fan roof which read as hip/pyramid in render1."""
    ax = axis; perp = [-ax[1], ax[0]]
    proj = [(p[0]-b.cx)*ax[0]+(p[1]-b.cy)*ax[1] for p in b.pts]
    side = [(p[0]-b.cx)*perp[0]+(p[1]-b.cy)*perp[1] for p in b.pts]
    a0, a1, s0, s1 = min(proj)-0.35, max(proj)+0.35, min(side)-0.35, max(side)+0.35
    def pt(aa, ss): return [b.cx+ax[0]*aa+perp[0]*ss, b.cy+ax[1]*aa+perp[1]*ss]
    for ss in (s0, s1):
        b.quad("roof", b.P(pt(a0, ss), eave), b.P(pt(a1, ss), eave),
               b.P(pt(a1, (s0+s1)/2), ridge), b.P(pt(a0, (s0+s1)/2), ridge))
    for aa in (a0+0.35, a1-0.35):
        b.tri("wall", b.P(pt(aa, s0+0.35), eave), b.P(pt(aa, s1-0.35), eave),
              b.P(pt(aa, (s0+s1)/2), ridge))

b = B("79001412", wall=(0.72,0.62,0.48), roof=(0.38,0.33,0.29),
      trim=(0.92,0.89,0.82), accent=(0.55,0.32,0.24))
b.colors["stone"] = (0.68,0.58,0.45)
EAVE, RIDGE = 3.7, 6.1  # 1.5 story + flat-crowned hip (photo); ML h 4.52 = eave-ish
b.walls(EAVE, 0.0, "stone")                       # rock-faced ashlar sandstone
b.gable_roof(EAVE, RIDGE, axis=[1, 0], hip=True)  # flat-crowned hip, ridge E-W
# front cross-gable over east facade (photo: shingled gable, attic window)
gx = 7.9  # east wall x; footprint y[-4.02,6.04], front centre y=1.01 (review fix: was y=0)
FC=1.01
b.tri("trim", b.P([gx, FC-2.6], EAVE), b.P([gx, FC+2.6], EAVE), b.P([gx, FC], 6.35))  # shingled gable, pale in photo
b.quad("roof", b.P([gx+0.25, FC-2.85], EAVE), b.P([gx+0.25, FC], 6.5),
       b.P([gx-4.6, FC], 6.5), b.P([gx-4.6, FC-2.85], EAVE+0.55))
b.quad("roof", b.P([gx+0.25, FC], 6.5), b.P([gx+0.25, FC+2.85], EAVE),
       b.P([gx-4.6, FC+2.85], EAVE+0.55), b.P([gx-4.6, FC], 6.5))
b.box("glass", gx+0.08, FC, 4.55, 5.75, 0.1, 0.75)  # attic window in gable
# octagonal bay + tent roof at SE corner (photo left, looking west = south)
bx, by, R = 7.3, -3.2, 1.6  # SE corner; review: was R1.95 centred on corner, protruding ~2m
oct_pts = [[bx+R*math.cos(math.radians(22.5+45*i)), by+R*math.sin(math.radians(22.5+45*i))]
           for i in range(8)]
b.walls(2.6, 0.0, "stone", oct_pts)       # stone base (photo)
b.walls(4.6, 2.6, "trim", oct_pts)        # shingled upper octagon (photo, pale)
apex = [bx, 7.6, -by]                     # steep tent roof (photo)
for i in range(8):
    b.tri("roof", b.P(oct_pts[i], 4.6), b.P(oct_pts[(i+1) % 8], 4.6), apex)
b.box("accent", bx, by, 7.55, 7.95, 0.12, 0.12)  # finial
b.box("glass", bx+R*0.98, by, 1.15, 2.4, 0.1, 0.8)   # bay window, east facet
b.box("glass", bx+R*0.7, by-R*0.7, 3.1, 4.1, 0.7, 0.7)  # upper bay window (photo)
# front porch: mansard-ish slab, 4 box posts (porch() gives 2, add inner pair)
b.porch(0, width_frac=0.92, h=3.05, depth=2.25)
for t in (0.36, 0.64):
    a, c = b.edges()[0]; n, L = b.outward(a, c)
    b.box("trim", a[0]+(c[0]-a[0])*t+n[0]*2.25, a[1]+(c[1]-a[1])*t+n[1]*2.25,
          0.0, 2.8, 0.2, 0.2)
# rear screen porch (west e2), low wood box
a, c = b.edges()[2]; n, L = b.outward(a, c)
b.box("wall", (a[0]+c[0])/2+n[0]*1.1, (a[1]+c[1])/2+n[1]*1.1, 0.0, 2.55, 2.2, 6.4)
b.box("roof", (a[0]+c[0])/2+n[0]*1.1, (a[1]+c[1])/2+n[1]*1.1, 2.55, 2.72, 2.5, 6.7)
# dormers: 2 south slope + 1 north slope, shingled gables
for dx, dy, sgn in [(-4.5, -3.2, -1), (1.5, -3.2, -1), (-1.5, 5.2, 1)]:  # walls y=-4.02/+6.04
    b.box("wall", dx, dy, EAVE-0.1, EAVE+1.25, 1.25, 1.15)
    b.tri("wall", b.P([dx-0.62, dy+0.58*sgn], EAVE+1.25),
          b.P([dx+0.62, dy+0.58*sgn], EAVE+1.25), b.P([dx, dy+0.58*sgn], EAVE+1.95))
    b.quad("roof", b.P([dx-0.75, dy+0.7*sgn], EAVE+1.25), b.P([dx, dy+0.7*sgn], EAVE+2.05),
           b.P([dx, dy-0.7*sgn], EAVE+2.05), b.P([dx-0.75, dy-0.7*sgn], EAVE+1.25))
    b.quad("roof", b.P([dx, dy+0.7*sgn], EAVE+2.05), b.P([dx+0.75, dy+0.7*sgn], EAVE+1.25),
           b.P([dx+0.75, dy-0.7*sgn], EAVE+1.25), b.P([dx, dy-0.7*sgn], EAVE+2.05))
    b.box("glass", dx, dy+0.62*sgn, EAVE+0.25, EAVE+1.1, 0.65, 0.08)
for dx, dy in [(-6.5, 1.8), (0.5, 0.2), (5.0, 1.8)]:  # three brick chimneys, ridge y~1
    b.chimney(dx-b.cx, dy-b.cy, h=RIDGE+0.85)
panels(b, 0, 3, 1.05, 2.75, w=0.95, door_at=1)  # east front behind porch
panels(b, 3, 4, 1.05, 2.75, w=0.95)             # south
panels(b, 1, 4, 1.05, 2.75, w=0.95)             # north
panels(b, 2, 2, 1.05, 2.75, w=0.95)             # west
finish(b, eave=EAVE, total=7.95,
  height_source="1.5-story form + hip/tent roofs from Photos p.1; Overture ML height 4.52m treated as eave-level read, total higher",
  gaps=["Garage behind house (hip roof, sheet-metal cupola, weathervane) excluded - separate building",
        "Ashlar coursing/red mortar, porch mansard shingle detail not modeled",
        "Dormer placement inferred (text: three dormers; photo shows front gable + tower)",
        "Sandstone/shingle colours estimated (B/W photo; text: local sandstone)"],
  mismatch="Footprint 19.8 x 10.1m (199 m2) vs nomination plan 32x56 ft (9.75x17.07m, 166 m2): ML outline likely includes porch/bay. Front width 10.1m matches 32ft. Acceptable, flagged.",
  quotes=["1-1/2-story structure with an irregular, but compact, rectilinear plan (32' x 56')",
          "Main floor walls are rock-faced, random ashlar of local sandstone with red mortar bead joints",
          "Three dormers with shingled gables and three brick chimneys project from the flat-crowned, hip-roof",
          "large octagonal bay, typical of the Queen Anne style and covered with a tent roof",
          "Across the front is a wooden porch with a shingled 'mansard' roof and four box posts"],
  photo_pages=[1], iterations=3,
  review_notes="Render vs Photos p.1 front elevation looking west (tower bay left/south, porch, front gable).")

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
        _repo / "models/montana/by-gers/6acdf9ba-25fc-4691-899c-2961e915624c/model.gltf",
        _here.parent / "models-by-gers/6acdf9ba-25fc-4691-899c-2961e915624c.gltf",
        _repo / "public/models/montana/79001412.gltf",
        _here / "model.gltf",
        _here / "79001412.gltf",
        _here / "6acdf9ba-25fc-4691-899c-2961e915624c.gltf",
    ]
    _existing = [p for p in _cands if p.exists() and p.name != "candidate.gltf"]
    if not _existing:
        raise RuntimeError("county-package candidate: 79001412 wrote no model to any known legacy path: "
                           + ", ".join(str(p) for p in _cands))
    _src = max(_existing, key=lambda p: p.stat().st_mtime)
    if _time.time() - _src.stat().st_mtime > 3600:
        raise RuntimeError(f"county-package candidate: 79001412 freshest legacy model is stale "
                           f"({(_time.time()-_src.stat().st_mtime)/60:.0f} min old): {_src}")
    _sh.copyfile(_src, _here / "candidate.gltf")
    print("candidate.gltf <-", _src)
_county_package_candidate()
