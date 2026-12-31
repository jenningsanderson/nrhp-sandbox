#!/usr/bin/env python3
"""St. Benedict's Catholic Church (79000753). Evidence summary in README.md.
Local frame u at 7 deg from east. Sculpt origin = footprint ring
vertex-mean anchor. No arguments; writes candidate.gltf beside itself.
No generator, no photo textures."""
import math, sys
from pathlib import Path

REF = "79000753"; NAME = "St. Benedict's Catholic Church"
GERS = "2134bde4-d330-4e96-805a-bb796555af5d"
FOOTPRINTS=[
 {'gersId': '2134bde4-d330-4e96-805a-bb796555af5d', 'version': 1, 'outline': [[-155.8882062, 19.4351171], [-155.8884224, 19.4350933], [-155.8884147, 19.4350311], [-155.8881985, 19.4350549], [-155.8882062, 19.4351171]]},
]
ANG = 7; EAVE = 4.2; TOTAL = 11.5
WALL = [0.9, 0.88, 0.82, 1]; ROOF = [0.5, 0.48, 0.44, 1]
ACCENT = [0.25, 0.22, 0.18, 1]; TEXTURE = "clapboard"
ANCHOR = (-155.88831045, 19.4350741)
WKB = "0103000000010000000500000058a3682f6c7c63c02c6e92d5636f33401521d0f46d7c63c06e354646626f33402439aae46d7c63c02f3ebb325e6f334066bb421f6c7c63c0ed7607c25f6f334058a3682f6c7c63c02c6e92d5636f3340"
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

    # Massing: small rectangular wood church, E-W axis, front west (u min),
    # 40-degree gable (nomination), corrugated iron; enclosed lattice
    # porch at west end; Gothic steeple over entrance end.
    s.walls(-9.2,11.4,-3.5,3.5,0,EAVE)
    s.roof_gable(-9.2,11.4,-3.5,3.5,EAVE,7.15,axis="u",over=0.4)
    s.walls(-11.4,-9.2,-3.1,3.1,0,3.4)  # enclosed porch
    s.roof_gable(-11.4,-9.2,-3.1,3.1,3.4,5.1,axis="u",over=0.3)
    s.box(-11.9,-11.35,-1.4,1.4,0,0.55,"trim")  # concrete steps base
    # Steeple (stage-5, judge's largest discrepancy): SQUARE clapboard
    # belfry as photographed -- the plain cylinder-and-cone with
    # protruding window boxes is gone. Square tower 4.6-7.3 m, four
    # corner pinnacles at its top, then a four-sided spire with small
    # dormer gablets around it and the cross (below).
    s.box(-10.6,-8.2,-1.25,1.25,4.6,7.3,"trim")
    s.pyramid(-9.4,0,1.38,1.38,7.3,11.0,mat="roof")
    for du in (-1.25,1.25):
        for dv in (-1.25,1.25):  # corner pinnacles
            s.cyl(-9.4+du,dv,0.16,7.3,8.15,mat="trim",seg=8)
            s.cone(-9.4+du,dv,0.24,8.15,8.95,mat="roof",seg=8)
    # Dormer gablets on the four spire faces (small gabled dormers
    # breaking the spire slope, not protruding window boxes).
    s.dormer(-9.4,-0.92,"S",7.55,w=0.55,h=0.8,depth=0.6)
    s.dormer(-9.4,0.92,"N",7.55,w=0.55,h=0.8,depth=0.6)
    s.dormer(-10.32,0,"W",7.55,w=0.55,h=0.8,depth=0.6)
    s.dormer(-8.48,0,"E",7.55,w=0.55,h=0.8,depth=0.6)
    # Openings: FIVE lancet windows per side (stage-5; photos show
    # five, stage 3 modelled four), pointed-arch trim; pair of west
    # doors; two louvered lancets on EACH belfry face.
    for seg in (((-9.2,-3.5),(11.4,-3.5)),((11.4,3.5),(-9.2,3.5))):
        for i in range(5):
            s.win(seg,0.13+i*0.185,0.95,1.35,3.55,"gothic")
    s.win(((-11.4,-3.1),(-11.4,3.1)),0.5,1.7,0.55,3.05,"door")
    for seg in (((-10.6,-1.25),(-8.2,-1.25)),((-8.2,1.25),(-10.6,1.25)),
                ((-8.2,-1.25),(-8.2,1.25)),((-10.6,1.25),(-10.6,-1.25))):
        for t in (0.32,0.68):
            s.win(seg,t,0.45,5.15,6.85,"gothic")  # louvered belfry lancets
    # Materials/refinement: lattice porch panels, cross finial, trim
    # bands, steps. Interior painted decoration not modelled (exterior).
    # Stage-5: the defining POINTED-ARCH LATTICE PANEL is now on the
    # west porch FRONT over/around the pair of doors (stage 3 had only
    # side strips): lattice fields flanking the doors plus a pointed-
    # arch lattice tympanum above them, peak at 4.7 m in the porch
    # gable. Thin accent strips on the front plane u=-11.45.
    for v in [x*0.31-2.79 for x in range(19)]:
        if abs(v)<0.95: continue  # keep the door pair clear
        s.box(-11.50,-11.40,v-0.045,v+0.045,0.55,3.25,"accent")
    for h in (1.15,1.85,2.55,3.2):
        for v0,v1 in ((-2.95,-0.95),(0.95,2.95)):
            s.box(-11.50,-11.40,v0,v1,h,h+0.09,"accent")
    for v in [x*0.30-1.20 for x in range(9)]:  # pointed-arch tympanum
        top=4.70-1.15*abs(v)/1.35
        s.box(-11.50,-11.40,v-0.045,v+0.045,3.25,top,"accent")
    for h,half in ((3.65,1.18),(4.05,0.92),(4.40,0.55)):
        s.box(-11.50,-11.40,-half,half,h,h+0.09,"accent")
    for v in (-3.16,3.16):  # side lattice strips retained
        for i in range(5):
            u=-11.25+i*0.45
            s.box(u,u+0.14,v-0.05,v+0.05,0.5,3.3,"accent")
    s.box(-9.48,-9.32,-0.08,0.08,11.0,12.05,"accent")  # cross upright
    s.box(-9.75,-9.05,-0.08,0.08,11.55,11.72,"accent")  # cross arm
    s.band(-9.2,11.4,-3.5,3.5,0,0.45,mat="trim",off=0.06)
    s.steps(((-11.4,-3.1),(-11.4,3.1)),0.5,w=2.0,top=0.55,n=3)

    return s


SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 "Eave 4.2 m / total 11.5 m; see README.")

if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate",
                      extras={"held": True, "heldReason": "pending independent judge (see README)"}))
