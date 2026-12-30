#!/usr/bin/env python3
"""MANUAL bespoke: Beall Park Community Center (87001807), Bozeman, 1927, W.R. Plew.
Read nomination text + Photos p.1 (caption p.2: 409 N Bozeman, looking NW).
Evidence: detached 1.5-story rectangular Craftsman, enclosed clipped-gable
projecting entry with arched opening centrally on front (east) facade,
bracketed gable overdoor above this entry and south-elevation entry,
8-over-8 double-hung windows with segmental stone arches, fieldstone bearing
walls with cobblestone bottom on rubble foundation, concrete belt course
between cobble/fieldstone, clipped-gable (jerkinhead) roof, green asphalt
shingles, overhanging eaves + exposed rafters, central fieldstone chimney,
roof axis parallel to street (N-S), concrete ramp south side to cobblestone
terrace (1986). Photo looking NW: east long facade, entry projection centre
(perspective right), north clipped gable far left, chimney north of centre.
Footprint OSM cruciform fits: main block x-7.6..7.4, y-10.5..10.4 + east
entry arm to x10 + west arm to x-10.1. Eave 4.2 (Overture ML 4.62 close),
ridge 8.8 by photo proportion (manifest total 9.42 generic)."""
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
 {'gersId':'ada5385d-e77a-4a37-96b2-d511409b3fb9','version':2,
  'outline':[[-111.0345803,45.6835845],[-111.0345807,45.6836497],[-111.0347663,45.6836492],[-111.0347659,45.6835852],[-111.0347979,45.6835851],[-111.0347976,45.6835337],[-111.0347573,45.6835338],[-111.0347569,45.6834611],[-111.034573,45.6834617],[-111.0345733,45.6835259],[-111.034539,45.683526],[-111.0345393,45.6835846],[-111.0345803,45.6835845]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "87001807", "ada5385d-e77a-4a37-96b2-d511409b3fb9"
EAVE, RIDGE = 4.2, 8.8
def build():
    pts, b = footprint(GERS); B = Builder(pts); g = B.g
    X0, X1, Y0, Y1 = -7.6, 7.4, -10.5, 10.4
    faces = {"east": ([X1,Y0],[X1,Y1]), "north": ([X1,Y1],[X0,Y1]),
             "west": ([X0,Y1],[X0,Y0]), "south": ([X0,Y0],[X1,Y0])}
    for seg in faces.values():
        B.wall(seg[0], seg[1], EAVE, "wall")
        B.strip(seg[0], seg[1], 0, 1.05, "accent", 0.06)   # cobblestone bottom
        B.strip(seg[0], seg[1], 1.05, 1.28, "trim", 0.11)  # concrete belt course
        B.strip(seg[0], seg[1], 0, 0.3, "trim", 0.09)      # rubble foundation
    # clipped-gable (jerkinhead) roof, ridge N-S: main slopes + end clips
    for sx in (-1, 1):
        xe = sx * 8.05
        B.roof_quad("roof", ([xe,Y0-0.35],EAVE), ([xe,Y1+0.35],EAVE),
                    ([0,Y1-1.9],RIDGE), ([0,Y0+1.9],RIDGE)) if sx > 0 else \
        B.roof_quad("roof", ([xe,Y1+0.35],EAVE), ([xe,Y0-0.35],EAVE),
                    ([0,Y0+1.9],RIDGE), ([0,Y1-1.9],RIDGE))
    for sy, yy in ((1, Y1), (-1, Y0)):  # truncated gable wall + clip plane
        yt = yy + sy * 0.02
        g.quad("wall", P([X0,yt],EAVE), P([X1,yt],EAVE), P([2.6,yt],7.15), P([-2.6,yt],7.15),
               u=4, v=2, normal=[0,0,-sy])
        B.roof_quad("roof", ([-2.6,yy+sy*0.35],7.15), ([2.6,yy+sy*0.35],7.15),
                    ([0,yy-sy*1.9],RIDGE), ([0,yy-sy*1.9],RIDGE))
        for sx in (-1, 1):  # jerkinhead hip planes eave-corner -> truncation -> ridge
            g.triangle("roof", P([sx*8.05,yy+sy*0.35],EAVE), P([sx*2.6,yy+sy*0.35],7.15),
                       P([0,yy-sy*1.9],RIDGE))
        # gable-end windows + attic light
        seg = faces["north" if sy > 0 else "south"]
        for t in (0.32, 0.68):
            B.arch(seg[0], seg[1], t, 1.05, 1.55, 3.35)
        B.rect(seg[0], seg[1], 0.5, 0.8, 5.1, 6.1, mullions=0)
    # exposed rafter tails under both eaves
    for sx in (-1, 1):
        for i in range(22):
            y = Y0 + 0.6 + i * (Y1-Y0-1.2) / 21
            g.box("trim", [sx*7.95, EAVE-0.18, -y], [0.85, 0.14, 0.12])
    # east/west long-facade 8/8 windows w/ segmental stone arches
    for name in ("east", "west"):
        seg = faces[name]
        for t in (0.14, 0.30, 0.70, 0.86):
            B.arch(seg[0], seg[1], t, 1.1, 1.55, 3.45)
    # east projecting entry: stone arm x7.4..10.0, y-3.3..3.2, clipped gable
    for seg in [([10.0,-3.3],[10.0,3.2]), ([10.0,3.2],[X1,3.2]), ([X1,-3.3],[10.0,-3.3])]:
        B.wall(seg[0], seg[1], 3.55, "wall")
        B.strip(seg[0], seg[1], 0, 1.05, "accent", 0.06)
        B.strip(seg[0], seg[1], 1.05, 1.28, "trim", 0.11)
    B.roof_quad("roof", ([10.35,-3.65],3.55), ([10.35,3.55],3.55), ([7.2,1.6],5.6), ([7.2,-1.7],5.6))
    g.triangle("wall", P([10.0,-3.3],3.55), P([10.0,3.2],3.55), P([10.0,-0.05],5.25))
    ef = ([10.0,-3.3], [10.0,3.2])
    B.arch(ef[0], ef[1], 0.5, 1.5, 0.35, 3.15, mat="accent")          # arched entry
    B.rect(ef[0], ef[1], 0.5, 1.7, 3.55, 4.15, mat="trim", trim=False, mullions=0)  # sign panel
    for t in (0.16, 0.84):
        B.arch(ef[0], ef[1], t, 0.85, 1.55, 3.1)
    B.steps(ef[0], ef[1], 0.5, w=2.2, top=0.35, n=3)
    # west arm (rear projection in footprint), lower stone, shed/clipped roof
    for seg in [([-10.1,3.2],[-10.1,-2.4]), ([-10.1,-2.4],[X0,-2.4]), ([X0,3.2],[-10.1,3.2])]:
        B.wall(seg[0], seg[1], 3.3, "wall")
        B.strip(seg[0], seg[1], 0, 1.05, "accent", 0.06)
    B.roof_quad("roof", ([-10.45,3.55],3.3), ([-10.45,-2.75],3.3), ([-7.4,-1.2],4.9), ([-7.4,1.8],4.9))
    g.triangle("wall", P([-10.1,-2.4],3.3), P([-10.1,3.2],3.3), P([-10.1,0.4],4.75))
    wf = ([-10.1,3.2], [-10.1,-2.4])
    B.door(wf[0], wf[1], 0.5, w=1.1, h0=0.3, h1=2.7, transom=False)
    # south entry + bracketed gable overdoor, cobble terrace + 1986 ramp
    sf = faces["south"]
    B.door(sf[0], sf[1], 0.62, w=1.2, h0=0.55, h1=3.0, transom=True)
    B.roof_quad("roof", ([1.7,Y0-1.2],3.5), ([3.1,Y0-1.2],4.3), ([3.1,Y0+0.1],4.3), ([1.7,Y0+0.1],3.5))
    B.roof_quad("roof", ([3.1,Y0-1.2],4.3), ([4.5,Y0-1.2],3.5), ([4.5,Y0+0.1],3.5), ([3.1,Y0+0.1],4.3))
    B.box("trim", -1.5, 6.0, Y0-2.1, Y0-0.1, 0, 0.55)          # terrace
    for i in range(6):                                            # ramp rising east
        B.box("trim", -7.5+i*0.85, -6.65+i*0.85, Y0-2.5, Y0-1.1, 0, 0.12+i*0.085)
    # central fieldstone chimney (north of centre per photo)
    B.chimney(0, 4.2, 6.5, 9.7, w=1.0, mat="wall")
    return B
if __name__ == "__main__":
    B = build()
    write_model(REF, "Beall Park Community Center", GERS, B,
        [0.60,0.54,0.46,1], [0.32,0.44,0.36,1], [0.34,0.28,0.22,1], EAVE, 9.7,
        "Manual bespoke from nomination text + Photos p.1 viewed (looking NW). Fieldstone/cobblestone 1.5-story, concrete belt course, clipped-gable green-shingle roof, exposed rafters, east arched projecting entry, west arm, south terrace/ramp, central fieldstone chimney. Eave 4.2m (Overture ML 4.62), ridge 8.8m/chimney 9.7m by photo proportion. No generator, no photo textures.",
        texture="stone")
