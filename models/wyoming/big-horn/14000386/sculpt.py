#!/usr/bin/env python3
"""Evidence: nomination Section 7 read (Photos PDF not digitized; photo
captions in text). 1922 wood-frame temporary church/hall, painted beveled
siding, main hall 34x54 ft, ridge E-W, medium-pitch asphalt-shingle gable,
exposed rafter tails, 12 ft plate; east gable facade to 5th St: centred
entry (3 steps, wood single-light door) flanked by 1/1 sash, wood-shingle
gable over ogee trim, three-pane gable window, flag pole; south elevation
five 1/1 sash; north three; west gable single window; 27x13 ft annex on
north wall at west end, lower plate, similar pitch, paired sash west,
entry + sash east. Match: matches-file NRHP point ~270 m S of building;
named Overture footprint 'American Legion Hall, Post 32' 1de664f0 at
published coords accepted. u east, v north.
No arguments; writes candidate.gltf beside itself. No generator, no photo textures."""
FOOTPRINTS=[
 {'gersId': '1de664f0-8c12-409d-a027-652f5e4e14d6', 'version': 2, 'outline': [[-108.0541757, 44.4906508], [-108.0542599, 44.4906505], [-108.0542588, 44.4904743], [-108.0540619, 44.4904749], [-108.0540626, 44.4905824], [-108.0541753, 44.490582], [-108.0541757, 44.4906508]]},
]
import math, sys
from pathlib import Path

REF = "14000386"; NAME = "American Legion Hall, Post 32"
GERS = "1de664f0-8c12-409d-a027-652f5e4e14d6"
ANG = 0; EAVE = 3.7; TOTAL = 6.6
WALL = [0.72, 0.68, 0.6, 1]; ROOF = [0.38, 0.34, 0.3, 1]
ACCENT = [0.15, 0.17, 0.19, 1]; TEXTURE = "wood"
ANCHOR = (-108.0541657, 44.49056915)
WKB = "010300000001000000070000003aef5a9d77035bc0cce039a5cd3e4640fefe83fe78035bc00ea2b5a2cd3e46404be1e6f978035bc0a603a3dcc73e46406a1d0bc075035bc02381abe1c73e4640f3bbfac275035bc021ff7167cb3e46401070ad9b77035bc0ce001764cb3e46403aef5a9d77035bc0cce039a5cd3e4640"
HERE = Path(__file__).resolve().parent
ROOT = next(q for q in HERE.parents if (q / "pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(ROOT / "pipeline")); sys.path.insert(0, str(ROOT / "pipeline" / "manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization, P
from manual_lib import Builder
PANEL=[True,2.4]
install_panelization(Builder,PANEL)

PTS = footprint_from_wkb(WKB, *ANCHOR)
T, _th = uv_transform(ANG)

def build():
    s = UVSculptor(PTS, T, _th, gable_panel_step=2.4)

    # main hall: east gable end to 5th St, ridge E-W
    s.walls(-7.4, 8.2, -10.5, 1.5, 0, EAVE)
    s.roof_gable(-7.4, 8.2, -10.5, 1.5, EAVE, TOTAL, axis="u", over=0.4)
    # annex on north wall at west end, lower plate
    s.walls(-7.4, -0.8, 1.5, 9.0, 0, 3.1)
    s.roof_gable(-7.4, -0.8, 1.5, 9.0, 3.1, 5.0, axis="v", over=0.35)

    east=((8.2,-10.5),(8.2,1.5))        # 5th St facade
    s.win(east,0.5,1.05,0.35,2.75,"door")
    s.win(east,0.22,1.0,1.2,2.9); s.win(east,0.78,1.0,1.2,2.9)
    s.win(east,0.5,0.9,4.6,5.5)         # three-pane gable window
    s.steps(east,0.5,w=2.0,top=0.35,n=3)
    south=((8.2,-10.5),(-7.4,-10.5))
    for t in (0.14,0.32,0.5,0.68,0.86): # five south sash
        s.win(south,t,1.0,1.2,2.9)
    north=((0.0,1.5),(8.2,1.5))
    for t in (0.2,0.5,0.8):             # three north sash (east of annex)
        s.win(north,t,1.0,1.2,2.9)
    s.win(((-7.4,1.5),(-7.4,-10.5)),0.5,0.9,4.4,5.3)   # west gable window
    # annex: paired sash west, entry+sash east
    s.win(((-7.4,9.0),(-7.4,1.5)),0.35,1.0,1.1,2.6)
    s.win(((-7.4,9.0),(-7.4,1.5)),0.68,1.0,1.1,2.6)
    s.win(((-0.8,1.5),(-0.8,9.0)),0.35,1.0,0,2.5,"door")
    s.win(((-0.8,1.5),(-0.8,9.0)),0.75,1.0,1.1,2.6)
    s.cyl(8.45,-4.5,0.035,3.2,6.2,mat="trim")   # flag pole on facade

    # beveled siding courses + ogee trim under east shingle gable
    for i in range(8):
        h=0.45+i*0.42
        s.seg((8.2,-10.5),(-7.4,-10.5),h,h+0.06,"trim",0.03)
        s.seg((8.2,-10.5),(8.2,1.5),h,h+0.06,"trim",0.03)
    s.seg((8.2,-10.5),(8.2,1.5),EAVE-0.12,EAVE+0.08,"trim",0.10)  # ogee molding
    s.brackets(((8.2,-10.5),(-7.4,-10.5)),EAVE+0.05,n=14)        # rafter tails S
    s.brackets(((-7.4,1.5),(8.2,1.5)),EAVE+0.05,n=14)            # rafter tails N
    s.band(-7.4,8.2,-10.5,1.5,0,0.35,"trim",0.05)                # concrete foundation
    return s

SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 "12 ft (3.66 m) floor-to-plate per Section 7; medium-pitch gable ridge ~6.6 m (Overture height 5.38 m is between eave/ridge).")

if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate", stage=3, texture_from_stage=3, wall_color_from_stage=3,
                      extras={"stage": 3, "status": "pending-judge",
                              "heldReason": "pending-judge stage 3; match decision + gaps in README; anchor unverified"}))
