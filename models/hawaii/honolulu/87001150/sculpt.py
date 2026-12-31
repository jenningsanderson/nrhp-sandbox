#!/usr/bin/env python3
"""Kaneohe Ranch Building (87001150). Evidence: 1940 single-story masonry/plaster, cedar-shingled double-pitched hip roof with overhangs/exposed rafters, inset lanai, rectangular five bays wide, 6x6 double-hung sash each bay except middle double door, wood shutters with metal backs, 3,440 sq ft under roof; rear corrugated-iron shed-roof carport for five cars; 1949/54 two-story hollow-tile wing off right rear corner (vault below, office above), 1954 kitchen wing north side, both following original design. Photos viewed: front from southwest, rear with addition from north.
Match: REASSIGNED - NRHP point at Castle Junction is 142 m north of this footprint, the only building-scale footprint within 300 m (other candidate 7.7 m2 shelter); area 369.7 m2 vs 3,440 sq ft (320 m2) under roof plus wings; place coordinates 21.374946,-157.780363 fall inside it. ML outline merges main block, rear wing and carport roofs.
Local frame u at -47 deg (front facade runs NW-SE, front faces SW, -v). Sculpt origin = footprint ring vertex-mean anchor. No arguments; writes candidate.gltf beside itself. No generator, no photo textures."""
import math, sys
from pathlib import Path

