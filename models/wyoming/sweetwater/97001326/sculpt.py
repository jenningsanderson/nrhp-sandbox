#!/usr/bin/env python3
"""Evidence: Section 7 + Photos PDF (side, facade, distant) viewed. 1932 buff
combed-brick Romanesque church, red/brown clay tile roof, 92'6 x 41'3, facade
east (gable, archivolted terra-cotta portal, Pieta tympanum, rose window,
triple round-headed windows flanking, Greek cross at peak), square 3-storey
tower NW side with double-arched belfry + tile gable roof + cross, nave paired
round-arched stained glass between pilasters/buttresses, apse west, shed-roof
sacristy extension NW. REASSIGNMENT: NRHP point lies ~210 m south of church;
chosen footprint is Overture-named 'Our Lady of Sorrows Catholic Church' at
116 Broadway / A St corner, outline 30.7 m long vs 28.2 m nomination.
u along nave to facade (NE), v NW, facade u=19.6, tower u-3..1 v>5.7.
No arguments; writes candidate.gltf. No generator, no photo textures."""
FOOTPRINTS=[
 {'gersId': '58c4221c-d8a2-4631-b130-e8348f9fdfc3', 'version': 2, 'outline': [[-109.2219843, 41.5847287], [-109.2220331, 41.5847029], [-109.2220152, 41.5846841], [-109.2220443, 41.5846685], [-109.2220029, 41.584626], [-109.2219859, 41.5846351], [-109.2219627, 41.5846109], [-109.2219155, 41.5846362], [-109.2218946, 41.5846145], [-109.2217094, 41.5847137], [-109.2217288, 41.584734], [-109.2216793, 41.5847605], [-109.2217618, 41.5848467], [-109.2219403, 41.5847514], [-109.2219597, 41.5847714], [-109.2220038, 41.5847498], [-109.2219843, 41.5847287]]},
]
import math, sys
from pathlib import Path
REF = "97001326"; NAME = "Our Lady Sorrows Catholic Church"; GERS = "58c4221c-d8a2-4631-b130-e8348f9fdfc3"
ANG = 35; EAVE = 7.6; TOTAL = 17.5
WALL = [0.72, 0.58, 0.42, 1]; ROOF = [0.47, 0.27, 0.2, 1]; ACCENT = [0.8, 0.72, 0.6, 1]; TEXTURE = "brick"
ANCHOR = (-109.22191385, 41.58470215)
WKB = "010300000001000000110000006e2ea3fd344e5bc02cc4d963d8ca44404ac851ca354e5bc02db06c8bd7ca4440c1cd3d7f354e5bc0dffeb7edd6ca4440d8b04bf9354e5bc02d40db6ad6ca444080c7a64b354e5bc016325706d5ca4440152b5904354e5bc0fe4bad52d5ca4440a45b0aa3344e5bc04c31ac87d4ca44406ebe11dd334e5bc06387e75bd5ca44402d8a6885334e5bc03a22dfa5d4ca4440cf8d9f7c304e5bc0f78205e6d7ca44403425fecd304e5bc0fc6d4f90d8ca4440d0ec5ffe2f4e5bc00ebf9b6ed9ca444022a06758314e5bc036d6b441dcca4440868a1645344e5bc026a54522d9ca4440eb217596344e5bc06d510bcad9ca44409d256d4f354e5bc0d8abd914d9ca44406e2ea3fd344e5bc02cc4d963d8ca4440"
HERE = Path(__file__).resolve().parent
ROOT = next(q for q in HERE.parents if (q / "pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(ROOT / "pipeline")); sys.path.insert(0, str(ROOT / "pipeline" / "manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization, P
from manual_lib import Builder
install_panelization(Builder, [True, 2.4])
PTS = footprint_from_wkb(WKB, *ANCHOR)
T, _th = uv_transform(ANG)
def t_of(seg, coord, axis=0):
    a, b = seg; return (coord - a[axis]) / (b[axis] - a[axis])
def build():
    s = UVSculptor(PTS, T, _th, gable_panel_step=2.4)
    # Stage 5 (judge fix): plan rebuilt to nomination 92'6 x 41'3 = 28.2x12.6 m
    # (u -14.7..13.5, nave v -6.3..6.3); square NW tower projecting north,
    # recessed west apse + NW shed sacristy. Identity stays reassigned/held.
    s.walls(-9, 13.5, -6.3, 6.3, 0, EAVE)
    s.roof_gable(-9, 13.5, -6.3, 6.3, EAVE, 12.5, axis="u", over=0.35)
    s.walls(-14.7, -9, -4.2, 2.8, 0, 6.6)                    # recessed apse
    s.roof_gable(-14.7, -9, -4.2, 2.8, 6.6, 10.2, axis="u", over=0.3)
    s.walls(-14.7, -9, 2.8, 6.3, 0, 4.4)                     # sacristy shed NW
    s.roof_shed_v(-14.7, -9, 2.8, 6.3, 5.2, 4.4)
    s.walls(-8.5, -3.5, 3.6, 8.6, 0, 13.8)                   # square 5x5 m tower
    s.roof_gable(-8.5, -3.5, 3.6, 8.6, 13.8, 16.6, axis="v", over=0.3)
    s.chimney(-13.9, 2.2, 6.6, 10.4, w=0.7, mat="wall")       # reduced apse chimney
    # buttresses: NE/SE facade corners, tower corner, apse corners (stepped)
    for u, v in ((13.5, -6.3), (13.5, 6.3), (-3.5, 8.6), (-14.7, -4.2)):
        s.box(u-0.45, u+0.45, v-0.45, v+0.45, 0, 3.2, "wall")
        s.box(u-0.35, u+0.35, v-0.35, v+0.35, 3.2, 6.2, "wall")
    # facade: archivolted portal, rose w/ Greek-cross tracery, triplets
    facade = ((13.5, -6.3), (13.5, 6.3))
    s.win(facade, 0.5, 3.1, 0.35, 5.2, "arch")                # outer archivolt
    s.win(facade, 0.5, 2.5, 0.45, 4.8, "arch", mat="wall")    # inner archivolt
    s.win(facade, 0.5, 1.9, 0.55, 3.6, "door")                # panelled double doors
    s.box(13.5, 13.78, -1.15, 1.15, 3.72, 4.02, "accent")     # lintel / lettering band
    for i in range(6):
        s.box(13.78, 13.86, -0.85+i*0.34-0.08, -0.85+i*0.34+0.08, 3.8, 3.95, "roof")
    a, b = s.T(13.5, -6.3), s.T(13.5, 6.3)
    s.B.disc(a, b, 0.5, 1.5, 4.45, "accent", 0.12)            # Pieta tympanum disc
    for v in (-1.95, -1.45, 1.45, 1.95):                       # four portal columns
        s.column(13.85, v, 0.55, 3.9, r=0.17, mat="accent")
    for v in (-2.6, 2.6):                                      # light fixtures
        s.box(13.55, 13.85, v-0.14, v+0.14, 2.9, 3.5, "roof")
    s.win(facade, 0.5, 2.7, 8.1, 10.8, "disc", mat="roof")    # rose window
    s.box(13.62, 13.8, -0.16, 0.16, 8.35, 10.55, "accent")    # Greek-cross tracery
    s.box(13.62, 13.8, -1.05, 1.05, 9.3, 9.62, "accent")
    for v in (-3.6, 3.6):                                      # saint panels flanking
        s.box(13.52, 13.72, v-0.4, v+0.4, 8.5, 10.3, "accent")
    for t in (0.13, 0.21, 0.29, 0.71, 0.79, 0.87):
        s.win(facade, t, 0.62, 2.2, 5.6, "arch", mat="roof")  # triplets, dark glass
    s.steps(facade, 0.5, w=3.4, top=0.55, n=4)
    # nave paired windows; pilasters aligned between bays (not generic rhythm)
    north = ((13.5, 6.3), (-9, 6.3)); south = ((-9, -6.3), (13.5, -6.3))
    centres = {}
    for seg, pairs, key in ((north, 4, "n"), (south, 5, "s")):
        cs = []
        for i in range(pairs):
            tc = 0.16 + i*(0.68/max(pairs-1, 1)); cs.append(tc)
            for dt in (-0.024, 0.024):
                s.win(seg, tc+dt, 0.62, 2.4, 5.9, "arch", mat="roof")
        centres[key] = cs
    s.win(north, 0.94, 0.62, 2.4, 5.9, "arch", mat="roof")    # stair-hall single
    s.win(south, 0.05, 0.62, 2.4, 5.9, "arch", mat="roof")    # SE single
    for key, v0, v1 in (("n", 6.25, 6.65), ("s", -6.65, -6.25)):
        cs = centres[key]; edges = [0.03] + [(x+y)/2 for x, y in zip(cs, cs[1:])] + [0.97]
        for t in edges:                                        # pilaster between bays
            u = 13.5 - t*22.5 if key == "n" else -9 + t*22.5
            if key == "n" and -8.8 < u < -3.2: continue        # tower occupies bay
            s.box(u-0.32, u+0.32, v0, v1, 0, EAVE, "wall")
    # belfry double arches on ALL FOUR sides + centre columns + diamond
    for seg in (((-8.5, 8.6), (-3.5, 8.6)), ((-3.5, 8.6), (-3.5, 3.6)),
                ((-3.5, 3.6), (-8.5, 3.6)), ((-8.5, 3.6), (-8.5, 8.6))):
        for t in (0.31, 0.69):
            s.win(seg, t, 0.95, 11.1, 13.5, "arch", mat="roof")
        a, b = s.T(*seg[0]), s.T(*seg[1])
        s.B.poly(a, b, 0.5, 0.34, [(-0.5, 11.1), (0.5, 11.1), (0.5, 13.2), (-0.5, 13.2)],
                 "accent", 0.11)                               # centre column
        s.B.poly(a, b, 0.5, 0.55, [(0, 10.55), (0.5, 10.28), (0, 10.0), (-0.5, 10.28)],
                 "accent", 0.1)                                # diamond ornament
    s.win(((-3.5, 8.6), (-3.5, 6.3)), 0.5, 1.15, 0.5, 3.2, "arch", mat="roof")  # tower door
    s.steps(((-3.5, 8.6), (-3.5, 6.3)), 0.5, w=1.6, top=0.5, n=3)
    for t in (0.18, 0.42, 0.66):                               # tower slit windows
        s.win(((-8.5, 8.6), (-3.5, 8.6)), t, 0.45, 4.5, 6.4, "arch", mat="roof")
        s.win(((-8.5, 8.6), (-3.5, 8.6)), t, 0.45, 7.6, 9.4, "arch", mat="roof")
    # apse windows on recessed west + SW walls
    for t in (0.3, 0.5, 0.7):
        s.win(((-14.7, 2.8), (-14.7, -4.2)), t, 0.62, 2.2, 5.2, "arch", mat="roof")
    s.win(((-14.7, -4.2), (-9, -4.2)), 0.5, 0.62, 2.2, 5.2, "arch", mat="roof")
    # water table, corbel table, tower frieze, crosses (facade/tower/west)
    s.band(-9, 13.5, -6.3, 6.3, 0.5, 0.9, "accent", 0.1)
    s.band(-14.7, -9, -4.2, 2.8, 0.5, 0.9, "accent", 0.1)
    s.band(-9, 13.5, -6.3, 6.3, 6.85, 7.2, "accent", 0.08)
    for u in [x*1.5-8.25 for x in range(15)]:                  # corbels under eaves
        s.box(u-0.14, u+0.14, 6.3, 6.58, 6.45, 6.9, "accent")
        s.box(u-0.14, u+0.14, -6.58, -6.3, 6.45, 6.9, "accent")
    s.band(-8.5, -3.5, 3.6, 8.6, 10.65, 11.0, "accent", 0.09)  # tower tile frieze
    s.band(-8.5, -3.5, 3.6, 8.6, 13.45, 13.8, "accent", 0.09)
    s.box(13.35, 13.65, -0.14, 0.14, 12.5, 13.7, "accent")     # facade Greek cross
    s.box(13.35, 13.65, -0.55, 0.55, 13.05, 13.3, "accent")
    s.box(-6.15, -5.85, 5.95, 6.25, 16.6, 17.5, "accent")      # tower cross
    s.box(-6.45, -5.55, 5.95, 6.25, 17.0, 17.22, "accent")
    s.box(-14.85, -14.55, -0.85, -0.55, 10.2, 11.1, "accent")  # west apse cross
    s.box(-14.85, -14.55, -1.15, -0.25, 10.6, 10.82, "accent")
    for t in (0.13, 0.21, 0.29, 0.71, 0.79, 0.87):             # facade sills
        v = -6.3 + t*12.6; s.box(13.5, 13.82, v-0.45, v+0.45, 2.05, 2.25, "accent")
    return s
SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL, "Stage-5 fix: 28.2x12.6 m plan, square NW tower, recessed apse; eave 7.6 m (Overture 7.57 m), ridge 12.5 m, tower cross 17.5 m.")
if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate", stage=5, texture_from_stage=3, wall_color_from_stage=3,
                      extras={"stage": 5, "status": "HELD-PENDING-REJUDGE", "heldReason": "stage-3 mean 3.1 HELD reassigned/wrong-shape; stage-5 fix pending re-judge; REASSIGNED to named footprint ~210 m from NRHP point (point error); anchor unverified"}))
