#!/usr/bin/env python3
"""Johnson County Courthouse, 76 N. Main, Buffalo (76001951).
Evidence: Section 7 + Photo 1 (southeast, front+east/south). 1884 two-
story red brick Italianate, stilted-arch windows with pronounced
keystones, console cornice, white border under eaves, rising-sun emblem
high above recessed east main doorway, bell tower removed, above street
level. Photo: paired tall arched windows both floors, bracketed white
cornice, low hip roof, small central front pediment/gablet.
Match: top candidate f8b7c2d7 named exactly, point-in-footprint,
score 115. In 10-degree frame main block u -4..20.9 x v -7.8..8.6 with
wider west annex/jail wing u -12.9..-4 modelled lower; anchor unverified.
u east-ish to front, v north-ish. Origin = footprint ring vertex-mean.
No arguments; writes candidate.gltf beside itself. No generator."""
FOOTPRINTS=[
 {'gersId': 'f8b7c2d7-1f32-462f-81d2-9e270fe4ecbc', 'version': 2, 'outline': [[-106.6993645, 44.3477499], [-106.6994022, 44.3478937], [-106.6997073, 44.3478528], [-106.6997126, 44.3478728], [-106.6998229, 44.3478576], [-106.6997744, 44.3476633], [-106.6996647, 44.3476778], [-106.6996729, 44.3477093], [-106.6993645, 44.3477499]]},
]
import math, sys
from pathlib import Path
REF = "76001951"; NAME = 'Johnson County Courthouse'
GERS = "f8b7c2d7-1f32-462f-81d2-9e270fe4ecbc"
ANG = 10; EAVE = 8.1; TOTAL = 9.9
WALL = [0.56, 0.29, 0.22, 1]; ROOF = [0.31, 0.29, 0.28, 1]; ACCENT = [0.18, 0.2, 0.23, 1]; TEXTURE = "brick"
ANCHOR = (-106.6996401875, 44.34778465)
WKB = "01030000000100000009000000f0de5163c2ac5ac0f8d79711832c464007f07101c3ac5ac002fedfc7872c464070912001c8ac5ac038e9c770862c464058665b17c8ac5ac07f958d18872c46407b1ffde5c9ac5ac020d50b99862c4640fea4901ac9ac5ac07dc2233b802c46409a2a734ec7ac5ac0ca45c6b4802c464070d9d770c7ac5ac0ed0104bd812c4640f0de5163c2ac5ac0f8d79711832c4640"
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
    s.walls(-4.0, 20.9, -7.8, 8.6, 0, 8.1)               # two-story main block
    s.roof_hip(-4.0, 20.9, -7.8, 8.6, 8.1, 9.8, inset=7.5, over=0.5)
    s.walls(-12.9, -4.0, -11.4, 10.6, 0, 6.6)            # west annex/jail wing, subordinated (stage 5)
    s.roof_hip(-12.9, -4.0, -11.4, 10.6, 6.6, 7.9, inset=4.2, over=0.4)
    # Stage 2 openings/features.
    east = ((20.9, 8.6), (20.9, -7.8))
    for v in (-6.1, -4.7, -2.6, 3.4, 5.5, 6.9):          # paired arched front windows
        t = (8.6 - v) / 16.4
        s.win(east, t, 1.0, 1.15, 3.55, "arch")
        s.win(east, t, 1.0, 4.55, 6.95, "arch")
    # Centred recessed east doorway (facade centre v=0.4): white surround
    # piers + lintel proud of the brick, door + arched transom between.
    for v in (-0.85, 1.65):
        s.box(20.9, 21.22, v - 0.22, v + 0.22, 0.2, 4.55, "trim")
    s.box(20.9, 21.22, -1.07, 1.87, 4.35, 4.7, "trim")
    s.win(east, 0.5, 1.8, 0.3, 3.2, "door")              # recessed main doorway, centred
    s.win(east, 0.5, 1.8, 3.3, 4.35, "arch")             # arched transom
    south = ((20.9, -7.8), (-4.0, -7.8)); north = ((-4.0, 8.6), (20.9, 8.6))
    for t in (0.10, 0.20, 0.38, 0.48, 0.66, 0.76, 0.90):  # paired south windows (photo)
        s.win(south, t, 1.0, 1.15, 3.55, "arch"); s.win(south, t, 1.0, 4.55, 6.95, "arch")
    for t in (0.16, 0.38, 0.60, 0.82):
        s.win(north, t, 1.0, 1.15, 3.55, "arch"); s.win(north, t, 1.0, 4.55, 6.95, "arch")
    for seg, ts in [(((-12.9, 10.6), (-12.9, -11.4)), (0.2, 0.4, 0.6, 0.8)),
                    (((-4.0, -11.4), (-12.9, -11.4)), (0.3, 0.7))]:
        for t in ts:
            s.win(seg, t, 0.95, 1.1, 3.1, "arch"); s.win(seg, t, 0.95, 3.9, 5.85, "arch")
    # Stage 3 materials/refinement.
    s.band(-4.0, 20.9, -7.8, 8.6, 7.3, 8.1, mat="trim", off=0.24)   # white console cornice + border, continuous
    s.brackets(east, 7.3, n=18); s.brackets(south, 7.3, n=24); s.brackets(north, 7.3, n=24)
    s.band(-12.9, -4.0, -11.4, 10.6, 6.1, 6.6, mat="trim", off=0.12)
    s.band(-4.0, 20.9, -7.8, 8.6, 0, 0.85, mat="trim", off=0.07)     # cemented foundation
    # Rising-sun emblem high above the door, at documented scale (stage 5)
    s.B.disc(s.T(*east[0]), s.T(*east[1]), 0.5, 1.9, 6.35, "trim", 0.3, ring=False)
    s.B.disc(s.T(*east[0]), s.T(*east[1]), 0.5, 1.25, 6.35, "accent", 0.34, ring=False)
    for i in range(9):                                   # radial sun rays, upper semicircle
        a = math.pi * i / 8
        v, h = 0.4 + 1.28 * math.cos(a), 6.35 + 1.28 * math.sin(a)
        s.box(21.16, 21.32, v - 0.1, v + 0.1, h - 0.1, h + 0.1, "trim")
    # Central WHITE pediment/gablet breaking the eaves, aligned over door
    s.box(19.0, 21.05, -2.3, 3.1, 8.1, 8.85, "trim")
    s.roof_gable(19.0, 21.05, -2.3, 3.1, 8.85, 9.9, axis="u", over=0.18, mat="trim", gable="trim")
    s.steps(east, 0.5, w=3.0, top=0.35, n=2)
    s.chimney(2.0, 3.0, 9.2, 10.35, w=0.85, mat="wall")
    return s

SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 'Two-story red-brick Italianate, eave 8.1 m (Overture height), low hip ridge 9.8 m, white front gablet 9.9 m; bell tower removed (not modelled).')
if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate", stage=5, texture_from_stage=3, wall_color_from_stage=3,
                      extras={"held": True, "stage": 5, "status": "pending-rejudge",
                              "heldReason": "stage-5 fix round pending independent re-judge (see README)"}))
