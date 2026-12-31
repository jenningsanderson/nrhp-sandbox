#!/usr/bin/env python3
"""Palama Fire Station (76000661). Evidence: 1901 English-bond brick fire station, plan 65x45 ft facing North King St, 75-ft brick/stucco hose-drying tower at rear with coupled stilted-arch vents, hip roof (originally tile, now shingled), corbie-stepped gable on forward slope, four basket-arch service doors (two in frontispiece), upper gallery of three arches with balustrade flanked by double-hung windows, Flemish-bond string courses/voussoirs with striped sunburst brickwork in photos. Photos 1-2 viewed (west face from North King, south+west facades).
Local frame u at -68 deg from east. Sculpt origin = footprint ring
vertex-mean anchor. No arguments; writes candidate.gltf beside itself.
No generator, no photo textures."""
import math, sys
from pathlib import Path
REF = "76000661"; NAME = 'Palama Fire Station'
GERS = "96349f62-0f5a-4b21-b0d6-1fbc932922ec"
FOOTPRINTS=[
 {'gersId': '96349f62-0f5a-4b21-b0d6-1fbc932922ec', 'version': 4, 'outline': [[-157.8678194, 21.3238811], [-157.8678891, 21.3240379], [-157.867968, 21.3240074], [-157.8678982, 21.3238507], [-157.8678194, 21.3238811]]},
]
ANG = -68; EAVE = 7.6; TOTAL = 18.0
WALL = [0.56, 0.33, 0.25, 1]; ROOF = [0.38, 0.34, 0.32, 1]
ACCENT = [0.3, 0.17, 0.13, 1]; TEXTURE = "brick"
ANCHOR = (-157.867893675, 21.323944275000002)
WKB = "01030000000100000005000000b3ba302dc5bb63c0e24a2cdfe9523540c2a15cbfc5bb63c01e2ad725f45235402fbfd364c6bb63c078a92226f25235403c2872d2c5bb63c0664925e1e7523540b3ba302dc5bb63c0e24a2cdfe9523540"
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
    # Stage 5 fix: long King St facade (v=4.4) carries the 2 service doors,
    # 3-arch gallery and flanking windows; hose tower centred behind ridge;
    # corbie-stepped gable centred on forward slope; brick + striped
    # sunburst voussoirs. Footprint is a half-width fragment (flagged).
    s.walls(-9,9,-4.4,4.4,0,7.6); s.roof_hip(-9,9,-4.4,4.4,7.6,10.4,5,over=0.9)  # wide eaves
    s.walls(-2,2,-4.4,-0.4,0,15.5)  # hose-drying tower, centred behind ridge
    s.roof_hip(-2,2,-4.4,-0.4,15.5,18.0,1.8,over=0.5)
    front=((-9,4.4),(9,4.4)); back=((9,-4.4),(-9,-4.4))
    sideA=((-9,-4.4),(-9,4.4)); sideB=((9,4.4),(9,-4.4))
    for t in (0.36,0.64):  # pale paneled service doors with arch frames
        s.win(front,t,2.7,0,4.1,"arch")
        s.win(front,t,2.2,0.15,3.7,mat="trim")
    for t in (0.36,0.5,0.64): s.win(front,t,1.8,4.9,7.2,"arch")  # gallery arches
    for t in (0.12,0.86):  # flanking double-hung windows, both floors
        s.win(front,t,1.25,1.1,3.4); s.win(front,t,1.25,4.9,7.0)
    s.rail(((-4.6,5.05),(4.6,5.05)),4.35,5.2,14)  # gallery balustrade
    s.box(-4.8,4.8,4.4,5.15,4.15,4.4,"trim")
    # corbie-stepped gable centred on forward slope, with louver
    for i,(hw,hh) in enumerate(((2.4,9.2),(1.8,9.9),(1.2,10.6),(0.6,11.3))):
        s.box(-hw,hw,3.55,4.55,7.6,hh,"wall")
    s.win((( -1.2,4.55),(1.2,4.55)),0.5,1.1,8.3,10.1,"arch")
    for seg in (sideA,sideB):
        for t in (0.3,0.7):
            s.win(seg,t,1.2,1.1,3.4); s.win(seg,t,1.2,4.9,7.0)
    for t in (0.2,0.8): s.win(back,t,1.25,1.1,3.4); s.win(back,t,1.25,4.9,7.0)
    for h in (10.5,12.5,14.2):
        s.win(((-2,-0.4),(2,-0.4)),0.5,1.2,h,h+1.5,"arch")  # tower vents, front face
        s.win(((2,-4.4),(2,-0.4)),0.5,1.0,h,h+1.4,"arch")
    for h in (4.35,7.15): s.band(-9,9,-4.4,4.4,h,h+0.34,"trim",0.10)  # string courses
    s.band(-9,9,-4.4,4.4,0,0.8,"accent",0.08)
    # striped sunburst voussoirs over doors and gallery arches
    for cu in (-2.52,2.52,-2.52,0,2.52):
        hh=4.25 if abs(cu)>0.1 and cu in (-2.52,2.52) else 7.35
        for i in range(7):
            u=cu-1.35+i*0.45
            s.box(u,u+0.38,4.42,4.62,hh-0.15+(0.35 if i in (2,3,4) else 0),hh+0.55,
                  "trim" if i%2 else "accent")
    return s

SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 "Eave 7.6 m / total 18.0 m; see README.")
if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate",
                      extras={"held": True, "heldReason": "pending independent judge; see README"}))
