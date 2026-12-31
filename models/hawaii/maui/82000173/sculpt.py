#!/usr/bin/env python3
"""Wo Hing Society Building (82000173). Evidence read/seen: nomination Section 7 + Photos p.1.
Two-story wooden society building c.1909, 848 Front St Lahaina, 3-sided verandah both floors, gable roof corrugated iron. Photo 1 front from west: symmetrical 3-bay front, central double doors both floors flanked by windows and vertical sign panels, patterned balustrade, central roof dormer/gablet with three windows, entrance gate with characters, picket fence. Match: only nearby candidate b641f94c 33.3m, narrow rectangle 15.1x5.7m area 85.8m2 - far shallower than historic building in photo; other candidates 149m+ are other Front St buildings, rejected. Lahaina Aug 2023 fire: Wo Hing building reported destroyed in fire area; this 2026 Overture footprint may be remnant/replacement/partial outline, NOT verified as historic fabric. Model historic form compressed into footprint, held. u along front NW, verandah SW side.
Sculpt origin = footprint ring vertex-mean anchor. No arguments; writes
candidate.gltf beside itself. No generator, no photo textures."""
import math, sys
from pathlib import Path

REF = "82000173"; NAME = "Wo Hing Society Building"
GERS = "b641f94c-d78a-4b34-8ea0-c70b945405b8"
FOOTPRINTS = [{'gersId': 'b641f94c-d78a-4b34-8ea0-c70b945405b8', 'version': 4, 'outline': [[-156.680185, 20.877645], [-156.680234, 20.877622], [-156.680168, 20.877501], [-156.680119, 20.877524], [-156.680185, 20.877645]]}]
ANG = 117.2; EAVE = 6.6; TOTAL = 9.05
WALL = [0.78, 0.74, 0.66, 1]; ROOF = [0.58, 0.57, 0.54, 1]
ACCENT = [0.5, 0.16, 0.13, 1]; TEXTURE = "clapboard"
ANCHOR = (-156.68017650000002, 20.877572999999998)
WKB = "010300000001000000050000005a475513c49563c0787fbc57ade0344013f4177ac49563c00740dcd5abe034402579aeefc39563c01135d1e7a3e034406ccceb88c39563c08274b169a5e034405a475513c49563c0787fbc57ade03440"
FOOTPRINTS=[
 {'gersId': 'b641f94c-d78a-4b34-8ea0-c70b945405b8', 'version': 4, 'outline': [[-156.680185, 20.877645], [-156.680234, 20.877622], [-156.680168, 20.877501], [-156.680119, 20.877524], [-156.680185, 20.877645]]},
]
HERE = Path(__file__).resolve().parent
ROOT = next(q for q in HERE.parents if (q / "pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(ROOT / "pipeline")); sys.path.insert(0, str(ROOT / "pipeline" / "manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model

PTS = footprint_from_wkb(WKB, *ANCHOR)
T, _th = uv_transform(ANG)


def build():
    s = UVSculptor(PTS, T, _th)

    # Massing: two-story block compressed into narrow surviving footprint, verandah front
    s.walls(-7.3,7.3,-0.4,2.8,0,EAVE,sides="NESW")
    s.box(-7.5,7.5,-2.85,-0.4,3.2,3.4,"trim")
    s.box(-7.5,7.5,-2.85,-0.4,0,0.22,"trim")
    s.roof_gable(-7.5,7.5,-2.85,2.8,EAVE,TOTAL,axis="u",over=0.45,gable="wall")  # gable roof per Section 7, not hip
    # === stage 2: openings/features ===
    for u in (-7.3,-4.9,-2.45,0,2.45,4.9,7.3):
        s.column(u,-2.65,0.22,3.2,0.11,"trim"); s.column(u,-2.65,3.4,EAVE,0.11,"trim")
    s.rail(((-7.3,-2.65),(7.3,-2.65)),3.4,4.35,n=20)
    s.rail(((-7.3,-2.65),(7.3,-2.65)),0.22,1.15,n=20)
    for u in (-7.3,7.3):                                  # 3-sided verandah returns, both floors
        s.rail(((u,-2.65),(u,-0.4)),3.4,4.35,n=3); s.rail(((u,-2.65),(u,-0.4)),0.22,1.15,n=3)
    front=((-7.3,-0.4),(7.3,-0.4))
    for t in (0.18,0.82):
        s.win(front,t,1.25,0.6,2.9,mat="trim"); s.win(front,t,1.25,3.9,6.2,mat="trim")
    s.win(front,0.5,1.6,0.22,2.95,"door"); s.win(front,0.5,1.6,3.4,6.2,"door")
    back=((7.3,2.8),(-7.3,2.8))
    for t in (0.2,0.5,0.8):
        s.win(back,t,1.1,0.9,2.8,mat="trim"); s.win(back,t,1.1,4.1,6.1,mat="trim")
    # === stage 3: materials/refinement ===
    s.walls(-1.5,1.5,-2.0,0.0,7.25,8.2,sides="EWS")       # central dormer/gablet breaking front gable slope
    s.roof_gable(-1.5,1.5,-2.0,0.0,8.2,9.0,axis="v",over=0.12,gable="wall")
    for du in (-0.85,0,0.85):                             # dormer three windows, pale
        s.box(du-0.26,du+0.26,-2.12,-1.96,7.5,8.05,"trim")
    for u in (-1.45,1.45):                                # vertical sign panels by doors
        s.box(u-0.18,u+0.18,-0.56,-0.38,0.5,6.25,"accent")
    s.band(-7.3,7.3,-2.85,2.8,6.28,6.58,mat="trim",off=0.07)
    s.box(-2.2,2.2,-0.58,-0.36,6.62,7.0,"accent")         # horizontal sign band over upper doors
    return s


SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 "Eave 6.6 m / total 9.05 m from nomination dimensions + Photo p.1 proportion.")

if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate",
                      extras={"held": True, "heldReason": 'DESTROYED/UNCERTAIN: Lahaina 2023 fire; footprint narrow 15.1x5.7m, not verified historic building, depth compressed; gate/fence not modelled'}))
