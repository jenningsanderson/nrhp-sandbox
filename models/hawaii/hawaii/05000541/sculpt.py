#!/usr/bin/env python3
"""Waimea Elementary School (Building N) (05000541). Evidence: 1915 plantation-style school, 7 classrooms (hall 157x28 ft, 11 ft walls), south 8-ft porch lanai with 12 chamfered 6x6 posts at 8-ft spacing and 3-ft balustrade, end storage rooms (15 ft W / 12 ft E) with 6/6 windows, corrugated-metal gable E-W with second 4/12 pitch over lanai, 3-ft gable overhangs, semicircular louvered gable vents, north 7 sets of four 6-7x3 ft windows, vertical T&G siding, lava-rock post foundation. Photos viewed (SE front, NW corner, foundation, interior).
Local frame u at 32 deg from east. Sculpt origin = footprint ring
vertex-mean anchor. No arguments; writes candidate.gltf beside itself.
No generator, no photo textures."""
import math, sys
from pathlib import Path

REF = "05000541"; NAME = "Waimea Elementary School (Building N)"
GERS = "daf6944d-26f1-4ca2-a77a-7997edcbdb28"
FOOTPRINTS=[
 {'gersId': 'daf6944d-26f1-4ca2-a77a-7997edcbdb28', 'version': 1, 'outline': [[-155.6701387, 20.0204369], [-155.6700607, 20.0203916], [-155.6699508, 20.0205597], [-155.6697874, 20.0206413], [-155.6698243, 20.0207119], [-155.6700197, 20.0206276], [-155.6701387, 20.0204369]]},
]
ANG = 32; EAVE = 3.9; TOTAL = 6.2
WALL = [0.9, 0.87, 0.78, 1]; ROOF = [0.55, 0.56, 0.54, 1]
ACCENT = [0.18, 0.24, 0.22, 1]; TEXTURE = "vertical-board"
ANCHOR = (-155.6699636, 20.0205615)
WKB = "010300000001000000070000001609b7c6717563c0b221495a3b053440b71a2323717563c0f51c476238053440bbfda83c707563c0961d876643053440bb48fce56e7563c06a728cbf480534401dd25e336f7563c0552305604d053440a06527cd707563c01d65b3d9470534401609b7c6717563c0b221495a3b053440"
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

    # Raised on lava-rock foundation posts (stage-5 judge fix): floor at
    # 0.65 m, open beneath, discrete posts + 2x6 drip apron (below).
    s.walls(-21.0,21.0,-2.6,5.5,0.65,EAVE)       # seven-classroom core
    s.box(-21.0,21.0,-2.6,5.5,0.5,0.65,"trim")   # classroom floor slab
    # 3-ft gable overhangs (0.9 m; also ~32-in north eave per text).
    s.roof_gable(-21.0,21.0,-2.6,5.5,EAVE,TOTAL,axis="u",over=0.9)
    s.walls(-21.0,-16.5,-5.0,-2.6,0.65,3.0)      # west storage room (lanai depth)
    s.walls(17.0,21.0,-5.0,-2.6,0.65,3.0)        # east storage room
    s.box(-21.0,-16.5,-5.0,-2.6,0.5,0.65,"trim")
    s.box(17.0,21.0,-5.0,-2.6,0.5,0.65,"trim")
    s.roof_shed_v(-21.0,21.0,-5.35,-2.6,3.05,3.95,over=0.15)  # second pitch over lanai
    s.box(-16.5,17.0,-5.0,-2.6,0.5,0.65,"trim")  # raised lanai deck

    # Openings / features

    north=((21.0,5.5),(-21.0,5.5)); lanaiwall=((-21.0,-2.6),(21.0,-2.6))
    front=((-21.0,-5.0),(21.0,-5.0))
    for i in range(7):  # seven sets of four north classroom windows
        cu=-18.0+i*6.0
        # Text: four classrooms 7x3 ft windows, three 6x3 ft; which four
        # is not stated, alternating assignment is unverified (README).
        # Sill 2'6 above raised floor = 1.41 m.
        top=3.54 if i%2==0 else 3.24
        for du in (-1.65,-0.55,0.55,1.65):
            s.win(north,(21.0-(cu+du))/42.0,0.9,1.41,top)
        s.win(lanaiwall,(cu+21.0)/42.0,1.05,0.65,2.85,"door")
    s.win(front,0.055,1.0,1.5,2.95); s.win(front,0.955,1.0,1.5,2.95)  # storage 6/6
    for seg in (((21.0,-2.6),(21.0,5.5)),((-21.0,5.5),(-21.0,-2.6))):
        # Truly semicircular vent: arch height = radius, no straight sides.
        s.win(seg,0.5,1.6,4.3,5.1,"arch")

    # Materials / refinement

    for i in range(12):  # 12 chamfered lanai posts, 8-ft rhythm
        s.column(-15.4+i*2.85,-4.85,0.65,3.05,r=0.11,mat="trim")
    # 3-ft balustrade (dense balusters) with entry gaps at the two defined
    # lanai entries: bays between 1st-2nd posts from each end
    # (u=-15.4..-12.55 and u=13.1..15.95), one section from storage rooms.
    s.rail(((-16.5,-4.85),(-15.4,-4.85)),0.65,1.56,n=3)
    s.rail(((-12.55,-4.85),(13.1,-4.85)),0.65,1.56,n=52)
    s.rail(((15.95,-4.85),(17.0,-4.85)),0.65,1.56,n=3)
    # Entry steps up to the raised lanai at both entries.
    s.steps(((-16.5,-5.0),(17.0,-5.0)),0.075,w=2.4,top=0.65,n=3)
    s.steps(((-16.5,-5.0),(17.0,-5.0)),0.925,w=2.4,top=0.65,n=3)
    # Discrete lava-rock foundation posts (dark accent), open beneath;
    # replaces the grounded solid band. Perimeter rows + end rows.
    for i in range(15):
        u=-20.6+i*2.95
        s.box(u-0.24,u+0.24,5.05,5.53,0,0.65,"accent")    # north row
        s.box(u-0.24,u+0.24,-5.24,-4.76,0,0.65,"accent")  # lanai/storage row
    for v in (-1.2,1.45,4.1):
        s.box(-21.24,-20.76,v-0.24,v+0.24,0,0.65,"accent")
        s.box(20.76,21.24,v-0.24,v+0.24,0,0.65,"accent")
    # 2x6 slope drip apron dividing foundation posts from siding, all round.
    s.band(-21.0,21.0,-5.0,5.5,0.5,0.67,mat="trim",off=0.09)
    s.band(-21.0,21.0,-2.6,5.5,3.62,3.9,mat="trim",off=0.05)

    return s


SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 "Eave 3.9 m / total 6.2 m; see README.")

if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate",
                      extras={"held": True, "heldReason": "pending independent judge; see README"}))
