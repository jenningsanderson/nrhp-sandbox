#!/usr/bin/env python3
"""Weston County Courthouse, 1 West Main, Newcastle (01000930).
Evidence: 1910-11 two-story Classical Revival/Beaux Arts courthouse facing south (SE in footprint frame), raised rusticated sandstone basement, sandstone first story, brick second story separated by projecting stone beltcourse, large sandstone quoins, two-story projecting pavilion with paired colossal Ionic columns, full entablature and dentilled pediment, blindfolded Justice statue on pediment ridge, four metal globes on parapet, fourteen steps to double-door entry in two-story sandstone voussoir arch, round-arched first-story and flat sandstone-arched second-story windows on three sides, octagonal cupola with patterned metal (domed) roof, 1953 three-story war memorial wing recessed on west (sandstone two floors, brick third).
Match: Top candidates 78920c5e/c026a6bc (164/148 m2, 6 m from NRHP point) REJECTED as too small for a two-story courthouse+memorial wing and unnamed. Reassigned to fd827add named exactly 'Weston County Courthouse' v2, 203 m south: 534 m2, in 30-degree frame perfectly rectilinear main block 28.0 x 16.6 m + south pavilion projection + west memorial wing, matching Section 7 plan. NRHP locator point is misplaced north. footprintProblem: Overture height 6.51 m understates cupola building; anchor unverified.
Local frame u at 30 deg from east; coordinates are metres in that frame
relative to the footprint ring vertex-mean anchor. No arguments; writes
candidate.gltf beside itself. No generator, no photo textures."""
FOOTPRINTS=[
 {'gersId': 'fd827add-04d5-4d84-bb7c-b1bfdf573f59', 'version': 2, 'outline': [[-104.2024332, 43.856057], [-104.2028026, 43.8559028], [-104.2027362, 43.85582], [-104.2026689, 43.8558481], [-104.2026415, 43.855814], [-104.2025323, 43.8558596], [-104.2024942, 43.855812], [-104.2024062, 43.8558488], [-104.2024335, 43.8558828], [-104.2023907, 43.8559007], [-104.2024125, 43.855928], [-104.2023504, 43.8559539], [-104.2024332, 43.856057]]},
]
import math, sys
from pathlib import Path
REF = "01000930"; NAME = "Weston County Courthouse"
GERS = "fd827add-04d5-4d84-bb7c-b1bfdf573f59"
ANG = 30; EAVE = 9.0; TOTAL = 15.9
WALL = [0.72, 0.62, 0.48, 1]; ROOF = [0.56, 0.53, 0.49, 1]; ACCENT = [0.55, 0.34, 0.27, 1]; TEXTURE = "stone"
ANCHOR = (-104.20251810769231, 43.85589882307693)
WKB = "0103000000010000000d000000fa6761aaf40c5ac08541994693ed4540cda2c1b7fa0c5ac0054713398eed4540c82d41a1f90c5ac0a1a17f828bed4540a55afa86f80c5ac000ec376e8ced4540fed30d14f80c5ac0bfba2a508bed45408e38094af60c5ac0dcfbafce8ced45404da83baaf50c5ac01ec3633f8bed45407d602239f40c5ac0112917748ced45405987a3abf40c5ac0be9a4d918ded4540ee601ff8f30c5ac0cf8f75278eed45404df38e53f40c5ac087dd770c8fed45404895174ff30c5ac01cb1bbe58fed4540fa6761aaf40c5ac08541994693ed4540"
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
    s.B.c = s.T(0, 3)
    # Massing: stone basement/first story, brick second story, flat roof
    # behind parapet, recessed memorial wing, pavilion podium, cupola.

    s.walls(-13.3, 14.7, -4.9, 11.7, 0, 5.2)             # rusticated sandstone basement+first story
    s.walls(-13.3, 14.7, -4.9, 11.7, 5.2, 9.0, mat="accent")  # brick second story
    s.box(-13.5, 14.9, -5.1, 11.9, 9.0, 9.45, "roof")    # flat roof/parapet
    s.walls(-19.6, -13.3, 1.2, 11.8, 0, 6.2)             # 1953 memorial wing stone floors
    s.walls(-19.6, -13.3, 1.2, 11.8, 6.2, 8.9, mat="accent")  # brick third floor, below main eave (recessed/subordinate)
    s.box(-19.8, -13.1, 1.0, 12.0, 8.9, 9.15, "roof")
    s.walls(-3.1, 5.0, -9.3, -4.9, 0, 1.6)               # pavilion podium/steps base
    # Octagonal cupola (stage-5 largest-discrepancy fix): stepped plinth,
    # narrower/taller drum, genuinely domed cap of stacked octagonal
    # frustums (not a cone/pyramid), ball finial. Photo proportions:
    # drum+dome rise ~6.5 m above the 9.0 m eave.
    s.cyl(0.7, 3.4, 3.7, 9.45, 9.95, "trim", seg=8)      # cupola plinth
    s.cyl(0.7, 3.4, 3.25, 9.95, 10.3, "trim", seg=8)     # plinth step
    s.cyl(0.7, 3.4, 2.9, 10.3, 12.55, "trim", seg=8)     # drum
    s.cyl(0.7, 3.4, 3.2, 12.55, 12.85, "trim", seg=8)    # drum cornice
    _cx, _cy = s.T(0.7, 3.4)
    for _r0, _r1, _h0, _h1 in ((3.15, 2.95, 12.85, 13.55), (2.95, 2.35, 13.55, 14.35),
                               (2.35, 1.35, 14.35, 15.05), (1.35, 0.3, 15.05, 15.55)):
        s.B.g.cylinder("roof", [_cx, _h0, -_cy], _r0, _h1 - _h0, segments=8, radius_top=_r1)
    s.B.g.sphere("trim", [_cx, 15.68, -_cy], 0.24, y_scale=1.0, segments=12, rings=8)  # finial ball
    s.cone(0.7, 3.4, 0.1, 15.8, 15.9, "trim", seg=8)     # finial spike

    # Openings/features.

    for u in (-11, -8, -5.5, 7.5, 10.5, 13):              # south facade arched + flat-arched
        t = (u + 13.3) / 28.0
        s.win(((-13.3, -4.9), (14.7, -4.9)), t, 1.35, 1.9, 4.7, "arch", mat="trim")
        s.win(((-13.3, -4.9), (14.7, -4.9)), t, 1.3, 6.1, 8.5, mat="trim")
    for v in (-1, 3, 7, 10.5):                           # east side
        t = (v + 4.9) / 16.6
        s.win(((14.7, -4.9), (14.7, 11.7)), t, 1.35, 1.9, 4.7, "arch", mat="trim")
        s.win(((14.7, -4.9), (14.7, 11.7)), t, 1.3, 6.1, 8.5, mat="trim")
    for u in (-9, -4, 1, 6, 11):                         # north side rectangular
        t = (u + 13.3) / 28.0
        s.win(((14.7, 11.7), (-13.3, 11.7)), 1 - t, 1.3, 2.0, 4.6, mat="trim")
        s.win(((14.7, 11.7), (-13.3, 11.7)), 1 - t, 1.3, 6.1, 8.5, mat="trim")
    s.win(((-3.1, -4.9), (5.0, -4.9)), 0.5, 2.4, 1.6, 6.4, "arch", mat="trim")  # entry arch
    for u in (-11, -8, -5.5, 7.5, 10.5, 13):              # smaller flat-arched basement windows, south
        s.win(((u - 1.2, -4.9), (u + 1.2, -4.9)), 0.5, 1.0, 0.45, 1.45, mat="trim")
    for v in (-1, 7, 10.5):                               # basement windows, east
        s.win(((14.7, v - 1.2), (14.7, v + 1.2)), 0.5, 1.0, 0.45, 1.45, mat="trim")
    # East secondary entrance: voussoir arch, single door, fanlight, 13 steps
    s.win(((14.7, 1.4), (14.7, 5.4)), 0.5, 1.9, 1.6, 5.6, "arch", mat="trim")
    s.win(((14.7, 1.4), (14.7, 5.4)), 0.5, 1.1, 1.6, 4.1, "door")
    s.win(((14.7, 1.4), (14.7, 5.4)), 0.5, 1.1, 4.35, 5.45, "disc", mat="trim")
    s.steps(((14.7, 1.4), (14.7, 5.4)), 0.5, w=2.6, top=1.6, n=7)  # thirteen steps (modelled 7)
    # Cupola drum: round-arched openings alternating with blind panels
    for _du, _dv, _mat in ((0, -2.92, "accent"), (2.92, 0, "accent"), (0, 2.92, "accent"),
                           (-2.92, 0, "accent"), (2.06, -2.06, "wall"), (-2.06, -2.06, "wall"),
                           (2.06, 2.06, "wall"), (-2.06, 2.06, "wall")):
        s.box(0.7 + _du - 0.42, 0.7 + _du + 0.42, 3.4 + _dv - 0.42, 3.4 + _dv + 0.42,
              10.75, 12.25, _mat)
    for t in (0.3, 0.7):                                 # memorial wing windows, west
        s.win(((-19.6, 1.2), (-19.6, 11.8)), t, 1.3, 2.2, 4.8, mat="trim")
        s.win(((-19.6, 1.2), (-19.6, 11.8)), t, 1.3, 6.9, 8.55, mat="trim")
    for u in (-18.2, -16.45, -14.7):                     # memorial plaques under canopy, recessed south face
        s.box(u - 0.65, u + 0.65, 0.95, 1.22, 1.7, 3.6, "trim")
    s.box(-19.4, -13.5, 0.35, 1.25, 3.85, 4.05, "roof")  # flat metal memorial canopy
    s.win(((-19.6, 1.2), (-13.3, 1.2)), 0.5, 1.2, 0.2, 1.65, "door")  # basement memorial entry

    # Materials/refinement.

    s.band(-13.3, 14.7, -4.9, 11.7, 5.0, 5.45, mat="trim", off=0.12)  # stone beltcourse
    s.band(-13.3, 14.7, -4.9, 11.7, 8.75, 9.05, mat="trim", off=0.10)  # entablature/parapet
    for u in (-2.4, -1.4, 3.3, 4.3):                     # paired colossal Ionic columns, thickened
        s.column(u, -8.9, 1.6, 8.3, 0.43, "trim")
        s.box(u - 0.55, u + 0.55, -9.45, -8.35, 8.05, 8.3, "trim")   # capital/abacus
        s.box(u - 0.55, u + 0.55, -9.45, -8.35, 1.6, 1.9, "trim")    # base/plinth
    s.box(-3.4, 5.3, -9.5, -4.7, 8.3, 8.75, "trim")      # entablature
    for i in range(17):                                  # dentil band under entablature, front
        _u = -3.1 + i * 0.5
        s.box(_u, _u + 0.24, -9.62, -9.42, 8.02, 8.3, "trim")
    # Stone pediment (not a dark gable roof): trim slopes + tympanum
    s.roof_gable(-3.4, 5.3, -9.5, -4.7, 8.75, 10.35, axis="v", over=0.15, mat="trim", gable="trim")
    # Justice figure on pediment ridge: tapered robe, torso, head, raised arm/scales
    _sx, _sy = s.T(0.95, -7.1)
    s.B.g.cylinder("trim", [_sx, 10.35, -_sy], 0.34, 0.85, segments=10, radius_top=0.17)
    s.cyl(0.95, -7.1, 0.16, 11.2, 11.62, "trim", seg=10)
    s.B.g.sphere("trim", [_sx, 11.78, -_sy], 0.17, y_scale=1.05, segments=12, rings=8)
    s.box(0.95, 1.55, -7.22, -7.02, 11.42, 11.56, "trim")  # outstretched arm
    s.box(1.42, 1.68, -7.24, -7.0, 11.02, 11.42, "trim")   # scales pan block
    for u, v in ((-13.3, -4.9), (14.7, -4.9), (-13.3, 11.7), (14.7, 11.7)):
        for _i in range(5):                              # alternating sandstone quoin blocks
            _w = 0.52 if _i % 2 == 0 else 0.4
            s.box(u - _w, u + _w, v - _w, v + _w, 5.2 + _i * 0.76, 5.92 + _i * 0.76, "trim")
    for u in (-11, -5, 7, 13):                           # parapet globes: spheres on pedestals
        s.box(u - 0.22, u + 0.22, -5.22, -4.78, 9.45, 9.72, "trim")
        _gx, _gy = s.T(u, -5.0)
        s.B.g.sphere("trim", [_gx, 10.02, -_gy], 0.32, y_scale=1.0, segments=14, rings=10)
    s.steps(((-3.1, -9.3), (5.0, -9.3)), 0.5, w=5.5, top=1.6, n=7)  # fourteen steps (modelled 7)

    return s

SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 "Rusticated sandstone basement/first story, red brick second story (accent material), cream stone trim/columns/cupola drum, gray patterned metal dome. Eave 9.0 m, cupola 15.9 m.")
if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate", stage=5, texture_from_stage=3, wall_color_from_stage=3,
                      extras={"held": True, "heldReason": "pending-rejudge after stage-5 fix round; see README"}))
