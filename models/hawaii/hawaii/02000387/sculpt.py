#!/usr/bin/env python3
"""Waiakea Mission Station--Hilo Station (Haili Congregational Church) (02000387). Evidence: 50x75 ft wood-frame Greek Revival church (1859), north pedimented facade, 3-tier central tower, 4 pilasters/3 bays, two double doors, four 12/12 windows per side, corrugated-metal low-pitch gable, stone foundation, concrete terrace. Photos 1-6 viewed (front/left/right/rear/interior).
Local frame u at 121 deg from east. Sculpt origin = footprint ring
vertex-mean anchor. No arguments; writes candidate.gltf beside itself.
No generator, no photo textures."""
import math, sys
from pathlib import Path

REF = "02000387"; NAME = "Waiakea Mission Station--Hilo Station (Haili Congregational Church)"
GERS = "2cac87d8-0ec2-4bd8-b731-3a2898214b4f"
FOOTPRINTS=[
 {'gersId': '2cac87d8-0ec2-4bd8-b731-3a2898214b4f', 'version': 1, 'outline': [[-155.0889137, 19.7236154], [-155.0888956, 19.7236251], [-155.0889378, 19.7236948], [-155.0889543, 19.7236859], [-155.0890717, 19.7238794], [-155.0891743, 19.7238242], [-155.0890487, 19.723617], [-155.0890029, 19.7235415], [-155.0889018, 19.7235958], [-155.0889137, 19.7236154]]},
]
ANG = 121; EAVE = 6.4; TOTAL = 13.9
WALL = [0.92, 0.9, 0.84, 1]; ROOF = [0.62, 0.64, 0.63, 1]
ACCENT = [0.16, 0.22, 0.2, 1]; TEXTURE = "clapboard"
ANCHOR = (-155.08898897777777, 19.723675455555554)
WKB = "0103000000010000000a00000053358b61d86263c0c8e1dddb3eb9334044d8953bd86263c092109b7e3fb933401acc1594d86263c00749fa0f44b93340d62ab0b6d86263c08a13a97a43b93340f9cfe4acd96263c0843f0d2950b9334099c40f84da6263c0a90df38a4cb933400bc8a87cd96263c063d4b5f63eb93340f9179c1cd96263c07dcc07043ab93340c7719648d86263c0e08508933db9334053358b61d86263c0c8e1dddb3eb93340"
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
    # Massing / roof

    s.walls(1.2,24.0,-4.4,8.6,0,EAVE)
    s.roof_gable(1.2,24.0,-4.4,8.6,EAVE,8.2,axis="u",over=0.35)
    s.box(19.3,24.0,-0.3,4.5,0,8.7,"wall")       # tower tier 1 (front, central)
    s.box(20.0,23.6,0.3,3.9,8.7,11.0,"wall")     # tier 2, progressively smaller
    s.box(20.5,23.1,0.8,3.4,11.0,13.1,"wall")    # louver tier
    # Pedimented (gable) tower cap, ridge front-to-back (along u), per
    # nomination text/Photo 1 -- not a pyramid (stage-5 judge fix).
    s.roof_gable(20.5,23.1,0.8,3.4,13.1,TOTAL,axis="u",over=0.25)
    s.box(24.0,25.6,-4.4,8.6,0,0.45,"trim")      # concrete terrace

    # Openings / features

    front=((24.0,-4.4),(24.0,8.6)); rear=((1.2,8.6),(1.2,-4.4))
    sideA=((1.2,-4.4),(24.0,-4.4)); sideB=((24.0,8.6),(1.2,8.6))
    s.win(front,0.19,1.9,0.45,3.6,"door"); s.win(front,0.81,1.9,0.45,3.6,"door")
    for t in (0.16,0.39,0.61,0.84):  # four large 12/12 per side
        s.win(sideA,t,1.35,1.8,5.3); s.win(sideB,t,1.35,1.8,5.3)
    s.win(rear,0.28,1.3,1.8,5.3); s.win(rear,0.72,1.3,1.8,5.3)  # stained-glass pair, south end
    for seg in (((23.1,0.8),(23.1,3.4)),((20.5,3.4),(20.5,0.8)),
                ((20.5,3.4),(23.1,3.4)),((23.1,0.8),(20.5,0.8))):
        s.win(seg,0.5,0.85,11.35,12.85,"arch")   # tall tower louvers, each face
    # Terrace steps serve BOTH facade doors (t=0.19/0.81), not centre only.
    s.steps(((25.6,-4.4),(25.6,8.6)),0.19,w=2.8,top=0.45,n=3)
    s.steps(((25.6,-4.4),(25.6,8.6)),0.81,w=2.8,top=0.45,n=3)
    # Concrete ramp at NE corner of terrace (v=-4.4 end is the NE end in
    # this frame), stepped approximation descending away from terrace.
    for i in range(4):
        s.box(24.1,25.5,-4.4-(i+1)*0.95,-4.4-i*0.95,0,0.45*(4-i)/4,"trim")

    # Materials / refinement

    for v in (-4.25,-0.35,4.55,8.45):  # four panelled facade pilasters
        s.box(23.85,24.22,v-0.32,v+0.32,0,EAVE,"trim")
    s.box(23.9,24.25,-4.4,8.6,5.85,6.4,"trim")   # architrave/frieze/cornice
    # Side/rear pilaster order (stage-5 judge fix): corner + intermediate
    # pilasters on both side walls, windows centred between them, and on
    # the rear gable end (corners + central, stained glass between).
    for u in (1.55,7.5,12.6,17.7,23.6):
        s.box(u-0.32,u+0.32,-4.6,-4.3,0,EAVE,"trim")   # side A (v=-4.4)
        s.box(u-0.32,u+0.32,8.5,8.8,0,EAVE,"trim")     # side B (v=8.6)
    for v in (-4.1,2.1,8.3):
        s.box(0.98,1.34,v-0.32,v+0.32,0,EAVE,"trim")   # rear gable end
    # Door surrounds: pilasters + cornice cap framing each double door
    # (doors centred v=-1.93 and v=6.13 on the facade).
    for dv in (-1.93,6.13):
        for v in (dv-1.18,dv+1.18):
            s.box(23.85,24.22,v-0.18,v+0.18,0.45,4.2,"trim")
        s.box(23.85,24.32,dv-1.36,dv+1.36,4.2,4.5,"trim")
    # Stone foundation differentiated in dark stone tone (accent), to
    # photo height; was same-tone trim band.
    s.band(1.2,24.0,-4.4,8.6,0,0.85,mat="accent",off=0.07)
    s.band(20.0,23.6,0.3,3.9,10.75,11.0,mat="trim",off=0.09)
    s.band(20.5,23.1,0.8,3.4,12.85,13.1,mat="trim",off=0.09)  # tower cornice
    # Paired block modillions directly below the tower cornice, all faces.
    for t in (0.22,0.5,0.78):
        u=20.5+2.6*t; v=0.8+2.6*t
        for du in (-0.22,0.22):
            s.box(u+du-0.11,u+du+0.11,0.62,0.86,12.5,12.85,"trim")
            s.box(u+du-0.11,u+du+0.11,3.34,3.58,12.5,12.85,"trim")
            s.box(20.32,20.56,v+du-0.11,v+du+0.11,12.5,12.85,"trim")
            s.box(23.04,23.28,v+du-0.11,v+du+0.11,12.5,12.85,"trim")

    return s


SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 "Eave 6.4 m / total 13.9 m; see README.")

if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate",
                      extras={"held": True, "heldReason": "pending independent judge; see README"}))
