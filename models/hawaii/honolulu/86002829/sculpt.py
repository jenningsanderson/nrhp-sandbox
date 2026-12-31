#!/usr/bin/env python3
"""Case, Lloyd, House (86002829), 3581 Woodlawn Dr., Honolulu. Evidence: Text not digitized (NPS placeholder). One B/W photo viewed: Building #8, Honolulu Tudor/French Norman Cottages, looking W at REAR elevation (June 1986). Very steep cross-gabled roof, half-timbered gable end with tall paired windows, upper floor over open garage/carport at lower level, side wing with conical/steep roof at right, stone retaining walls, hillside lot.
Match: Score 35.7 (>=34), nearest 4.3m, 239.7m2 house. Second candidate 32.1/7.9m/391m2 is a close rival, so margin is thin and identity is flagged; no duplicate GERS in tranche top-candidates. Chosen footprint bbox 19x21m fits steep-gable house+wing in photo better than larger rival.
Local frame u at 71 deg from east. Sculpt origin = footprint ring
vertex-mean anchor. No arguments; writes candidate.gltf beside itself.
No generator, no photo textures. Held pending independent judge."""
import math, sys
from pathlib import Path

REF = "86002829"; NAME = "Case, Lloyd, House"
GERS = "2d367b9a-9042-4170-9464-cbaa4357fa3d"
FOOTPRINTS=[
 {'gersId': '2d367b9a-9042-4170-9464-cbaa4357fa3d', 'version': 1, 'outline': [[-157.7976201, 21.3204755], [-157.7977143, 21.3205059], [-157.7977309, 21.3204612], [-157.7977655, 21.3204724], [-157.7977961, 21.3203902], [-157.7977914, 21.3203887], [-157.7978033, 21.3203566], [-157.7976836, 21.320318], [-157.7976724, 21.3203482], [-157.797668, 21.3203467], [-157.7976201, 21.3204755]]},
]
ANG = 71; EAVE = 4.6; TOTAL = 10.5
WALL = [0.93, 0.9, 0.82, 1]; ROOF = [0.72, 0.66, 0.58, 1]  # light-toned shingles per B/W photo
ACCENT = [0.2, 0.15, 0.11, 1]; TEXTURE = "stucco"
ANCHOR = (-157.79771506363636, 21.320412627272727)
WKB = "0103000000010000000b0000003b84961a86b963c054abafae0a523540a6c123e086b963c0d0acb6ac0c52354047d0f30287b963c00da3c5be09523540118c834b87b963c04845ad7a0a5235400bccaf8b87b963c07af5961705523540f680d48187b963c009826cfe045235408244c99a87b963c0c90ee0e302523540c7d1c19f86b963c0f451465c0052354080dd448886b963c01d55f256025235401aa20a7f86b963c0ace1c73d025235403b84961a86b963c054abafae0a523540"
HERE = Path(__file__).resolve().parent
ROOT = next(q for q in HERE.parents if (q / "pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(ROOT / "pipeline")); sys.path.insert(0, str(ROOT / "pipeline" / "manual"))
from sculpt_lib import (UVSculptor, footprint_from_wkb, uv_transform,
                        ModelSpec, write_model, Builder, install_panelization)

install_panelization(Builder, [True, 2.6])
PTS = footprint_from_wkb(WKB, *ANCHOR)
T, _th = uv_transform(ANG)


def build():
    s = UVSculptor(PTS, T, _th)

    # Main steep-gabled block (axis u); rear gable face at +u=7 is the
    # photographed elevation. Upper floor solid to u=5.8, then an open
    # balcony bay (side walls only) under the pent roof; below it a
    # recessed open garage/carport level, not solid walls to grade.
    s.walls(-7, 5.8, -5, 5, 2.2, 4.6)
    s.walls(5.8, 7, -5, 5, 2.2, 4.6, sides="NS")
    s.roof_gable(-7, 7, -5, 5, 4.6, 10.5, axis="u", over=0.45)
    # Lower garage level: side walls + recessed dark opening at u=5.2.
    s.walls(-7, 5.2, -5, 5, 0, 2.2, sides="NSW")
    s.seg((5.2, -5), (5.2, 5), 0, 2.2, "accent")
    s.win(((5.2, -5), (5.2, 5)), 0.5, 5.6, 0.05, 2.0)  # open garage mouth
    s.box(5.0, 7.7, -5.3, 5.3, -0.06, 0.07, "trim")  # carport slab
    s.box(5.8, 7.15, -5.1, 5.1, 2.02, 2.24, "trim")  # balcony deck
    # Stone retaining walls flanking the driveway mouth.
    s.box(7.35, 7.75, -5.3, -1.9, 0, 0.95, "accent")
    s.box(7.35, 7.75, 1.9, 5.3, 0, 0.95, "accent")
    s.box(5.2, 7.7, -5.35, -4.95, 0, 1.35, "accent")
    s.box(5.2, 7.7, 4.95, 5.35, 0, 1.35, "accent")
    # Pent/shed roof across the rear, balcony rail and posts below it.
    s.roof_shed_u(6.1, 7.75, -5.35, 5.35, 4.62, 3.95, over=0.08)
    s.rail(((7.05, -4.9), (7.05, 4.9)), 2.24, 3.18, n=13)
    for v in (-4.85, 0, 4.85):
        s.column(7.05, v, 0.07, 3.95, r=0.13)
    # Rear wall of balcony bay: door + regular windows.
    s.win(((5.8, -5), (5.8, 5)), 0.5, 1.3, 2.24, 4.25, "door")
    s.win(((5.8, -5), (5.8, 5)), 0.22, 1.2, 2.8, 4.25)
    s.win(((5.8, -5), (5.8, 5)), 0.78, 1.2, 2.8, 4.25)

    # Left smaller steep cross-gable (+v) and right steep/conical-roofed
    # wing (-v, steep pyramid roof), flanking the main rear gable.
    s.walls(-1, 4, 5, 8.2, 0, 3.0)
    s.roof_gable(-1, 4, 5, 8.2, 3.0, 6.7, axis="v", over=0.4)
    s.win(((-1, 8.2), (4, 8.2)), 0.5, 1.1, 1.0, 2.6)
    s.win(((-1, 8.2), (4, 8.2)), 0.5, 0.7, 3.9, 5.1)
    s.walls(-3, 4, -9.5, -5, 0, 2.8)
    s.pyramid(0.5, -7.25, 3.9, 2.65, 2.8, 7.0)
    s.win(((-3, -9.5), (4, -9.5)), 0.5, 1.3, 0.9, 2.4)
    s.win(((4, -9.5), (4, -5)), 0.5, 1.1, 0.9, 2.4)

    # Wide multi-light dormer band in the -v (photo-right) roof slope.
    s.dormer(5.3, -4.3, "S", 5.0, w=2.7, h=1.25, depth=2.2)
    s.win(((4.05, -4.37), (6.55, -4.37)), 0.5, 2.3, 5.25, 6.0)

    # Rear gable openings: small attic window + tall paired windows.
    rear = ((7, -5), (7, 5)); front = ((-7, 5), (-7, -5))
    s.win(rear, 0.5, 1.0, 7.55, 8.55)
    s.win(rear, 0.37, 1.1, 4.9, 6.85); s.win(rear, 0.63, 1.6, 4.9, 6.85)
    for t in (0.25, 0.55, 0.82):  # regular side windows, upper floor
        s.win(((-7, -5), (7, -5)), t, 1.2, 2.75, 4.15)
        s.win(((7, 5), (-7, 5)), t, 1.2, 2.75, 4.15)
    s.win(front, 0.5, 1.4, 0.1, 2.15, "door")
    s.win(front, 0.28, 1.1, 4.9, 6.7); s.win(front, 0.72, 1.1, 4.9, 6.7)
    s.steps(front, 0.5, w=2.0, top=0.4, n=3)

    # Dense half-timber grid filling the rear gable (photo), sparser front.
    for i in range(11):
        v = -4.5 + 0.9 * i
        s.box(7.0, 7.2, v - 0.1, v + 0.1, 4.55, 10.1 - abs(v) * 1.13, "accent")
    s.box(7.0, 7.2, -5, 5, 4.55, 4.78, "accent")
    s.box(7.0, 7.2, -3.1, 3.1, 6.95, 7.15, "accent")
    for i in range(9):
        v = -4.4 + 1.1 * i
        s.box(-7.2, -7.0, v - 0.1, v + 0.1, 4.55, 10.1 - abs(v) * 1.13, "accent")
    s.box(-7.2, -7.0, -5, 5, 4.55, 4.78, "accent")
    s.band(-7, 5.2, -5, 5, 0, 0.6, mat="accent", off=0.07)  # stone base
    s.band(-7, 7, -5, 5, 4.32, 4.6, mat="trim", off=0.08)
    # Horizontal timber rails + diagonal braces completing the rear gable
    # grid (photo), and half-timber on the left cross-gable face.
    s.box(7.0,7.2,-3.9,3.9,5.85,6.03,"accent")
    s.box(7.0,7.2,-1.9,1.9,8.25,8.43,"accent")
    for (a,b) in (((-4.4,7.12),(-2.6,7.12)),((2.6,7.12),(4.4,7.12))):
        s.B.poly(s.T(a[1],a[0]),s.T(b[1],b[0]),0.5,abs(b[0]-a[0]),
                 [(-.46,4.85),(-.34,4.85),(.46,6.8),(.34,6.8)],"accent",0.06)
    for u in (-0.2,1.5,3.2):
        s.box(u-0.1,u+0.1,8.2,8.4,3.0,6.35-abs(u-1.5)*0.75,"accent")
    s.box(-1,4,8.2,8.4,2.95,3.18,"accent")
    # Dormer band mullions (multi-light band in the roof slope).
    for u in (4.7,5.3,5.9):
        s.box(u-0.05,u+0.05,-4.5,-4.3,5.25,6.0,"trim")
    # No chimney: none evidenced in the photo.

    return s


SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 "Eave 4.6 m / total 10.5 m (stage-6 fix); see README.")

if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate",
                      extras={"held": True, "heldReason": "stage-6 fix, re-judge pending; see README"}))
