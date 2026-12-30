#!/usr/bin/env python3
"""Rolfson House, W of Livingston (1900). Bespoke manual model.
Evidence: nomination Text description p.59 (read); Photos p.1 viewed
(front elevation looking northeast).
Form: tall 1.5-story STONE house, large squared rough-faced sandstone blocks,
shingled roof with FOUR gables (front south, west side, two back north),
flat stone arches over most windows, cruder masonry + railroad-rail lintel
below front gable, lower 1-story shed-roofed wooden enclosed porch at back
(north), simple window/door details, etched-glass transom in front window of
possible former porch (filled-in lower section).
Footprint ~10.3 x 8.2m irregular: e3 = south front (10.3m), e2 = west, e4 = east, e1/e5 = north."""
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
 {'gersId':'54248395-d473-4d51-9134-aaca11b70de4','version':4,
  'outline':[[-110.6724836,45.6615183],[-110.6724789,45.6615364],[-110.6725386,45.661544],[-110.6725575,45.6614714],[-110.6724277,45.661455],[-110.6724135,45.6615094],[-110.6724836,45.6615183]]},
]
footprints.use(FOOTPRINTS, name='Rolfson House')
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

b = B("79001418", wall=(0.66,0.58,0.47), roof=(0.36,0.31,0.27),
      trim=(0.85,0.80,0.70), accent=(0.45,0.38,0.30))
b.colors["stone"] = (0.62,0.54,0.44)
EAVE, RIDGE = 3.45, 6.28  # total = Overture ML height 6.28m, fits tall steep roof in photo
b.walls(EAVE, 0.0, "stone")
# Independent review: builder fan roof + centred cross-gable vs photo (main
# E-W ridge, west gable end, small cross-gable toward EAST end of south front).
def rect_roof(x0,x1,y0,y1,eave,ridge):
    ym=(y0+y1)/2
    for yy in (y0-0.35,y1+0.35):
        b.quad("roof",b.P([x0-0.35,yy],eave),b.P([x1+0.35,yy],eave),
               b.P([x1+0.35,ym],ridge),b.P([x0-0.35,ym],ridge))
    for xx in (x0,x1):
        b.tri("stone",b.P([xx,y0],eave),b.P([xx,y1],eave),b.P([xx,ym],ridge))
rect_roof(-5.7,4.4,-5.6,1.4,EAVE,RIDGE)   # main block (footprint south/east/west)
# front (south) cross-gable toward east end (photo, behind tree), pale shingle
mx,my=1.6,-5.35
b.tri("trim",b.P([mx-1.8,my],EAVE),b.P([mx+1.8,my],EAVE),b.P([mx,my],RIDGE-0.35))
for sgn in (-1,1):
    b.quad("roof",b.P([mx+sgn*2.05,my-0.3],EAVE),b.P([mx,my-0.3],RIDGE-0.2),
           b.P([mx,my+3.4],RIDGE-0.2),b.P([mx+sgn*2.05,my+3.4],EAVE+0.45))
b.box("glass",mx,my-0.08,EAVE+0.5,EAVE+1.5,0.6,0.1)  # small attic window
# two smaller north gable dormers (text: two gables on back), inset in slope
for dx in (-2.8, -0.4):
    dy = 0.75
    b.box("stone", dx, dy, EAVE-0.1, EAVE+1.15, 1.2, 1.1)
    b.tri("stone", b.P([dx-0.6, dy+0.55], EAVE+1.15), b.P([dx+0.6, dy+0.55], EAVE+1.15),
          b.P([dx, dy+0.55], EAVE+1.85))
    b.quad("roof", b.P([dx-0.72, dy+0.68], EAVE+1.15), b.P([dx, dy+0.68], EAVE+1.95),
           b.P([dx, dy-0.68], EAVE+1.95), b.P([dx-0.72, dy-0.68], EAVE+1.15))
    b.quad("roof", b.P([dx, dy+0.68], EAVE+1.95), b.P([dx+0.72, dy+0.68], EAVE+1.15),
           b.P([dx+0.72, dy-0.68], EAVE+1.15), b.P([dx, dy-0.68], EAVE+1.95))
    b.box("glass", dx, dy+0.6, EAVE+0.2, EAVE+1.0, 0.6, 0.08)
# rear shed-roofed wooden enclosed porch (north, e5 side)
a, c = b.edges()[5]; n, L = b.outward(a, c)
px, py = (a[0]+c[0])/2+n[0]*1.05, (a[1]+c[1])/2+n[1]*1.05
b.box("trim", px, py, 0.0, 2.35, 4.6, 2.1, yaw=math.atan2(c[1]-a[1], c[0]-a[0]))
b.box("roof", px, py, 2.35, 2.52, 4.9, 2.4, yaw=math.atan2(c[1]-a[1], c[0]-a[0]))
panels(b, 3, 3, 1.0, 2.6, w=0.95, door_at=1)  # south front: window-door-window (photo)
panels(b, 2, 2, 1.0, 2.6, w=0.95)             # west gable side
panels(b, 4, 2, 1.0, 2.6, w=0.95)             # east
panels(b, 1, 1, 1.0, 2.6, w=0.95)             # north sparse
# no chimney: none in text or photo (review removed invented brick chimney)
finish(b, eave=EAVE, total=RIDGE,
  height_source="Overture ML height 6.28m as ridge (fits tall 1.5-story steep roof, Photos p.1); eave estimated",
  gaps=["Stone block coursing, rail lintel, etched transom not modeled",
        "North dormer-gable placement inferred from text (photo is front only)",
        "Sandstone/shingle colours estimated (B/W photo)"],
  mismatch="Footprint 72 m2 irregular hexagon (ML), 8.5m from NRHP point; notch plausibly the filled-in former porch / rear porch. No nomination dimensions; size plausible for tall stone house.",
  quotes=["tall, 1-1/2-story stone structure with a lower, 1-story shed-roofed wooden, enclosed porch at the back",
          "shingled roof has four gables: one in the front (south), one on the west side, and two on the back (north)",
          "Walls are constructed of large, squared, rough-faced, sandstone blocks",
          "most of the others, which are topped by flat stone arches"],
  photo_pages=[1], iterations=4,
  review_notes="Render vs Photos p.1 front elevation looking northeast.")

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
        _repo / "models/montana/by-gers/54248395-d473-4d51-9134-aaca11b70de4/model.gltf",
        _here.parent / "models-by-gers/54248395-d473-4d51-9134-aaca11b70de4.gltf",
        _repo / "public/models/montana/79001418.gltf",
        _here / "model.gltf",
        _here / "79001418.gltf",
        _here / "54248395-d473-4d51-9134-aaca11b70de4.gltf",
    ]
    _existing = [p for p in _cands if p.exists() and p.name != "candidate.gltf"]
    if not _existing:
        raise RuntimeError("county-package candidate: 79001418 wrote no model to any known legacy path: "
                           + ", ".join(str(p) for p in _cands))
    _src = max(_existing, key=lambda p: p.stat().st_mtime)
    if _time.time() - _src.stat().st_mtime > 3600:
        raise RuntimeError(f"county-package candidate: 79001418 freshest legacy model is stale "
                           f"({(_time.time()-_src.stat().st_mtime)/60:.0f} min old): {_src}")
    _sh.copyfile(_src, _here / "candidate.gltf")
    print("candidate.gltf <-", _src)
_county_package_candidate()
