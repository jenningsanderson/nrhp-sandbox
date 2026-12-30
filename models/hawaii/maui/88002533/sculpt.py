#!/usr/bin/env python3
"""Wananalua Congregational Church, Hana Hwy/Haouli St, Hana (88002533).
Evidence read/seen: nomination Section 7 + Photo #1 (looking E at front,
Feb 1988). Large plastered lava-rock stone church, main body 50 x 100 ft
(15.2 x 30.5 m), walls ~14 ft (4.3 m) high, ~2.5 ft thick, front-facing
shake-shingled gable roof, closed eaves; outset square bell tower (1897
remodel, wood/stucco) serving as entry, corner buttresses, octagonal
steeple with Victorian shingles above crenelated parapet, round-arched
doors front+right, 2nd-story narrow round-arched 10-pane lancets, 3rd-story
similar louvers; five round-arched windows each side (sashes replaced by
wood louvers). Match: point-in candidate b80ebd19 (1975 m2) REJECTED - it
is ~260 m N of the church; reassigned to name-matched db9f97cf
('Wananalua Congregational Church', 645 m2, 37.3 x 18.9 m) whose centroid
20.75201,-155.98659 matches published church coordinates 20.752077,
-155.986589 / 10 Hauoli Rd. Local frame u NNE along nave, tower at -u
(SSW) end. Sculpt origin = footprint ring vertex-mean anchor.
No arguments; writes candidate.gltf beside itself. No generator, no photo textures."""
FOOTPRINTS=[
 {'gersId': 'db9f97cf-6a01-4032-a96f-34d8dd6b39c9', 'version': 1, 'outline': [[-155.9866416, 20.7521354], [-155.9867093, 20.7521225], [-155.9866471, 20.7518374], [-155.9864692, 20.7518714], [-155.9865298, 20.752149], [-155.9865691, 20.7521415], [-155.9865806, 20.7521939], [-155.9866514, 20.7521804], [-155.9866416, 20.7521354]]},
]
import math, sys
from pathlib import Path

