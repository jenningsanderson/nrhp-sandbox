#!/usr/bin/env python3
"""Puunene School (00000663). Evidence: Two-story concrete Classical Revival school (1922), 19 classrooms; front rhythm A/A/B/C/B/A/A, pilasters, small portico on two Tuscan columns; jalousie replacements; concrete fire stairs at both ends; asphalt-shingle roof. Photo front + 1981 front viewed.
Local frame u at 48 deg from east. Sculpt origin = footprint ring
vertex-mean anchor. No arguments; writes candidate.gltf beside itself.
No generator, no photo textures."""
import math, sys
from pathlib import Path

REF = "00000663"; NAME = "Puunene School"
GERS = "e4667c22-7cda-4348-baad-8450f99f79e9"
FOOTPRINTS=[
 {'gersId': 'e4667c22-7cda-4348-baad-8450f99f79e9', 'version': 1, 'outline': [[-156.4486357, 20.8625484], [-156.4489082, 20.8622635], [-156.448768, 20.8621465], [-156.4484955, 20.8624313], [-156.4486357, 20.8625484]]},
]
ANG = 48; EAVE = 7.6; TOTAL = 8.25
WALL = [0.78,0.72,0.60,1]; ROOF = [0.52,0.50,0.47,1]
ACCENT = [0.14,0.18,0.20,1]; TEXTURE = "stucco"  # smooth concrete, not ashlar
ANCHOR = (-156.44870185000002, 20.862347425000003)
WKB = "010300000001000000050000002e6a41395b8e63c09637d1f8cfdc344000bdba745d8e63c0d508fd4cbddc3440b96fb54e5c8e63c062dc0da2b5dc3440e71c3c135a8e63c0f98b344cc8dc34402e6a41395b8e63c09637d1f8cfdc3440"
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
    s.walls(-21.2,21.2,-9.75,9.75,0,EAVE)
    # near-flat very low hip, deep wide eaves (both nomination photos)
    s.roof_hip(-21.2,21.2,-9.75,9.75,EAVE,TOTAL,inset=8.0,over=1.3)
    s.box(-3.4,3.4,-12.0,-9.7,0,0.45,"trim")  # portico platform/steps base
    s.box(-3.6,3.6,-12.2,-9.5,4.02,4.32,"trim")  # flat portico slab (photo), not hipped
    s.box(-3.75,3.75,-12.35,-9.4,3.88,4.04,"trim")  # portico fascia

    # Openings / features
    front=((-21.2,-9.75),(21.2,-9.75)); back=((21.2,9.75),(-21.2,9.75))
    # A bays: three double windows per floor; B bays: two narrow; C: portico + four narrow above
    for cu in (-18.0,-12.4,12.4,18.0):
        for du in (-1.5,0,1.5):
            for h0,h1 in ((1.1,3.1),(4.7,6.7)):
                s.win(front,(cu+du+21.2)/42.4,1.32,h0,h1)  # wide jalousie band
    for cu in (-6.4,6.4):
        for du in (-0.8,0.8):
            for h0,h1 in ((1.1,3.1),(4.7,6.7)):
                s.win(front,(cu+du+21.2)/42.4,0.98,h0,h1)
    for du in (-1.8,-0.6,0.6,1.8):
        s.win(front,(du+21.2)/42.4,0.82,4.7,6.7)
    s.win(front,0.5,2.0,0.45,3.3,"door")
    for i in range(13):  # rear classroom windows, two floors
        u=-19.2+i*3.2
        for h0,h1 in ((1.1,3.1),(4.7,6.7)):
            s.win(back,(21.2-u)/42.4,1.5,h0,h1)
    for seg in (((21.2,-9.75),(21.2,9.75)),((-21.2,9.75),(-21.2,-9.75))):
        for t in (0.22,0.5,0.78):
            for h0,h1 in ((1.1,3.1),(4.7,6.7)):
                s.win(seg,t,1.4,h0,h1)
    for u in (-22.0,22.0):  # added concrete fire stairs: open balcony-like
        # flights (1981 photo), not solid full-height towers
        for h in (3.55,6.85):
            s.box(u-0.85,u+0.85,-3.0,3.0,h,h+0.22,"trim")  # landing slabs
            s.box(u-0.85,u+0.85,-3.0,-2.85,h+0.22,h+1.05,"trim")  # rails
            s.box(u-0.85,u+0.85,2.85,3.0,h+0.22,h+1.05,"trim")
        for v in (-2.8,2.8):
            s.column(u,v,0,7.07,r=0.17,mat="trim")
        s.box(u-0.8,u+0.8,-0.35,0.35,0,3.55,"wall")  # central stair spine

    # Materials / refinement
    for u in (-21.0,-15.2,-9.4,-3.6,3.6,9.4,15.2,21.0):  # pilasters, corner wraps implied
        s.box(u-0.35,u+0.35,-10.02,-9.68,0,EAVE,"trim")
        s.box(u-0.35,u+0.35,9.68,10.02,0,EAVE,"trim")
    s.band(-21.2,21.2,-9.75,9.75,7.15,7.6,mat="trim",off=0.09)  # cornice
    s.band(-21.2,21.2,-9.75,9.75,3.75,4.05,mat="trim",off=0.06)  # floor band
    s.band(-21.2,21.2,-9.75,9.75,0,0.5,mat="trim",off=0.06)
    for u in (-2.6,2.6):  # two free-standing Tuscan portico columns
        s.column(u,-11.5,0.45,3.9,r=0.28,mat="trim")
        s.box(u-0.42,u+0.42,-11.92,-11.08,3.62,3.92,"trim")
    s.steps(((-3.4,-12.0),(3.4,-12.0)),0.5,w=3.2,top=0.45,n=3)

    return s


SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 "Eave 7.6 m / total 8.25 m (stage-5 low hip per photos); see README.")

if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate",
                      extras={"held": True, "heldReason": "pending independent judge; reassigned-size match (see README)"}))
