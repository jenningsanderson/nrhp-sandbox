#!/usr/bin/env python3
"""Reed and Bowles Trading Post, Lewistown vicinity (1874/1883). Bespoke model.
Evidence: nomination Text S7 Physical Description (read); Photos PDF NOT digitized
(1-page placeholder) - SUBSTITUTE photos embedded in Text PDF pp.29-34 viewed
(east facade, west+north, north plaque, west+south, notching, roof logs).
Form: 1-room square-hewn log cabin, gable roof, logs stacked 13 high in gable
ends, square-notch corners, two sections (S 1874 + N 1883) joined by vertical
channel post, concrete chinking + concrete footers, 5 round log purlins,
board-and-batten wood roof, east facade central board door (Z-brace) flanked by
6/6 sash each side, no north windows (DAR bronze plaque), west 6/6 + infilled
sash opening, south-elevation west-end board door.
Footprint 10.5 x 8.1m: e2 = east facade (long), e0 = west, e3 = north gable, e1 = south gable."""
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
 {'gersId':'74f0bff0-e801-4daf-a503-c78b2520a82f','version':4,
  'outline':[[-109.4569339,47.0879623],[-109.4569621,47.0878694],[-109.456858,47.0878548],[-109.4568298,47.0879476],[-109.4569339,47.0879623]]},
]
footprints.use(FOOTPRINTS, name='Reed and Bowles Trading Post')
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

b = B("10000520", wall=(0.45,0.34,0.22), roof=(0.50,0.42,0.32),
      trim=(0.62,0.55,0.45), accent=(0.40,0.32,0.20))
EAVE, RIDGE = 2.6, 3.65  # independent review: photos show low pitch, ridge ~1m over eave (was 4.5)
b.walls(EAVE, 0.22, "wall")
for p in b.pts:  # concrete footers
    b.box("stone", p[0]*0.94+b.cx*0.06, p[1]*0.94+b.cy*0.06, 0.0, 0.26, 0.5, 0.5)
for a, c in b.edges():  # square-log courses + pale concrete chink lines
    n, L = b.outward(a, c)
    for i in range(1, 11):
        h = 0.22 + i*(EAVE-0.22)/11
        b.quad("trim", b.P([a[0]+n[0]*0.03, a[1]+n[1]*0.03], h),
               b.P([c[0]+n[0]*0.03, c[1]+n[1]*0.03], h),
               b.P([c[0]+n[0]*0.03, c[1]+n[1]*0.03], h+0.05),
               b.P([a[0]+n[0]*0.03, a[1]+n[1]*0.03], h+0.05))
prism_roof(b, EAVE, RIDGE, [0.21,0.98])  # ridge N-S prism; board-and-batten
# purlin ends projecting at gable ends (5 round log purlins, photo p.34)
ax = b._axis(); perp = [-ax[1], ax[0]]
for s in (-1, 1):
    for off in (-2.4, -1.2, 0.0, 1.2, 2.4):
        h = RIDGE - abs(off)/3.2*(RIDGE-EAVE) - 0.12
        b.box("accent", b.cx+ax[0]*5.35*s+perp[0]*off, b.cy+ax[1]*5.35*s+perp[1]*off,
              h-0.11, h+0.11, 0.22, 0.22)
panels(b, 2, 3, 1.0, 2.1, w=0.85, door_at=1)   # east: door flanked by 6/6 sash
panels(b, 0, 1, 1.0, 2.1, w=0.85)               # west 6/6 (one of pair)
# west infilled sash opening: log-coloured panel, not glass (text)
a,c=b.edges()[0]; n,L=b.outward(a,c)
b.box("accent",a[0]+(c[0]-a[0])*0.72+n[0]*0.08,a[1]+(c[1]-a[1])*0.72+n[1]*0.08,
      1.0,2.1,0.85,0.12,yaw=math.atan2(c[1]-a[1],c[0]-a[0]))
# south gable door at WEST end only (text), custom position
a,c=b.edges()[1]; n,L=b.outward(a,c)
b.box("trim",a[0]+(c[0]-a[0])*0.14+n[0]*0.05,a[1]+(c[1]-a[1])*0.14+n[1]*0.05,
      0.0,2.15,1.05,0.14,yaw=math.atan2(c[1]-a[1],c[0]-a[0]))
b.box("door",a[0]+(c[0]-a[0])*0.14+n[0]*0.1,a[1]+(c[1]-a[1])*0.14+n[1]*0.1,
      0.05,2.05,0.85,0.14,yaw=math.atan2(c[1]-a[1],c[0]-a[0]))
# vertical channel post at section joint, east face
a, c = b.edges()[2]; n, L = b.outward(a, c)
b.box("accent", (a[0]+c[0])/2+n[0]*0.08, (a[1]+c[1])/2+n[1]*0.08, 0.22, EAVE,
      0.28, 0.14, yaw=math.atan2(c[1]-a[1], c[0]-a[0]))
# DAR bronze plaque, north gable wall (no windows north)
a, c = b.edges()[3]; n, L = b.outward(a, c)
b.box("accent", (a[0]+c[0])/2+n[0]*0.08, (a[1]+c[1])/2+n[1]*0.08, 1.25, 1.95,
      0.85, 0.1, yaw=math.atan2(c[1]-a[1], c[0]-a[0]))
finish(b, eave=EAVE, total=RIDGE,
  height_source="Estimated from low 1-room log form in Text-PDF photos; Overture height null",
  gaps=["Photos PDF not digitized ('has not yet been digitized'); substitute photos embedded in nomination Text PDF pp.29-38 viewed and cited",
        "Stockade/other post cabins long gone - cabin only, per nomination",
        "Z-bracing, adze marks, dirt floor not modeled; log colour estimated (B/W)"],
  mismatch="Footprint 10.5 x 8.1m (84 m2, ML), 3.2m from NRHP point; plausible for two-section cabin. No nomination plan dimensions given.",
  quotes=["one-room log building with a gable roof... large hand-hewn square logs stacked 13 high in the gable ends",
          "facade (east elevation) consists of a central door flanked by one six-over-six double-hung sash on each side",
          "There are no windows on the north elevation",
          "roof is supported by five round log purlins and clad with a board-and-batten wood roof"],
  photo_pages=["Text PDF pp.29-34 (Photos PDF not digitized)"],
  iterations=3, review_notes="Render vs Text-PDF photo p.29 east facade / p.32 west+south.")

# --- county-package candidate (2026-12-29 redo, 10000520 Reed and Bowles Trading Post): this bespoke
# script's legacy finish writes models/montana/by-gers/74f0bff0-e801-4daf-a503-c78b2520a82f/model.gltf; copy that exact model to
# candidate.gltf beside sculpt.py so pipeline.county_package packages THIS
# building, not a first-sorted county models-by-gers file. Geometry unchanged.
import shutil as _shutil_pkg
_shutil_pkg.copyfile(_REPO / 'models/montana/by-gers/74f0bff0-e801-4daf-a503-c78b2520a82f/model.gltf',
                     _Path(__file__).resolve().parent / 'candidate.gltf')
