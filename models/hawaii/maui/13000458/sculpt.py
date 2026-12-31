#!/usr/bin/env python3
"""Kaluakini, William K., House (13000458). Evidence: Craftsman Plantation house (1927), one story, 50 x 48.4 ft, gable-on-hip wood-shingle roofs, two large cross gables with louvered vents, wide porch on west (9.5 ft) and north (8.6 ft) on paired tapered box columns over a 2.375 ft knee wall, deep eaves/scroll-sawn rafter tails, nine-over-one sash, glazed entry doors with nine-light transoms, bay window in west wall. Photos NOT digitized (placeholder); text-only evidence.
Local frame u at 24 deg from east. Sculpt origin = footprint ring
vertex-mean anchor. No arguments; writes candidate.gltf beside itself.
No generator, no photo textures."""
import math, sys
from pathlib import Path

REF = "13000458"; NAME = "Kaluakini, William K., House"
GERS = "6115f630-0b05-4058-a818-3316a79a79e8"
FOOTPRINTS=[
 {'gersId': '6115f630-0b05-4058-a818-3316a79a79e8', 'version': 4, 'outline': [[-156.671199, 20.864679], [-156.671133, 20.864541], [-156.671006, 20.864593], [-156.671072, 20.864731], [-156.671199, 20.864679]]},
]
ANG = 24; EAVE = 3.45; TOTAL = 5.45
WALL = [0.82,0.79,0.68,1]; ROOF = [0.42,0.34,0.27,1]
ACCENT = [0.16,0.20,0.17,1]; TEXTURE = "clapboard"
ANCHOR = (-156.67110250000002, 20.864635999999997)
WKB = "01030000000100000005000000744353767a9563c0b9895a9a5bdd344086c8e9eb799563c0170d198f52dd34406f2d93e1789563c0bc5983f755dd34405da8fc6b799563c05ed6c4025fdd3440744353767a9563c0b9895a9a5bdd3440"
HERE = Path(__file__).resolve().parent
ROOT = next(q for q in HERE.parents if (q / "pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(ROOT / "pipeline")); sys.path.insert(0, str(ROOT / "pipeline" / "manual"))
from sculpt_lib import (UVSculptor, footprint_from_wkb, uv_transform,
                        ModelSpec, write_model, Builder, install_panelization)

# Panelize large wall planes (<=2.6 m): single-quad walls mis-sort in
# centroid/painter renderers, drawing blank triangular facets over
# openings (judge stage-4 defect, all Maui tranche A).
install_panelization(Builder, [True, 2.6])
PTS = footprint_from_wkb(WKB, *ANCHOR)
T, _th = uv_transform(ANG)


def build():
    s = UVSculptor(PTS, T, _th)

    # Massing / roof
    s.walls(-7.2,4.6,-5.4,8.35,0.55,EAVE)  # house body; porch wraps west (v<0) + north (u>0)
    s.box(-7.2,7.2,-8.35,-5.4,0.3,0.6,"trim")  # west porch deck (9.5 ft deep)
    s.box(4.6,7.2,-5.4,8.35,0.3,0.6,"trim")  # north porch deck (8.6 ft deep)
    s.roof_hip(-7.2,7.2,-8.35,8.35,EAVE,TOTAL,inset=6.8,over=0.8)  # gable-on-hip, deep eaves
    # smaller cross gables (outer gable ends only, no internal triangles)
    from sculpt_lib import P
    s.B.roof_quad("roof",(s.T(2.7,-8.75),3.85),(s.T(2.7,-2.6),3.85),
                  (s.T(0,-2.6),5.0),(s.T(0,-8.75),5.0))
    s.B.roof_quad("roof",(s.T(-2.7,-2.6),3.85),(s.T(-2.7,-8.75),3.85),
                  (s.T(0,-8.75),5.0),(s.T(0,-2.6),5.0))
    s.B.g.triangle("wall",P(s.T(-2.3,-8.35),3.85),P(s.T(2.3,-8.35),3.85),P(s.T(0,-8.35),5.0))
    s.B.roof_quad("roof",(s.T(2.6,3.2),3.85),(s.T(7.6,3.2),3.85),
                  (s.T(7.6,5.5),5.0),(s.T(2.6,5.5),5.0))
    s.B.roof_quad("roof",(s.T(7.6,7.8),3.85),(s.T(2.6,7.8),3.85),
                  (s.T(2.6,5.5),5.0),(s.T(7.6,5.5),5.0))
    s.B.g.triangle("wall",P(s.T(7.2,7.8),3.85),P(s.T(7.2,3.2),3.85),P(s.T(7.2,5.5),5.0))

    # Openings / features
    west=((-7.2,-5.4),(4.6,-5.4)); north=((4.6,8.35),(4.6,-5.4))
    s.win(west,0.5,1.9,0.6,3.05,"door")  # pair of glazed entry doors, west facade
    s.win(north,0.62,1.1,0.6,3.05,"door")  # single glazed door from north porch
    for t in (0.14,0.3,0.72,0.88):  # nine-over-one sash, west facade
        s.win(west,t,1.05,1.0,3.0)
    for t in (0.18,0.38,0.85):
        s.win(north,t,1.05,1.0,3.0)
    back=((4.6,8.35),(-7.2,8.35)); south=((-7.2,8.35),(-7.2,-5.4))
    for t in (0.2,0.5,0.8):
        s.win(back,t,1.05,1.0,3.0)
    for t in (0.25,0.55,0.85):
        s.win(south,t,1.05,1.0,3.0)
    # Bay window in west wall (master bedroom, south portion): projecting framed glass
    s.box(-6.1,-3.7,-6.15,-5.3,0.55,0.95,"trim")
    s.box(-5.55,-4.25,-6.18,-6.02,0.95,2.95,"accent")  # cant bay front glass
    s.seg((-6.0,-5.45),(-5.55,-6.1),0.95,2.95,"accent")
    s.seg((-4.25,-6.1),(-3.8,-5.45),0.95,2.95,"accent")
    for u in (-5.55,-4.9,-4.25):
        s.box(u-0.07,u+0.07,-6.22,-5.96,0.95,2.95,"trim")
    s.box(-5.62,-4.18,-6.22,-5.96,1.9,2.04,"trim")  # sash rail
    s.box(-6.2,-3.6,-6.25,-5.25,2.95,3.18,"trim")
    # Paired tapered box columns on knee wall, west + north porch edges
    for u in (-6.8,-3.4,0.0,3.4,6.8):  # paired tapered box columns (stepped taper)
        for du in (-0.24,0.24):
            s.box(u+du-0.17,u+du+0.17,-8.32,-7.98,1.32,2.4,"trim")
            s.box(u+du-0.12,u+du+0.12,-8.27,-8.03,2.4,3.45,"trim")
    for v in (-4.6,-0.8,3.0,7.6):
        for dv in (-0.24,0.24):
            s.box(6.88,7.22,v+dv-0.17,v+dv+0.17,1.32,2.4,"trim")
            s.box(6.93,7.17,v+dv-0.12,v+dv+0.12,2.4,3.45,"trim")
    s.box(-7.2,7.2,-8.35,-8.0,0.6,1.32,"wall")  # west knee wall (2.375 ft)
    s.box(6.85,7.2,-8.35,8.35,0.6,1.32,"wall")  # north knee wall

    # Materials / refinement
    for cu,vf in ((0.0,-8.42),):  # louvered vent in west cross-gable end
        s.box(cu-0.45,cu+0.45,vf-0.09,vf+0.09,4.05,4.68,"trim")
        for k in range(3):
            h=4.15+k*0.17
            s.box(cu-0.36,cu+0.36,vf-0.14,vf+0.14,h,h+0.07,"accent")
    s.box(7.13,7.31,5.05,5.95,4.05,4.68,"trim")  # louvered vent, north cross-gable end
    for k in range(3):
        h=4.15+k*0.17
        s.box(7.08,7.36,5.14,5.86,h,h+0.07,"accent")
    s.band(-7.2,7.2,-8.35,8.35,0,0.55,mat="trim",off=0.05)  # post-and-beam base skirt
    s.steps(((-2.0,-8.35),(2.0,-8.35)),0.5,w=2.2,top=0.6,n=5)  # five concrete risers to porch
    for u in range(-6,7,2):  # scroll-sawn rafter tails hint under west eave
        s.box(u-0.07,u+0.07,-8.75,-8.15,3.18,3.42,"trim")

    return s


SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 "Eave 3.45 m / total 5.45 m (stage-5 smaller cross gables); see README.")

if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate",
                      extras={"held": True, "heldReason": "pending independent judge; photos not digitized (text-only); Lahaina 2023 fire survival unverified - footprint may be pre-fire geometry"}))
