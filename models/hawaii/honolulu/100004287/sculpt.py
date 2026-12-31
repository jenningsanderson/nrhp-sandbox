#!/usr/bin/env python3
"""Dearborn Chemical Company Warehouse (100004287). Evidence: Single-story concrete warehouse 54x190ft, 3 bays wide ends, 12 bays long sides, pilasters each bay, pedimented gable ends with parapet/chevron + 1928 bas-relief, industrial steel 30-pane windows, centre entry bays with transoms, corrugated metal gable roof; 1965 flat-roof addition 12x186x12ft on Ward Ave (NW) side with display windows. Photos 1-2 exterior viewed.
Local frame u at 38 deg from east. Sculpt origin = footprint ring
vertex-mean anchor. No arguments; writes candidate.gltf beside itself.
No generator, no photo textures."""
import math, sys
from pathlib import Path

REF = '100004287'; NAME = 'Dearborn Chemical Company Warehouse'
GERS = '8a0a4913-12d4-485c-8a45-41bc2c1cdd9e'
FOOTPRINTS=[
 {'gersId': '8a0a4913-12d4-485c-8a45-41bc2c1cdd9e', 'version': 2, 'outline': [[-157.8535007, 21.2978142], [-157.8533934, 21.2976843], [-157.8531777, 21.2978389], [-157.8529606, 21.2979944], [-157.8530679, 21.2981243], [-157.8535007, 21.2978142]]},
]
ANG = 38; EAVE = 6.2; TOTAL = 9.6
WALL = [0.85, 0.82, 0.75, 1]; ROOF = [0.6, 0.62, 0.6, 1]
ACCENT = [0.35, 0.38, 0.4, 1]; TEXTURE = 'concrete'
ANCHOR = (-157.85326683333332, 21.297878383333334)
WKB = '010300000001000000060000009f33b3e04fbb63c0cf48298d3d4c3540e9f3acff4ebb63c05c08cd09354c3540a6e5513b4dbb63c003fa8e2b3f4c3540d93807744bbb63c022646a5c494c35408f780d554cbb63c095a4c6df514c35409f33b3e04fbb63c0cf48298d3d4c3540'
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

    s.walls(-23.5,33,-9.2,5.5,0,6.2)  # original warehouse
    s.roof_gable(-23.5,33,-9.2,5.5,6.2,9.6,axis="u",over=0.35)
    s.box(-23.5,33,5.5,9.2,0,3.7,"wall")  # 1965 Ward Ave addition

    for i in range(12):  # 12 side bays, industrial windows SE wall
        t=(i+0.5)/12; s.win(((-23.5,-9.2),(33,-9.2)),t,3.2,1.6,5.2)
    for i in range(11):  # addition display windows NW
        t=(i+0.5)/11; s.win(((33,9.2),(-23.5,9.2)),t,3.6,0.6,3.2)
    for end in (((-23.5,-9.2),(-23.5,5.5)),((33,5.5),(33,-9.2))):  # gable ends: centre entry + side windows
        s.win(end,0.5,3.4,0.1,3.6,"door"); s.win(end,0.5,3.4,4.0,5.4)
        s.win(end,0.16,3.4,1.6,5.2); s.win(end,0.84,3.4,1.6,5.2)
        s.win(end,0.5,1.8,7.2,8.2)  # pediment louver vent

    for i in range(13):  # side pilasters demarcating bays
        u=-23.5+56.5*i/12; s.box(u-0.25,u+0.25,-9.45,-9.05,0,6.2,"trim")
    for v in (-9.2,-4.3,0.6,5.5):  # end pilasters / corner columns
        s.box(-23.75,-23.35,v-0.25,v+0.25,0,6.2,"trim"); s.box(32.8,33.2,v-0.25,v+0.25,0,6.2,"trim")
    s.band(-23.5,33,-9.2,5.5,5.9,6.2,mat="trim",off=0.08)  # cornice/top plate
    s.box(-23.5,33,8.9,9.45,3.45,3.85,"trim")  # addition cantilever fascia
    s.box(-23.8,-23.45,-2.6,-1.1,6.4,7.0,"accent")  # 1928 chevron plaque, SW pediment

    return s


SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 "Eave 6.2 m / total 9.6 m; see README.")

if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate",
                      extras={"held": True, "heldReason": "pending independent judge; see README"}))
