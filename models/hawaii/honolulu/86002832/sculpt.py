#!/usr/bin/env python3
"""Shadinger, J. Alvin, House (86002832), 4584 Kahala Ave., Honolulu. Evidence: Text not digitized. One B/W photo viewed: Building #11, Tudor/French Norman Cottages, looking NE at front. Tall steep front gable with bold vertical half-timber stripes, round window, small pent roof over ground floor, long shingled main roof receding left with smaller cross-gables/dormers, dark board walls below, palms.
Match: Score 90.0, point-in-footprint, 477.8m2 house; clear margin over next (29.6). Footprint bbox 32x37m is large for the photographed house, likely includes wings/garage; model rooted in its long axis (39deg).
Local frame u at 39 deg from east. Sculpt origin = footprint ring
vertex-mean anchor. No arguments; writes candidate.gltf beside itself.
No generator, no photo textures. Held pending independent judge."""
import math, sys
from pathlib import Path

REF = "86002832"; NAME = "Shadinger, J. Alvin, House"
GERS = "5255b11b-c40e-41bd-94d5-49c63047400d"
FOOTPRINTS=[
 {'gersId': '5255b11b-c40e-41bd-94d5-49c63047400d', 'version': 2, 'outline': [[-157.7852341, 21.2652136], [-157.7852631, 21.2651917], [-157.7852295, 21.265153], [-157.7851104, 21.2652427], [-157.7851689, 21.2653101], [-157.7850962, 21.2653649], [-157.7850712, 21.2653361], [-157.7850901, 21.2653218], [-157.7850517, 21.2652776], [-157.7849897, 21.2653244], [-157.7850488, 21.2653925], [-157.7850183, 21.2654154], [-157.7850794, 21.2654858], [-157.7851764, 21.2654126], [-157.7851565, 21.2653897], [-157.7851933, 21.2653619], [-157.7852182, 21.2653906], [-157.7853, 21.2653289], [-157.7852421, 21.2652621], [-157.7852627, 21.2652466], [-157.7852341, 21.2652136]]},
]
ANG = 39; EAVE = 3.5; TOTAL = 9.4
WALL = [0.9, 0.86, 0.76, 1]; ROOF = [0.38, 0.32, 0.26, 1]
ACCENT = [0.18, 0.13, 0.09, 1]; TEXTURE = "stucco"
ANCHOR = (-157.78515403333336, 21.26531598095238)
WKB = "01030000000100000015000000876643a320b963c05574da09e54335402ea814e020b963c0afab6e9ae343354058cb9d9920b963c0b16f2711e1433540fc77d89f1fb963c0b40012f2e6433540c36a871a20b963c06accda5ceb433540d8e610821fb963c09e013ff4ee4335400221a34d1fb963c0bcf20f11ed4335403afd45751fb963c075ea2521ec4335406a25be241fb963c0835c983be94335404d26b8a21eb963c0b1d4c44cec4335407338a91e1fb963c08b1a4cc3f04335405ea8b2de1eb963c0d1da7e43f24335406d78d55e1fb963c06a8d9ce0f6433540eaf2412a20b963c043f28414f2433540bd37860020b963c0fc315294f04335403a11b34d20b963c0bb1aeac1ee4335402b27eb8120b963c073aa6ba3f04335409031772d21b963c0042f4498ec433540285e0ab420b963c0485e8c37e843354099e83ddf20b963c00d608033e7433540876643a320b963c05574da09e5433540"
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

    # Main block shortened to the photographed house; tall front cross-gable
    # at +u; smaller cross-gable left. Ground-floor walls are DARK board
    # (photo) under the striped gable -- accent material, not cream.
    s.walls(-11,10,-5,5,0,3.5,mat="accent")
    s.roof_gable(-11,10,-5,5,3.5,8.0,axis="u",over=0.5)
    s.walls(5,13,-6,2,0,3.6,mat="accent")
    s.roof_gable(5,13,-6,2,3.6,9.4,axis="v",over=0.5)
    s.walls(-9.5,-5,-6.5,-2,0,3.0,mat="accent")
    s.roof_gable(-9.5,-5,-6.5,-2,3.0,6.0,axis="v",over=0.4)
    gable=((5,-6),(13,-6)); front=((-11,-5),(10,-5)); back=((10,5),(-11,5))
    # round gable window added over the striping below
    s.win(gable,0.5,1.5,0.2,2.8,"door")
    s.win(gable,0.22,1.1,1.1,2.7); s.win(gable,0.78,1.1,1.1,2.7)
    for t in (0.15,0.38,0.60,0.84):
        s.win(front,t,1.3,1.1,2.8); s.win(back,t,1.3,1.1,2.8)
    s.win(((-9.5,-6.5),(-5,-6.5)),0.5,1.2,1.0,2.6)
    s.roof_shed_v(5,13,-7.2,-5.8,3.1,3.7,over=0.1)  # pent roof over gable ground floor
    s.steps(gable,0.5,w=2.2,top=0.5,n=3)
    # Full alternating dark/light striping across the whole gable face.
    for i in range(12):
        u=5.35+0.66*i
        s.box(u-0.17,u+0.17,-6.2,-5.95,3.45,9.05-abs(u-9)*1.02,"accent")
    s.box(5,13,-6.2,-5.95,3.35,3.65,"accent")
    s.win(((5,-6.28),(13,-6.28)),0.5,1.1,5.6,6.9,"disc")  # round window over stripes
    # Diagonal braces on the dark board ground floor (front gable bay + long
    # front), as light timber diagonals.
    for (a,b) in (((5.4,-6.12),(7.8,-6.12)),((10.2,-6.12),(12.6,-6.12)),
                  ((-3,-5.12),(-0.6,-5.12)),((1.2,-5.12),(3.6,-5.12))):
        s.B.poly(s.T(*a),s.T(*b),0.5,abs(b[0]-a[0]),
                 [(-.46,0.25),(-.34,0.25),(.46,3.25),(.34,3.25)],"trim",0.06)
    s.band(-11,10,-5,5,3.25,3.5,mat="trim",off=0.08)
    # Smaller dormers along the main roof, as in the photo sequence.
    s.dormer(-2,-3.2,"S",4.6,w=1.4,h=1.4,depth=1.6)
    s.dormer(1.8,-3.2,"S",4.6,w=1.2,h=1.25,depth=1.5)
    s.dormer(-6.8,-3.4,"S",4.7,w=1.1,h=1.15,depth=1.4)
    s.chimney(-10,0,6.6,9.7,w=1.1,mat="trim")  # white far-left chimney (photo)
    # Striped/half-timbered left cross-gable (photo sequence of smaller
    # gables), pent-roof posts, and dormer window trim.
    for i in range(6):
        u=-9.15+0.72*i
        s.box(u-0.15,u+0.15,-6.7,-6.45,2.95,5.75-abs(u+7.25)*0.85,"trim")
    s.box(-9.5,-5,-6.7,-6.45,2.9,3.15,"trim")
    for u in (5.6,9.0,12.4):
        s.column(u,-6.95,0,3.25,r=0.09,mat="trim")
    s.box(5,13,-6.2,-5.95,0.32,0.52,"trim")  # dark-board ground-floor rail

    return s


SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 "Eave 3.5 m / total 9.4 m; see README.")

if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate",
                      extras={"held": True, "heldReason": "stage-6 fix, re-judge pending; see README"}))
