#!/usr/bin/env python3
"""Gomes, Frank and Theresa, House (01000616). Evidence: Single-story ca.1924 Hawaiian-vernacular house, 2,094 sq ft, complex H plan, post-and-pier, modified hip roof with gables over center and east/west wings (all facing north/south), overhanging eaves/exposed rafters, front+rear lanais between wings with jigsaw balustrades, bay windows (four double-hung each) at front of both wings, cedar-shingle walls, asphalt shingles, lattice under floor. Photo front viewed.
Local frame u at 25 deg from east. Sculpt origin = footprint ring
vertex-mean anchor. No arguments; writes candidate.gltf beside itself.
No generator, no photo textures."""
import math, sys
from pathlib import Path

REF = "01000616"; NAME = "Gomes, Frank and Theresa, House"
GERS = "acc71d9f-4540-48ff-a7e9-5697606fd5e8"
FOOTPRINTS=[
 {'gersId': 'acc71d9f-4540-48ff-a7e9-5697606fd5e8', 'version': 4, 'outline': [[-156.314726, 20.846441], [-156.314682, 20.846352], [-156.314514, 20.846425], [-156.314581, 20.84656], [-156.314696, 20.84651], [-156.314673, 20.846464], [-156.314726, 20.846441]]},
]
ANG = 25; EAVE = 3.45; TOTAL = 5.15
WALL = [0.52,0.44,0.36,1]; ROOF = [0.30,0.28,0.27,1]
ACCENT = [0.15,0.19,0.18,1]; TEXTURE = "clapboard"
ANCHOR = (-156.31464533333335, 20.846458666666667)
WKB = "010300000001000000070000006ea6423c128a63c058fe7c5bb0d834407a54fcdf118a63c079e75086aad834404b04aa7f108a63c04d840d4fafd834402d5e2c0c118a63c00d1afa27b8d83440d38558fd118a63c0a9bc1de1b4d83440e57d1ccd118a63c0c93d5dddb1d834406ea6423c128a63c058fe7c5bb0d83440"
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
    # H plan: both wing fronts aligned at v=7.35 with lanai between them
    # (documented symmetric front; L footprint notch is the lanai court)
    s.walls(-8.4,-3.0,-9.1,7.35,0.55,EAVE)  # west wing
    s.walls(5.0,10.8,-9.1,7.35,0.55,EAVE)  # east wing
    s.walls(-3.0,5.0,-3.5,2.5,0.55,EAVE)  # center living/dining wing (H crossbar)
    s.box(-3.0,5.0,2.5,6.6,0.35,0.6,"trim")  # front lanai deck between wings
    s.box(-3.0,5.0,-7.2,-3.5,0.35,0.6,"trim")  # rear lanai deck
    s.roof_hip(-8.4,10.8,-9.1,7.35,EAVE,TOTAL,inset=7.6,over=0.75)  # modified hip over H plan
    from sculpt_lib import P
    for cu in (-5.7,1.0,7.9):  # small low gables, front and rear (outer ends only)
        for va,vb,vt in ((4.0,7.65,7.35),(-9.65,-5.75,-9.1)):
            s.B.roof_quad("roof",(s.T(cu+2.0,va),3.9),(s.T(cu+2.0,vb),3.9),
                          (s.T(cu,vb),4.75),(s.T(cu,va),4.75))
            s.B.roof_quad("roof",(s.T(cu-2.0,vb),3.9),(s.T(cu-2.0,va),3.9),
                          (s.T(cu,va),4.75),(s.T(cu,vb),4.75))
            s.B.g.triangle("wall",P(s.T(cu-1.7,vt),3.9),P(s.T(cu+1.7,vt),3.9),P(s.T(cu,vt),4.75))

    # Openings / features
    # Bay windows at front of both wings: projecting glass with white framing
    for cu,vf in ((-5.7,7.35),(7.9,7.35)):  # aligned cant bays, white trim
        s.box(cu-2.1,cu+2.1,vf-0.1,vf+0.85,0.55,0.95,"trim")
        s.box(cu-1.35,cu+1.35,vf+0.78,vf+0.95,0.95,2.95,"accent")  # front glass
        s.seg((cu-2.0,vf+0.05),(cu-1.35,vf+0.85),0.95,2.95,"accent")  # cant sides
        s.seg((cu+1.35,vf+0.85),(cu+2.0,vf+0.05),0.95,2.95,"accent")
        for du in (-1.35,-0.68,0,0.68,1.35):  # four double-hung lights, white frames
            s.box(cu+du-0.07,cu+du+0.07,vf+0.72,vf+1.0,0.95,2.95,"trim")
        s.box(cu-1.42,cu+1.42,vf+0.72,vf+1.0,1.88,2.02,"trim")  # sash rail
        s.box(cu-2.15,cu+2.15,vf-0.15,vf+0.95,2.95,3.18,"trim")
    front_c=((-3.0,2.5),(5.0,2.5)); rear_c=((5.0,-3.5),(-3.0,-3.5))
    s.win(front_c,0.5,1.9,0.6,2.95,"door")  # double ten-light doors to front lanai
    s.win(rear_c,0.5,1.9,0.6,2.95,"door")
    for seg in (front_c,rear_c):  # two-over-two windows flanking lanai doors
        s.win(seg,0.14,0.9,1.0,2.85); s.win(seg,0.86,0.9,1.0,2.85)
    for seg,ts in (((( -8.4,-9.1),(-8.4,7.35)),(0.2,0.45,0.7,0.9)),
                   (((10.8,7.35),(10.8,-9.1)),(0.2,0.45,0.7,0.9)),
                   (((10.8,-9.1),(-8.4,-9.1)),(0.12,0.3,0.7,0.88))):
        for t in ts:
            s.win(seg,t,0.9,1.05,2.9)  # ~35x60 in double-hung windows
    for u in (-2.7,0.2,3.1,4.7):  # lanai posts + jigsaw balustrade hint
        s.column(u,6.35,0.6,3.35,r=0.1,mat="trim")
        s.column(u,-6.95,0.6,3.35,r=0.1,mat="trim")
    s.rail(((-3.0,6.45),(5.0,6.45)),0.6,1.55,n=17)
    s.rail(((-3.0,-7.05),(5.0,-7.05)),0.6,1.55,n=17)

    # Materials / refinement
    for cu in (-5.7,1.0,7.9):  # small vertical-slat vents beneath front gables
        s.box(cu-0.4,cu+0.4,7.3,7.46,3.98,4.48,"trim")
        for du in (-0.24,-0.08,0.08,0.24):
            s.box(cu+du-0.04,cu+du+0.04,7.42,7.52,4.04,4.42,"accent")
    s.band(-8.4,10.8,-9.1,7.35,0,0.55,mat="accent",off=0.04)  # lattice under floor
    s.steps(((-1.0,6.6),(3.0,6.6)),0.5,w=1.7,top=0.6,n=6)  # six front concrete stairs (approx)
    s.steps(((-1.0,-7.2),(3.0,-7.2)),0.5,w=1.7,top=0.6,n=3)  # three rear steps
    for u in (-6.0,1.0,8.0):  # exposed rafter tails hint under front eave
        s.box(u-0.08,u+0.08,7.15,7.85,3.28,3.45,"trim")

    return s


SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 "Eave 3.45 m / total 5.15 m (stage-5 small gables per photo); see README.")

if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate",
                      extras={"held": True, "heldReason": "pending independent judge; H-plan approximated inside L-shaped footprint"}))
