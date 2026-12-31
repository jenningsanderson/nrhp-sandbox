#!/usr/bin/env python3
"""Hardy House (84002640). Evidence read/seen: nomination Section 7 + Photos p.1.
1897 T-shaped house: 2-story section at head of tee, single-story wing, gabled roof over 2nd-story bedrooms, double-pitched over living room, pent roof rear utility/kitchen/dining, side bay window shingle roof, louvered gable vent; 50ft x ~7ft veranda length of facade, 7 chamfered columns gingerbread brackets, continues 15ft around corner; 24ft upper veranda 4 columns; pedimented windows/doors dark-green louvered shutters; red brick chimney. Photo 1 front from west: white house, 2-story gable left with upper veranda X-rail, 1-story corrugated-roof wing right, lower veranda full width. Match: nearest d094e916 19.6m rectangle 14.7x14.0m (50ft=15.2m facade), Overture height 5.04m; accepted. u NE along facade, veranda v- side.
Sculpt origin = footprint ring vertex-mean anchor. No arguments; writes
candidate.gltf beside itself. No generator, no photo textures."""
import math, sys
from pathlib import Path

REF = "84002640"; NAME = "Hardy House"
GERS = "d094e916-b818-4c9a-a503-e4fdce3c1a03"
FOOTPRINTS = [{'gersId': 'd094e916-b818-4c9a-a503-e4fdce3c1a03', 'version': 4, 'outline': [[-156.320881, 20.848864], [-156.320767, 20.848796], [-156.320691, 20.848906], [-156.320805, 20.848974], [-156.320881, 20.848864]]}]
ANG = 57.0; EAVE = 6.2; TOTAL = 8.8
WALL = [0.88, 0.86, 0.8, 1]; ROOF = [0.52, 0.57, 0.52, 1]  # grey-green corrugated; also muted shutter tone
ACCENT = [0.55, 0.26, 0.18, 1]; TEXTURE = "clapboard"  # red brick (chimney)
ANCHOR = (-156.320786, 20.848885)
WKB = "010300000001000000050000000d1d3ba8448a63c072c0ae264fd934405ad427b9438a63c0c2f9d4b14ad93440e4a3c519438a63c0d06053e751d9344096ecd808448a63c080272d5c56d934400d1d3ba8448a63c072c0ae264fd93440"
FOOTPRINTS=[
 {'gersId': 'd094e916-b818-4c9a-a503-e4fdce3c1a03', 'version': 4, 'outline': [[-156.320881, 20.848864], [-156.320767, 20.848796], [-156.320691, 20.848906], [-156.320805, 20.848974], [-156.320881, 20.848864]]},
]
HERE = Path(__file__).resolve().parent
ROOT = next(q for q in HERE.parents if (q / "pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(ROOT / "pipeline")); sys.path.insert(0, str(ROOT / "pipeline" / "manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model

PTS = footprint_from_wkb(WKB, *ANCHOR)
T, _th = uv_transform(ANG)


def build():
    s = UVSculptor(PTS, T, _th)

    # Massing: T plan - two-story head (u-) + one-story wing (u+), front veranda envelope
    s.walls(-7.3,-0.4,-4.2,6.6,0,EAVE,sides="NESW")
    s.walls(-0.4,7.3,-4.2,3.4,0,3.35,sides="NESW")
    s.box(-7.5,7.5,-6.9,-4.2,0,0.3,"trim")                # lower veranda deck (50ft facade)
    s.box(-7.5,-0.2,-6.9,-4.2,3.25,3.45,"trim")           # upper veranda floor (24ft)
    s.roof_gable(-7.3,-0.4,-4.2,6.6,EAVE,TOTAL,axis="v",over=0.45,gable="wall")
    s.roof_gable(-0.4,7.3,-4.2,3.4,3.35,5.55,axis="u",over=0.45,gable="wall")
    s.roof_shed_v(-0.4,7.3,3.4,6.2,3.2,2.55,over=0.25)    # pent roof rear utility
    s.walls(-0.4,7.3,3.4,6.2,0,2.55,sides="NEW")
    # === stage 2: openings/features ===
    for u in (-7.2,-4.9,-2.6,-0.3,2.0,4.3,6.6,7.3):       # seven+ chamfered columns
        s.column(u,-6.65,0.3,3.25,0.11,"trim")
    for u in (-7.2,-4.9,-2.6,-0.3):
        s.column(u,-6.65,3.45,6.05,0.11,"trim")
    s.rail(((-7.3,-6.65),(7.3,-6.65)),0.3,1.2,n=20)
    s.rail(((-7.3,-6.65),(-0.3,-6.65)),3.45,4.35,n=10)
    front=((-7.3,-4.2),(7.3,-4.2))
    for t in (0.10,0.30,0.55,0.72,0.90):
        s.win(front,t,1.15,0.75,2.85,mat="trim")
    s.win(front,0.42,1.25,0.3,2.9,"door")
    head_front=((-7.3,-4.2),(-0.4,-4.2))
    for t in (0.28,0.72): s.win(head_front,t,1.15,3.95,6.0,mat="trim")
    s.win(head_front,0.5,1.15,3.45,5.95,"door")
    back=((7.3,6.2),(-7.3,6.2))
    for t in (0.2,0.5,0.8): s.win(back,t,1.1,0.9,2.7,mat="trim")
    s.box(7.3,8.05,-1.6,0.6,0.35,2.75,"wall")             # side bay window
    s.roof_hip(7.25,8.1,-1.7,0.7,2.75,3.45,0.35,over=0.15)
    s.win(((8.05,-1.6),(8.05,0.6)),0.5,1.5,0.8,2.6,mat="trim")
    # === stage 3: materials/refinement ===
    for u in (-5.85,-3.4,0.75,3.35,5.85,7.15):            # narrow louvered shutters, clear of glazing
        for sgn in (-1,1):
            s.box(u+sgn*0.74-0.17,u+sgn*0.74+0.17,-4.36,-4.24,0.85,2.75,"roof")
        s.box(u-0.72,u+0.72,-4.38,-4.22,2.85,3.02,"trim")  # pediment cap
    for u in (-5.35,-1.85):
        for sgn in (-1,1):
            s.box(u+sgn*0.74-0.17,u+sgn*0.74+0.17,-4.36,-4.24,4.05,5.9,"roof")
        s.box(u-0.72,u+0.72,-4.38,-4.22,6.0,6.17,"trim")   # pediment cap
    s.win(((-5.2,-4.35),(-2.5,-4.35)),0.5,0.55,6.85,7.6,mat="trim")  # louvered gable vent
    s.chimney(1.8,1.2,4.6,7.3,w=0.75,mat="accent")        # red brick chimney
    for u in (-6.05,-3.75,-1.45,0.85,3.15,5.45):          # gingerbread brackets
        s.box(u-0.32,u+0.32,-6.85,-6.45,2.8,3.25,"trim")
    s.band(-7.3,7.3,-4.2,3.4,2.95,3.2,mat="trim",off=0.05)
    return s


SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 "Eave 6.2 m / total 8.8 m from nomination dimensions + Photo p.1 proportion.")

if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate",
                      extras={"held": True, "heldReason": 'footprint rectangle vs T-plan approximated inside envelope; upper veranda corner return/bathroom closure simplified'}))
