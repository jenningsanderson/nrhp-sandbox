#!/usr/bin/env python3
"""Battery Randolph (84000971). Battery Randolph (1911), now US Army Museum of Hawaii: massive concrete two-story structure, overall concrete 400x100 ft, gun mounts at both ends, original earth berm removed and top partially destroyed in 1975 demolition attempt, converted to museum 1976. Photos viewed: seaward view with structure intact (1961) and aerial Waikiki view. Modelled as documented structure: long low two-story concrete block, stepped end gun platforms, flat top, museum entrances/windows.
Local frame u at -33 deg from east. Sculpt origin = footprint ring
vertex-mean anchor. No arguments; writes candidate.gltf beside itself.
No generator, no photo textures."""
import math, sys
from pathlib import Path

REF = "84000971"; NAME = 'Battery Randolph'
GERS = "c53c6148-0e8e-4fcb-9657-b532136ddc49"
FOOTPRINTS=[
 {'gersId': 'c53c6148-0e8e-4fcb-9657-b532136ddc49', 'version': 1, 'outline': [[-157.8339728, 21.2792234], [-157.8340388, 21.2792262], [-157.834246, 21.2793549], [-157.8342534, 21.2793444], [-157.8343149, 21.2793826], [-157.8344128, 21.2792456], [-157.8343428, 21.2791082], [-157.8341683, 21.2790164], [-157.8341408, 21.2789805], [-157.8338548, 21.2788044], [-157.8337818, 21.2787901], [-157.8336226, 21.2786733], [-157.8333885, 21.2786795], [-157.8333221, 21.2787721], [-157.8332998, 21.2787865], [-157.833264, 21.2787989], [-157.8332562, 21.2788102], [-157.8332645, 21.2788239], [-157.8332782, 21.2788321], [-157.8332678, 21.2788472], [-157.8334581, 21.2789615], [-157.8334932, 21.2789107], [-157.8336423, 21.2790002], [-157.8339089, 21.2791603], [-157.8338835, 21.279197], [-157.8339079, 21.2792116], [-157.8339595, 21.2792426], [-157.8339728, 21.2792234]]},
]
ANG = -33; EAVE = 6.0; TOTAL = 7.2
WALL = [0.78, 0.74, 0.66, 1]; ROOF = [0.72, 0.7, 0.64, 1]  # flat concrete deck, not a roof slab
ACCENT = [0.3, 0.34, 0.36, 1]; TEXTURE = "ashlar"
ANCHOR = (-157.8337683074074, 21.279006825925926)
WKB = "0103000000010000001c0000001db8b9e7afba63c026474b2f7b4735400b332372b0ba63c0b52f455e7b47354034daaa24b2ba63c0347a7fcd8347354075b22f34b2ba63c01c52561d83473540194229b5b2ba63c04b123a9e85473540a4eb7882b3ba63c0498dbfa37c473540e6f4abefb2ba63c0a10b8fa27347354084fbb781b1ba63c0330c699e6d4735404c080c48b1ba63c0c3b81b446b4735409bf342f0aeba63c01cfba3b95f47354000602b57aeba63c0d5f2b9c95e4735409c864d09adba63c0b6c42522574735409a0b5c1eabba63c0cd902a8a5747354017d11b93aaba63c08989bc9b5d4735406d985764aaba63c0f910548d5e473540e59d4319aaba63c029a95d5d5f4735400e06e808aaba63c08dcaf21a604735405f0d501aaaba63c0dad7cb0061473540082f0b37aaba63c033935e8a61473540eab93b21aaba63c0c894b48762473540c34252b0abba63c0d65757056a473540076eeef9abba63c025010fb166473540fee19d32adba63c0d4939e8e6c473540fdaab761afba63c070d7a60c774735409225732cafba63c02d2460747947354009cc9e5fafba63c0f1a952697a4735400856d5cbafba63c067a66a717c4735401db8b9e7afba63c026474b2f7b473540"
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
    # stage 1 massing
    s.walls(-58.0,50.0,-20.0,6.0,0,EAVE)
    # Flat-topped concrete deck (segmented, no sloped slab) + parapet ring.
    for i in range(9):
        a=-58.0+12.0*i; s.box(a,a+12.0,-20.0,6.0,EAVE,6.22,"roof")
    s.box(-58.0,50.0,-20.35,-19.65,6.22,6.95,"trim")   # seaward parapet
    s.box(-58.0,50.0,5.65,6.35,6.22,6.95,"trim")       # rear parapet
    s.box(-58.35,-57.65,-20.0,6.0,6.22,6.95,"trim")
    s.box(49.65,50.35,-20.0,6.0,6.22,6.95,"trim")
    s.walls(-70.0,-58.0,-14.0,4.0,0,4.6)   # stepped end terraces
    s.box(-70.0,-58.0,-14.0,4.0,4.6,4.85,"roof")
    s.walls(50.0,56.0,-9.0,10.0,0,4.6)
    s.box(50.0,56.0,-9.0,10.0,4.6,4.85,"roof")
    s.box(-58.0,50.0,6.0,12.5,0,1.8,"wall")  # rear terraces, concrete
    s.box(-58.0,50.0,6.0,9.5,0,3.2,"roof")
    # stage 2 openings/features
    front=((-58.0,-20.0),(50.0,-20.0)); rear=((50.0,6.0),(-58.0,6.0))
    for t in (0.12,0.24,0.36,0.64,0.76,0.88):
        s.win(front,t,2.4,1.0,2.8); s.win(front,t,2.4,3.9,5.5)
        s.win(rear,t,2.0,3.9,5.5)
    s.win(front,0.5,4.2,0.1,3.4,"door")
    for u in (-51.0,43.0):  # gun platforms at BOTH ends, stepped, at scale
        s.cyl(u,-7.0,8.0,6.22,6.5,mat="trim",seg=24)
        s.cyl(u,-7.0,6.2,6.5,6.78,mat="roof",seg=24)
        s.cyl(u,-7.0,4.4,6.78,7.0,mat="trim",seg=24)
        s.cyl(u,-7.0,1.7,7.0,7.2,mat="accent",seg=16)  # gun pedestal
    s.steps(((-58.0,-20.0),(50.0,-20.0)),0.5,w=7.0,top=0.5,n=3)
    # stage 3 materials/refinement
    s.band(-58.0,50.0,-20.0,6.0,3.15,3.45,mat="trim",off=0.1)
    s.band(-58.0,50.0,-20.0,6.0,5.75,EAVE,mat="trim",off=0.1)
    for u in range(-54,50,9):
        s.box(u-0.3,u+0.3,-20.25,-19.7,0,EAVE,"trim")
    return s


SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 "Eave 6.0 m / total 7.2 m; see README.")

if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate",
                      extras={"held": True, "heldReason": "stage-5 fix, re-judge pending; see README"}))