REF = "87001150"; NAME = "Kaneohe Ranch Building"
GERS = "e7e7badd-6c66-47c3-8a12-a57efbcab568"
FOOTPRINTS=[
 {'gersId': 'e7e7badd-6c66-47c3-8a12-a57efbcab568', 'version': 4, 'outline': [[-157.780227, 21.37497], [-157.780249, 21.374951], [-157.78029, 21.374993], [-157.780325, 21.374963], [-157.780378, 21.375017], [-157.780471, 21.374937], [-157.780329, 21.374794], [-157.78018, 21.374923], [-157.780227, 21.37497]]},
]
ANG = -47; EAVE = 3.6; TOTAL = 6.8
WALL = [0.9, 0.86, 0.76, 1]; ROOF = [0.42, 0.34, 0.24, 1]
ACCENT = [0.2, 0.24, 0.2, 1]; TEXTURE = "stucco"
ANCHOR = (-157.780306125, 21.3749435)
WKB = "01030000000100000009000000990e9d9ef7b863c02bfbae08fe5f35409337c0ccf7b863c03d9aeac9fc5f3540abecbb22f8b863c09b3a8f8aff5f35400a68226cf8b863c0c6353e93fd5f3540939048dbf8b863c0ac71361d016035403f8f519ef9b863c0730f09dffb5f3540dae38574f8b863c0aebce47ff25f3540c91f0c3cf7b863c0a98427f4fa5f3540990e9d9ef7b863c02bfbae08fe5f3540"
HERE = Path(__file__).resolve().parent
ROOT = next(q for q in HERE.parents if (q / "pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(ROOT / "pipeline")); sys.path.insert(0, str(ROOT / "pipeline" / "manual"))
from sculpt_lib import (UVSculptor, footprint_from_wkb, uv_transform,
                        ModelSpec, write_model, Builder, install_panelization)

install_panelization(Builder, [True, 2.6])
PTS = footprint_from_wkb(WKB, *ANCHOR)
T, _th = uv_transform(ANG)


def massing(s):
    # Main single-story block, five bays along u. The lanai is a real
    # recessed void: the bay wall sits at v=-9.8, side cheeks return to
    # the v=-12 front line, and posts carry the roof edge there.
    s.walls(-10, 10, -9.8, 2, 0, EAVE)
    s.seg((-10, -12), (-10, -9.8), 0, EAVE)
    s.seg((10, -9.8), (10, -12), 0, EAVE)
    s.box(-10, 10, -12, -9.8, 0, 0.18, "trim")          # lanai floor
    for u in (-10, -6, -2, 2, 6, 10):
        s.column(u, -11.85, 0.18, 3.25, 0.11, "trim")   # lanai posts
    s.box(-10.2, 10.2, -12.05, -11.65, 3.25, 3.55, "trim")  # lanai beam
    # Double-pitched Hawaiian hip: flared shallow lower tier, steep upper;
    # total lowered to Photo 1 roof:wall proportion.
    s.roof_hip(-10, 10, -12, 2, EAVE, 4.45, inset=3.4, over=1.0)
    s.roof_hip(-8.6, 8.6, -10.6, 0.6, 4.3, TOTAL, inset=4.2, over=0.35)
    # Two-story rear wing off the right (SE, +u) rear corner, own hip,
    # pulled in from the main roof so the hips no longer tangle.
    s.walls(3, 9.6, 2, 7.6, 0, 6.0)
    s.roof_hip(3, 9.6, 2, 7.6, 6.0, 7.0, inset=2.4, over=0.55)
    # Kitchen wing on the north (NW, -u) rear side, single story.
    s.walls(-9.6, -4.4, 2, 6.8, 0, 3.3)
    s.roof_hip(-9.6, -4.4, 2, 6.8, 3.3, 4.9, inset=2.2, over=0.5)
    # Rear carport: pale corrugated-iron shed roof (trim, distinct from
    # the cedar main roof) on posts between the wings, with fascia.
    s.roof_shed_v(-4.4, 3, 2, 7.8, 3.35, 2.85, over=0.3, mat="trim")
    s.box(-4.7, 3.3, 7.95, 8.1, 2.62, 2.9, "trim")
    for u in (-4.0, -1.6, 0.8, 2.7):
        s.column(u, 7.7, 0, 2.8, 0.09, "accent")

def openings(s):
    front = ((-10, -9.8), (10, -9.8))  # recessed lanai bay wall
    # Five bays: sash in each except the middle double door.
    for t in (0.1, 0.3, 0.7, 0.9):
        s.win(front, t, 1.15, 0.95, 2.85)
    s.win(front, 0.5, 1.9, 0.18, 2.9, "door")
    # Rear wing windows, two floors, and kitchen-wing sash.
    rear = ((9.6, 7.6), (3, 7.6))
    for t in (0.22, 0.5, 0.78):
        s.win(rear, t, 1.1, 0.9, 2.6); s.win(rear, t, 1.1, 3.7, 5.4)
    s.win(((-4.4, 6.8), (-9.6, 6.8)), 0.5, 1.1, 0.95, 2.7)
    for seg in (((-10, 2), (-10, -9.8)), ((10, -9.8), (10, 2))):
        s.win(seg, 0.35, 1.1, 0.95, 2.85); s.win(seg, 0.7, 1.1, 0.95, 2.85)
    s.steps(((-10, -12), (10, -12)), 0.5, w=2.4, top=0.3, n=2)

def materials(s):
    # Wood shutters with metal backs flanking every front sash/door.
    for u in (-8, -4, 4, 8):
        s.box(u-1.15, u-0.62, -9.94, -9.78, 0.9, 2.9, "accent")
        s.box(u+0.62, u+1.15, -9.94, -9.78, 0.9, 2.9, "accent")
    s.box(-1.75, -1.05, -9.94, -9.78, 0.18, 2.9, "accent")
    s.box(1.05, 1.75, -9.94, -9.78, 0.18, 2.9, "accent")
    # Exposed rafter tails under the deep eaves, front and rear.
    s.brackets(((-10, -12.9), (10, -12.9)), EAVE+0.55, n=18)
    s.brackets(((10, 2.9), (-10, 2.9)), EAVE+0.55, n=18)
    s.band(-10, 10, -9.8, 2, 0, 0.35, mat="accent", off=0.08)

def build():
    s = UVSculptor(PTS, T, _th)
    massing(s); openings(s); materials(s)
    return s

SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 "Eave 3.6 m / total 6.8 m; see README.")

if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate",
                      extras={"held": True, "heldReason": "pending independent judge; see README"}))
