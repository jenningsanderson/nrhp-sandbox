#!/usr/bin/env python3
"""Kohala District Courthouse (79000754). Evidence summary in README.md.
Local frame u at 80 deg from east. Sculpt origin = footprint ring
vertex-mean anchor. No arguments; writes candidate.gltf beside itself.
No generator, no photo textures."""
import math, sys
from pathlib import Path

REF = "79000754"; NAME = "Kohala District Courthouse"
GERS = "8dc0ad7f-4a63-4780-bf47-7c3aa321971d"
FOOTPRINTS=[
 {'gersId': '8dc0ad7f-4a63-4780-bf47-7c3aa321971d', 'version': 2, 'outline': [[-155.7978669, 20.2299063], [-155.7980609, 20.2299373], [-155.7981001, 20.2297212], [-155.7979061, 20.2296902], [-155.7978669, 20.2299063]]},
]
ANG = 80; EAVE = 4.6; TOTAL = 7.8
WALL = [0.86, 0.82, 0.72, 1]; ROOF = [0.58, 0.56, 0.52, 1]
ACCENT = [0.22, 0.26, 0.24, 1]; TEXTURE = "clapboard"
ANCHOR = (-155.7979835, 20.229813749999998)
WKB = "01030000000100000005000000f3412a20887963c0f5a4a723db3a3440ec3603b7897963c06ba1bf2bdd3a3440e68d38098a7963c0a8323102cf3a3440ed985f72887963c0323619facc3a3440f3412a20887963c0f5a4a723db3a3440"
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

    # Stage-5 rebuild (judge's largest discrepancy): the original block
    # is now at its documented 56x32 ft (17.1x9.8 m) with a LATERAL
    # gable -- ridge along u, parallel to the long facade at v=7.75 --
    # and an 8-ft (2.44 m) lanai wrapping the facade and BOTH sides
    # under a hipped lanai roof. Stage 3 modelled a near-square block
    # with the facade on its short gable end plus two enormous rear
    # blocks filling the merged footprint; that massing is gone and the
    # oversize footprint is deliberately NOT filled. Rear additions are
    # small rear-corner volumes with subordinate roofs.
    # Original block: u -8.55..8.55 (17.1 m), v -2.0..7.75 (9.75 m),
    # raised on its floor (deck top 0.92); 12-ft ceiling to eave 4.6.
    s.walls(-8.55,8.55,-2.0,7.75,0.92,EAVE)
    s.roof_gable(-8.55,8.55,-2.0,7.75,EAVE,TOTAL,axis="u",over=0.5)
    # Small rear-corner additions (vertical siding, subordinate
    # single-slope roofs well below the main eave).
    for u0,u1 in ((-8.5,-4.6),(4.6,8.5)):
        s.walls(u0,u1,-5.9,-2.0,0.7,3.15)
        s.roof_shed_v(u0,u1,-5.9,-2.0,2.95,3.45,over=0.3)
        # vertical-siding strips on the rear face
        for i in range(9):
            u=u0+0.35+i*(u1-u0-0.7)/8
            s.box(u-0.035,u+0.035,-5.97,-5.90,0.75,3.1,"accent")
    # Lanai deck wrapping facade (+v) and both sides (u ends):
    # deck u -10.99..10.99, v -2.0..10.19 (2.44 m wide each side).
    s.box(-10.99,10.99,-2.0,10.19,0.72,0.92,"trim")
    # Hipped lanai roof: three slopes only (front + both sides, hip
    # corners), top edge against the original walls below the main
    # eave; no rear slope, the lanai does not wrap the back.
    s.B.roof_quad("roof",(s.T(-11.15,10.35),3.85),(s.T(11.15,10.35),3.85),
                  (s.T(8.55,7.75),4.70),(s.T(-8.55,7.75),4.70))
    s.B.roof_quad("roof",(s.T(-11.15,-2.2),3.85),(s.T(-11.15,10.35),3.85),
                  (s.T(-8.55,7.75),4.70),(s.T(-8.55,-2.0),4.70))
    s.B.roof_quad("roof",(s.T(11.15,10.35),3.85),(s.T(11.15,-2.2),3.85),
                  (s.T(8.55,-2.0),4.70),(s.T(8.55,7.75),4.70))
    # Openings: double doorway LEFT of centre on the long facade,
    # 6x6 double-hung sash; side sash; gable louvers in both gable
    # ends (centred on the 9.75 m depth); rear + addition windows.
    facade=((-8.55,7.75),(8.55,7.75))
    s.win(facade,(-2.0+8.55)/17.1,1.7,0.92,3.35,"door")
    for u in (-6.8,-4.6,0.8,3.6,6.4):
        s.win(facade,(u+8.55)/17.1,1.25,1.55,3.35)
    for seg in (((8.55,-2.0),(8.55,7.75)),((-8.55,7.75),(-8.55,-2.0))):
        for t in (0.28,0.55,0.82): s.win(seg,t,1.25,1.55,3.35)
        s.win(seg,0.5,0.85,5.35,6.55)  # framed gable louver
    rear=((8.55,-2.0),(-8.55,-2.0))
    for u in (-2.5,0.0,2.5): s.win(rear,(8.55-u)/17.1,1.15,1.55,3.35)
    for seg in (((-4.6,-5.9),(-8.5,-5.9)),((8.5,-5.9),(4.6,-5.9))):
        s.win(seg,0.5,1.05,1.4,2.95)
    # Lanai posts ~10 ft apart on facade and both sides, ELLIPTICAL
    # ARCH trim between posts (stage-5; was posts-and-rail only),
    # 3-ft railing, lattice skirt, steps on THREE sides.
    front_posts=[-10.7+i*3.06 for i in range(8)]  # -10.7 .. 10.72
    for u in front_posts: s.column(u,10.0,0.92,3.85,r=0.13)
    side_posts=[-1.6,1.5,4.6,7.7,10.0]
    for v in side_posts:
        s.column(-10.8,v,0.92,3.85,r=0.13); s.column(10.8,v,0.92,3.85,r=0.13)
    def arch_front(u0,u1):
        for k in range(7):  # segmented elliptical arch, rise 0.38 m
            f=(k+0.5)/7; u=u0+(u1-u0)*f
            h=3.42+0.38*math.sin(math.pi*f)
            s.box(u-0.24,u+0.24,9.93,10.07,h,h+0.11,"trim")
    def arch_side(u,v0,v1):
        for k in range(7):
            f=(k+0.5)/7; v=v0+(v1-v0)*f
            h=3.42+0.38*math.sin(math.pi*f)
            s.box(u-0.07,u+0.07,v-0.24,v+0.24,h,h+0.11,"trim")
    for a,b in zip(front_posts,front_posts[1:]): arch_front(a,b)
    for u in (-10.8,10.8):
        for a,b in zip(side_posts,side_posts[1:]): arch_side(u,a,b)
    s.rail(((-10.85,10.05),(10.85,10.05)),0.92,1.85,n=22)
    s.rail(((-10.85,-1.9),(-10.85,10.05)),0.92,1.85,n=13)
    s.rail(((10.85,10.05),(10.85,-1.9)),0.92,1.85,n=13)
    # Lattice skirt under the lanai deck edge (front + sides only).
    s.seg((-10.99,10.19),(10.99,10.19),0.15,0.72,"accent",off=0.05)
    s.seg((-10.99,-2.0),(-10.99,10.19),0.15,0.72,"accent",off=0.05)
    s.seg((10.99,10.19),(10.99,-2.0),0.15,0.72,"accent",off=0.05)
    # Steps on three sides: facade centre-left, both side lanais.
    s.steps(((-10.99,10.19),(10.99,10.19)),(-2.0+10.99)/21.98,w=2.4,top=0.92,n=4)
    s.steps(((-10.99,-2.0),(-10.99,10.19)),0.55,w=2.0,top=0.92,n=4)
    s.steps(((10.99,10.19),(10.99,-2.0)),0.45,w=2.0,top=0.92,n=4)
    s.band(-8.55,8.55,-2.0,7.75,4.25,4.6,mat="trim",off=0.07)

    return s


SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 "Eave 4.6 m / total 7.8 m; see README.")

if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate",
                      extras={"held": True, "heldReason": "pending independent judge (see README)"}))
