#!/usr/bin/env python3
"""Maui Jinsha Mission (78001028). Evidence read/seen: nomination Section 7 + Photos p.1.
Shinto temple 1915-16, moved 1953: main hall approx 60x30 ft, smaller shrine 10x15 ft at rear/east end elevated ~10 ft, hip roof with ventilated gables (shikoro-irimoya), shingle, ornamental ridgepole, open verandah across front, elaborate entrance steps, all wood natural finish, shoji doors/windows, carved lintels/brackets/bargeboard, shrine gable roof with katsuogi-chigi. Photo 1 torii+front looking east; Photo 2/3 side: raised floor, deep eaves, lattice gable vent, shoji; shrine photo: curved roof, crossed chigi, verandah rail. Match: nearest 783f26af (11.3m, irregular hexagon 25.2x14.5m, merged-looking) and fe7550d1 (1192m2 merged) rejected; reassigned 99c87352 clean rectangle 21.6x14.2m = hall+shrine+verandah envelope, 13.4m from point. u along long axis NW, verandah SW long side.
Sculpt origin = footprint ring vertex-mean anchor. No arguments; writes
candidate.gltf beside itself. No generator, no photo textures."""
import math, sys
from pathlib import Path

REF = "78001028"; NAME = "Maui Jinsha Mission"
GERS = "99c87352-50aa-4de8-b9c6-0e36e52569c1"
FOOTPRINTS = [{'gersId': '99c87352-50aa-4de8-b9c6-0e36e52569c1', 'version': 1, 'outline': [[-156.4851959, 20.9048031], [-156.4853126, 20.9049636], [-156.4854259, 20.9048917], [-156.4853092, 20.9047311], [-156.4851959, 20.9048031]]}]
ANG = 124.6; EAVE = 3.6; TOTAL = 6.7
WALL = [0.52, 0.44, 0.35, 1]; ROOF = [0.19, 0.16, 0.13, 1]  # wall texture x factor below = dark natural wood [0.27,0.19,0.12]; dark shingle
ACCENT = [0.85, 0.8, 0.68, 1]; TEXTURE = "clapboard"
ANCHOR = (-156.4853109, 20.904847375)
WKB = "01030000000100000005000000e8548db9868f63c0c5d10b2da1e73440c62a4aae878f63c00712cab1abe7344034a4e59b888f63c0feeb81fba6e7344055ce28a7878f63c0922c16759ce73440e8548db9868f63c0c5d10b2da1e73440"
FOOTPRINTS=[
 {'gersId': '99c87352-50aa-4de8-b9c6-0e36e52569c1', 'version': 1, 'outline': [[-156.4851959, 20.9048031], [-156.4853126, 20.9049636], [-156.4854259, 20.9048917], [-156.4853092, 20.9047311], [-156.4851959, 20.9048031]]},
]
HERE = Path(__file__).resolve().parent
ROOT = next(q for q in HERE.parents if (q / "pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(ROOT / "pipeline")); sys.path.insert(0, str(ROOT / "pipeline" / "manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model

PTS = footprint_from_wkb(WKB, *ANCHOR)
T, _th = uv_transform(ANG)


def build():
    s = UVSculptor(PTS, T, _th)

    # Massing: raised main hall (60x30ft) + front verandah envelope + elevated rear shrine
    s.box(-9.5, 9.5, -6.2, 4.2, 0, 0.85, "wall")          # scored-siding foundation plinth
    s.walls(-9.0, 4.6, -3.4, 3.8, 0.85, EAVE, sides="NESW")
    s.box(-9.6, 5.2, -6.4, -3.4, 0.75, 0.95, "trim")      # verandah deck
    s.walls(4.8, 9.1, -2.0, 2.0, 0.85, 2.3, sides="NESW") # shrine ascending platform
    s.walls(5.2, 8.8, -1.65, 1.65, 2.3, 4.25, sides="NESW")  # elevated shrine body, lower than hall
    s.roof_hip(-9.4, 5.0, -6.6, 4.2, EAVE, 6.1, 3.2, over=0.55)  # broad hip, deep eaves
    s.roof_gable(-4.5, 1.5, -2.6, 2.6, 5.35, 6.7, axis="u", over=0.35, gable="accent")  # raised ventilated gable
    s.roof_gable(5.0, 9.0, -2.05, 2.05, 4.25, 5.85, axis="u", over=0.45, gable="wall")  # shrine gable, below hall ridge
    # === stage 2: openings/features ===
    for u in (-9.2,-6.4,-3.6,-0.8,2.0,4.8):               # verandah posts
        s.column(u, -6.1, 0.95, EAVE, 0.13, "wall")
    s.rail(((-9.2,-6.1),(4.8,-6.1)), 0.95, 1.85, n=16)
    front=((-9.0,-3.4),(4.6,-3.4))
    for t in (0.14,0.34,0.54,0.74,0.90):                  # shoji doors/windows
        s.win(front,t,1.7,1.0,3.15)
    s.steps(front,0.54,w=2.6,top=0.95,n=4)                # elaborate entrance steps
    back=((4.6,3.8),(-9.0,3.8))
    for t in (0.2,0.5,0.8): s.win(back,t,1.4,1.3,3.0)
    west=((-9.0,3.8),(-9.0,-3.4))
    for t in (0.3,0.65): s.win(west,t,1.2,1.4,2.9)
    shrine_front=((5.2,-1.65),(8.8,-1.65))
    s.win(shrine_front,0.5,1.2,2.65,4.05)                 # shrine lattice/shoji
    s.rail(((5.2,-2.0),(8.8,-2.0)),2.3,3.1,n=6)           # narrow shrine verandah
    for u in (5.3,7.0,8.7): s.column(u,-2.0,2.3,4.15,0.09,"wall")
    # === stage 3: materials/refinement ===
    for u in (5.9,6.7,7.5,8.2):                          # katsuogi ridge logs, small
        s.box(u-0.25,u+0.25,-0.11,0.11,5.83,6.01,"wall")
    for sgn in (-1,1):                                    # chigi: explicitly shorter crossed boards
        for u in (5.15,8.85):
            s.box(u-0.06,u+0.06,sgn*0.32-0.06,sgn*0.32+0.06,5.55,6.18,"wall")
    s.box(-9.8,5.4,-6.85,-6.55,EAVE-0.28,EAVE-0.02,"wall")  # carved eave beam hint
    s.band(-9.0,4.6,-3.4,3.8,3.18,3.42,mat="wall",off=0.06) # dark carved lintel band
    s.box(-1.85,-1.15,-2.72,-2.56,5.55,6.25,"wall")      # dark lattice gable vent panel
    return s


SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 "Eave 3.6 m / total 6.7 m (hall ventilated-gable ridge; shrine ridge 5.85 m) from nomination dimensions + Photo p.1 proportion.")

if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate", stage=5, wall_color_from_stage=5,
                      extras={"held": True, "heldReason": 'reassigned from nearest irregular/merged footprint by rectangle size convergence; compass axis differs from nomination east/south wording (moved building); torii/site shrines not modelled'}))
