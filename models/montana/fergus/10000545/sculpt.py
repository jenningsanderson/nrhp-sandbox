#!/usr/bin/env python3
"""Reed's Fort Post Office, Lewistown (1880). Bespoke manual model.
Evidence: nomination Text S7 (read); Photos PDF NOT digitized (1-page placeholder)
- SUBSTITUTE photos embedded in Text PDF pp.31-40 viewed (facade, north, south,
east, door detail, roof boards).
Form: square 1-room log cabin 16.5 x 16.2 ft, LOW-pitched SIDE-gabled roof on
5 round log purlins, board-and-batten wood roof, hand-hewn square logs
steeple/V + square notching, cement/wood-strip chinking, south facade ONLY
openings: door east half (vertical boards) + large 4/4 sash west half, rests on
ground / stone slabs, no foundation.
MAJOR FOOTPRINT MISMATCH: matched polygon is 130 m2 irregular house outline
(~15x10m, ML+OSM, h 5.2m) vs cabin 24.8 m2. Stretching the cabin to that polygon
would fabricate a building that never existed. Evidence form (5.03 x 4.94m) is
sculpted centred on the footprint centroid, cardinal (front south per text);
mismatch flagged in metadata. Do not trust footprint fit."""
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
 {'gersId':'8108a610-72e3-4c33-80e9-91dc6257dab1','version':2,
  'outline':[[-109.424025,47.058016],[-109.42405,47.057998],[-109.423945,47.057931],[-109.423861,47.057993],[-109.424009,47.058086],[-109.424068,47.058043],[-109.424025,47.058016]]},
]
footprints.use(FOOTPRINTS, name="Reed's Fort Post Office")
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

b = B("10000545", wall=(0.46,0.35,0.23), roof=(0.52,0.44,0.34),
      trim=(0.63,0.56,0.46), accent=(0.40,0.32,0.20))
# evidence plan centred on footprint centroid (see mismatch note above)
W, D = 16.2*0.3048, 16.5*0.3048   # 4.94 x 5.03 m per nomination
cx, cy = b.cx, b.cy
b.pts = [[cx-W/2, cy-D/2], [cx+W/2, cy-D/2], [cx+W/2, cy+D/2], [cx-W/2, cy+D/2]]
EAVE, RIDGE = 2.35, 3.15  # independent review: low-pitched (was 3.55, read steep)
b.walls(0.18, 0.0, "stone")        # stone slabs
b.walls(EAVE, 0.18, "wall")
for a, c in b.edges():             # square-log courses + chink lines
    n, L = b.outward(a, c)
    for i in range(1, 9):
        h = 0.18 + i*(EAVE-0.18)/9
        b.quad("trim", b.P([a[0]+n[0]*0.03, a[1]+n[1]*0.03], h),
               b.P([c[0]+n[0]*0.03, c[1]+n[1]*0.03], h),
               b.P([c[0]+n[0]*0.03, c[1]+n[1]*0.03], h+0.05),
               b.P([a[0]+n[0]*0.03, a[1]+n[1]*0.03], h+0.05))
prism_roof(b, EAVE, RIDGE, [1,0])  # side-gable prism: ridge E-W, slopes S/N
for s in (-1, 1):  # purlin ends at E/W gables
    for off in (-1.6, -0.8, 0.0, 0.8, 1.6):
        h = RIDGE - abs(off)/2.2*(RIDGE-EAVE) - 0.1
        b.box("accent", cx+W/2*s+0.12*s, cy+off, h-0.1, h+0.1, 0.2, 0.2)
# south facade only: 4/4 window west half, door east half (e0 = south)
panels(b, 0, 2, 0.95, 2.05, w=0.95, door_at=1)
finish(b, eave=EAVE, total=RIDGE,
  height_source="Estimated from low-pitched cabin in Text-PDF photos; Overture ML height 5.20m rejected (belongs to mismatched polygon)",
  gaps=["Photos PDF not digitized ('has not yet been digitized'); substitute photos embedded in nomination Text PDF pp.31-40 viewed and cited",
        "Original shed addition on north (early-1900s photos) long gone - not modeled",
        "Door peep-hole / I-handle, notching detail not modeled; colour estimated (B/W)",
        "HELD (independent review): footprint mismatch above is disqualifying - model is evidence-form only, centred on a neighbouring polygon; do not publish as sited until rematched. Nomination also contradicts itself on orientation: S7 facade=south (door east/window west) vs photo captions facade=west, east=rear, south=blank side; S7 orientation retained, unresolved"],
  mismatch="MAJOR: matched footprint 130 m2 irregular (~15x10m, ML+OSM w835386629, 6.3m from point, road match Casino Creek Dr) vs nomination cabin 16.5x16.2 ft = 24.8 m2. Polygon is almost certainly a neighbouring house. Evidence form centred on centroid; footprint fit must not be trusted - needs rematch review.",
  quotes=["square, one-room log cabin measuring 16.5 feet (northwest) x 16.2 feet (northeast) with a low-pitched side-gabled roof",
          "single door on the east half of the main facade (south elevation)... large four-over-four double-hung sash on the west half",
          "side-gable roof is supported by five round log purlins and clad with a wooden board and batten roof",
          "post office rests on the ground; no foundation is currently associated with the building"],
  photo_pages=["Text PDF pp.31-36 (Photos PDF not digitized)"],
  iterations=3, review_notes="Render vs Text-PDF photo p.32 facade; footprint mismatch is the largest discrepancy and is flagged, not modeled over.")

# --- county-package candidate (2026-12-29 redo, 10000545 Reed's Fort Post Office): this bespoke
# script's legacy finish writes models/montana/by-gers/8108a610-72e3-4c33-80e9-91dc6257dab1/model.gltf; copy that exact model to
# candidate.gltf beside sculpt.py so pipeline.county_package packages THIS
# building, not a first-sorted county models-by-gers file. Geometry unchanged.
import shutil as _shutil_pkg
_shutil_pkg.copyfile(_REPO / 'models/montana/by-gers/8108a610-72e3-4c33-80e9-91dc6257dab1/model.gltf',
                     _Path(__file__).resolve().parent / 'candidate.gltf')