REF = "88002533"; NAME = "Wananalua Congregational Church"
GERS = "db9f97cf-6a01-4032-a96f-34d8dd6b39c9"
ANG = 70; EAVE = 4.3; TOTAL = 19.3
WALL = [0.92, 0.89, 0.82, 1]; ROOF = [0.38, 0.32, 0.26, 1]  # cream plaster / dark shake
ACCENT = [0.2, 0.22, 0.22, 1]; TEXTURE = "ashlar"
ANCHOR = (-155.9866044111111, 20.752085211111112)
WKB = "01030000000100000009000000f19b6791927f63c0f42911f28bc0344017c5611f937f63c0f415a4198bc034402f66f09c927f63c0e0e8746a78c034405c10db27917f63c038cce1a47ac03440f170f1a6917f63c017b83cd68cc03440d0775cf9917f63c0e27668588cc03440c77b7a11927f63c02ec088c78fc03440aff1f4a5927f63c034b10ae58ec03440f19b6791927f63c0f42911f28bc03440"
CU, CV = -7.5, -2.0  # model centre offset in uv from footprint vertex-mean anchor
HERE = Path(__file__).resolve().parent
ROOT = next(q for q in HERE.parents if (q / "pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(ROOT / "pipeline")); sys.path.insert(0, str(ROOT / "pipeline" / "manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization, P
from manual_lib import Builder
PANEL=[True,2.4]  # panelize large planes so painter renders don't wedge over openings
install_panelization(Builder,PANEL)

PTS = footprint_from_wkb(WKB, *ANCHOR)
_T0, _th = uv_transform(ANG)
def T(u, v): return _T0(u + CU, v + CV)


def build():
    s = UVSculptor(PTS, T, _th, gable_panel_step=2.4)
    s.B.c = s.T(0, 0)  # opening offsets outward from model centre, not footprint centroid
    # Stage 1 massing: 50x100 ft basilica-plan nave + outset square tower.
    s.walls(-11, 19.5, -7.6, 7.6, 0, EAVE)                    # nave 30.5 x 15.2 m
    s.roof_gable(-11, 19.5, -7.6, 7.6, EAVE, 8.4, axis="u", over=0.25, gable="wall")  # closed eaves
    s.walls(-18, -11, -3.8, 3.8, 0, 11.2)                     # bell tower (entry)
    s.box(-18.45, -10.55, -4.25, 4.25, 11.2, 11.65, "wall")   # crenelated parapet slab
    for i in range(6):                                        # slim merlons
        v = -3.85 + i * 1.42
        s.box(-18.45, -18.05, v, v + 0.55, 11.65, 12.05, "wall")
        s.box(-10.95, -10.55, v, v + 0.55, 11.65, 12.05, "wall")
        u = -17.85 + i * 1.42
        s.box(u, u + 0.55, -4.25, -3.85, 11.65, 12.05, "wall")
        s.box(u, u + 0.55, 3.85, 4.25, 11.65, 12.05, "wall")
    s.cyl(-14.5, 0, 2.15, 11.65, 12.35, "wall", seg=8)        # steeple base
    s.cyl(-14.5, 0, 2.28, 12.2, 12.42, "trim", seg=8)         # steeple eave ring
    s.cone(-14.5, 0, 2.0, 12.35, 18.85, "trim", seg=8)        # tall slender light octagonal steeple
    s.cone(-14.5, 0, 0.32, 18.85, TOTAL, "accent", seg=8)     # finial
    for cu_, cv_ in ((-18, -3.8), (-18, 3.8), (-11, -3.8), (-11, 3.8)):
        s.box(cu_ - 0.6, cu_ + 0.6, cv_ - 0.6, cv_ + 0.6, 0, 6.5, "wall")  # tower buttresses
    # Openings: round-arch entry doors, tower lancets/louvers, 5 side windows.
    s.win(((-18, 3.8), (-18, -3.8)), 0.5, 1.9, 0, 3.1, "arch")          # front door
    s.win(((-18, -3.8), (-11, -3.8)), 0.5, 1.7, 0, 3.0, "arch")         # right-side door
    for seg in (((-18, 3.8), (-18, -3.8)), ((-18, -3.8), (-11, -3.8)),
                ((-11, 3.8), (-18, 3.8))):
        s.win(seg, 0.5, 0.95, 4.6, 7.0, "arch")                         # 2nd-story lancets
        s.win(seg, 0.5, 0.95, 8.2, 10.6, "arch")                        # 3rd-story louvers
    for v in (-7.6, 7.6):                                               # five windows each side
        seg = ((-11, v), (19.5, v)) if v < 0 else ((19.5, v), (-11, v))
        for t in (0.12, 0.31, 0.5, 0.69, 0.88):
            s.win(seg, t, 1.3, 1.45, 3.55, "arch")  # arch head clear of eave band
    s.win(((19.5, -7.6), (19.5, 7.6)), 0.5, 1.5, 1.55, 3.6, "arch")      # chancel end window
    # Materials/refinement: plaster bands, tower string courses, steps.
    s.band(-18, -11, -3.8, 3.8, 4.15, 4.45, mat="trim", off=0.08)
    s.band(-18, -11, -3.8, 3.8, 7.75, 8.05, mat="trim", off=0.08)
    s.band(-11, 19.5, -7.6, 7.6, 0, 0.55, mat="trim", off=0.06)         # stone plinth
    s.band(-11, 19.5, -7.6, 7.6, 4.02, 4.3, mat="trim", off=0.06)       # closed-eave band
    s.steps(((-18, 3.8), (-18, -3.8)), 0.5, w=2.6, top=0.5, n=3)
    return s


SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 "Nave walls 4.3 m (documented ~14 ft), shake ridge 8.4 m, tower parapet 11.2 m, slim light octagonal steeple to 19.3 m from Photo #1 proportion.")

if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate", stage=5, texture_from_stage=5, wall_color_from_stage=5,
                      extras={"held": True,
                              "heldReason": "PASS borderline, stage-5 fix applied; reassigned from point-in b80ebd19 (260m N, wrong) to name-matched db9f97cf by exact name+published coordinates+50x100ft size; anchor unverified"}))
