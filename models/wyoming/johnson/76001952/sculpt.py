#!/usr/bin/env python3
"""Methodist Episcopal Church, Fort and N. Adams Sts., Buffalo (76001952).
Evidence: Section 7 + Photo 1 (south front). 1898 frame church, main
room 22x36 ft, lecture room 14x12 ft, 40 ft bell tower, stained glass
1916, lengthened 16 ft to north after 1923 fire, choir room later.
Photo: white clapboard, corner tower with shingled spire skirt, open
belfry and steep shingled spire, pointed-arch double door, east cross-
gable wing with triangular gable window + two pointed stained windows,
west nave/lecture gable behind tower.
Match: named candidate b1047798 'Methodist Episcopal Church' v1 (exact
name, 4.4 m, score 60.6) accepted over unnamed point-in-footprint
e0879ec3 (15.1x12.5 m rect NE, likely later wing/duplicate source) by
name + south-frontage convergence; footprintProblem: 430.8 m2 outline
merges later hall/additions, historic church modelled in south portion,
split estimated, anchor unverified. u east, v north (front v=-11.8).
Origin = footprint ring vertex-mean. No arguments; candidate.gltf."""
FOOTPRINTS=[
 {'gersId': 'b1047798-37fa-4112-8f5f-454eb9e17d87', 'version': 1, 'outline': [[-106.7007274, 44.3483866], [-106.7007235, 44.3485175], [-106.7009133, 44.3485203], [-106.7009118, 44.3485711], [-106.7010427, 44.3485731], [-106.701048, 44.3483914], [-106.7007274, 44.3483866]]},
]
import math, sys
from pathlib import Path
REF = "76001952"; NAME = 'Methodist Episcopal Church'
GERS = "b1047798-37fa-4112-8f5f-454eb9e17d87"
ANG = 0; EAVE = 3.7; TOTAL = 12.2
WALL = [0.89, 0.87, 0.81, 1]; ROOF = [0.33, 0.31, 0.31, 1]; ACCENT = [0.24, 0.36, 0.47, 1]; TEXTURE = "clapboard"
ANCHOR = (-106.70089445, 44.34849333333333)
WKB = "01030000000100000007000000509abcb7d8ac5ac0acae9eee972c4640790261a7d8ac5ac0b64ab0389c2c4640363575c3dbac5ac0fd3e2d509c2c46405a982abddbac5ac0566a51fa9d2c46405f6633e2ddac5ac0f761180b9e2c4640473b6ef8ddac5ac0949ae216982c4640509abcb7d8ac5ac0acae9eee972c4640"
HERE = Path(__file__).resolve().parent
ROOT = next(q for q in HERE.parents if (q / "pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(ROOT / "pipeline")); sys.path.insert(0, str(ROOT / "pipeline" / "manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization, P
from manual_lib import Builder
install_panelization(Builder, [True, 2.4])
PTS = footprint_from_wkb(WKB, *ANCHOR)
T, _th = uv_transform(ANG)

def build():
    s = UVSculptor(PTS, T, _th, gable_panel_step=2.4)
    s.B.c = s.T(0, 0)

    # Stage 1 massing.
    s.walls(5.0, 12.6, -11.8, 2.7, 0, 3.7)               # main room, lengthened north
    s.roof_gable(5.0, 12.6, -11.8, 2.7, 3.7, 6.4, axis="v", over=0.35)  # south cross-gable
    s.walls(-11.5, 1.5, -11.0, -3.5, 0, 3.7)             # west lecture/nave wing
    s.roof_gable(-11.5, 1.5, -11.0, -3.5, 3.7, 6.0, axis="u", over=0.35)
    s.walls(-11.5, 5.0, -3.5, 2.7, 0, 2.85)              # later hall, subordinated (stage 5)
    s.roof_shed_v(-11.5, 5.0, -3.5, 2.7, 2.85, 3.45, over=0.25)
    # 40 ft tower rebuilt in stacked order (stage 5): narrow shaft, flared
    # shingled skirt, OPEN belfry with bell void, steep spire, finial.
    s.walls(2.0, 4.6, -11.8, -9.2, 0, 6.2)               # corner bell tower shaft
    s.band(2.0, 4.6, -11.8, -9.2, 5.85, 6.2, mat="trim", off=0.12)  # tower cornice
    s.pyramid(3.3, -10.5, 1.78, 1.78, 6.2, 7.65, mat="roof")   # flared shingled skirt
    s.box(2.55, 4.05, -11.25, -9.75, 7.65, 9.3, "roof")        # dark belfry void
    for cu in (2.45, 4.15):
        for cv in (-11.35, -9.65):
            s.column(cu, cv, 7.65, 9.3, r=0.1, mat="trim")      # belfry corner posts
    s.cone(3.3, -10.5, 0.4, 8.0, 8.85, mat="trim", seg=12)      # bell
    s.box(2.3, 4.3, -11.5, -9.5, 9.3, 9.52, "trim")            # belfry cornice
    s.pyramid(3.3, -10.5, 1.18, 1.18, 9.52, 12.0, mat="roof")  # steep shingled spire
    s.column(3.3, -10.5, 12.0, 12.2, r=0.07, mat="trim")        # finial ball post
    # Stage 2 openings/features.
    south_e = ((12.6, -11.8), (5.0, -11.8))
    for t in (0.30, 0.70):
        s.win(south_e, t, 1.05, 1.05, 3.25, "gothic")    # pointed stained windows, front wing
    # Triangular gable window (not a pointed substitute): trim backing + glass
    s.B.poly(s.T(*south_e[0]), s.T(*south_e[1]), 0.5, 1.85,
             [(-.5, 4.42), (.5, 4.42), (0, 5.72)], "trim", 0.06)
    s.B.poly(s.T(*south_e[0]), s.T(*south_e[1]), 0.5, 1.6,
             [(-.5, 4.52), (.5, 4.52), (0, 5.62)], "accent", 0.1)
    tower_s = ((4.6, -11.8), (2.0, -11.8))
    s.win(tower_s, 0.5, 1.6, 0.2, 2.85, "door")          # pointed double door, centred in tower base
    s.win(tower_s, 0.5, 1.6, 2.9, 4.4, "gothic")         # pointed-arch transom
    south_w = ((1.5, -11.0), (-11.5, -11.0))
    for t in (0.22, 0.52, 0.82):
        s.win(south_w, t, 1.05, 1.05, 3.25, "gothic")
    east = ((12.6, 2.7), (12.6, -11.8)); west = ((-11.5, -11.0), (-11.5, -3.5))
    for t in (0.22, 0.45, 0.68, 0.88):
        s.win(east, t, 1.05, 1.05, 3.25, "gothic")       # stained-glass side windows
    for t in (0.35, 0.7):
        s.win(west, t, 1.0, 1.05, 3.2, "gothic")
    for seg in [((4.05, -11.25), (4.05, -9.75)), ((2.55, -9.75), (2.55, -11.25)),
                ((4.05, -11.25), (2.55, -11.25))]:
        s.win(seg, 0.5, 1.15, 7.9, 9.1, "arch", mat="accent")  # arched belfry openings
    # Stage 3 materials/refinement.
    s.band(5.0, 12.6, -11.8, 2.7, 0, 0.45, mat="trim", off=0.06)
    s.band(-11.5, 1.5, -11.0, -3.5, 0, 0.45, mat="trim", off=0.06)
    s.band(2.0, 4.6, -11.8, -9.2, 0, 0.45, mat="trim", off=0.06)   # tower plinth
    s.box(5.35, 6.65, -12.05, -11.8, 0.8, 2.0, "trim")   # church notice board by front wing
    for dt, dh in [(0, 0.17), (0, -0.17), (-0.028, 0), (0.028, 0)]:  # quatrefoil, 4 lobes
        s.B.disc(s.T(*south_e[0]), s.T(*south_e[1]), 0.5 + dt, 0.3, 6.02 + dh, "accent", 0.1, ring=False)
    s.steps(tower_s, 0.5, w=2.2, top=0.25, n=2)
    s.chimney(-8.0, -5.0, 5.2, 6.7, w=0.65, mat="wall")
    return s

SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 'White frame church eave 3.7 m, gable ridges 6.0-6.4 m, documented 40 ft bell tower = 12.2 m total.')
if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate", stage=5, texture_from_stage=3, wall_color_from_stage=3,
                      extras={"held": True, "stage": 5, "status": "pending-rejudge",
                              "heldReason": "stage-5 fix round pending independent re-judge; merged-footprint hall split estimated, overlapping unnamed footprint to resolve in index (see README)"}))
