#!/usr/bin/env python3
"""Utkeagvik Church Manse, Barrow (83003447). Evidence: Section 7 + Photos 1,2,5. Two-story gambrel-roofed Dutch Colonial rectangular house, gabled-dormer entry vestibule, front (north) porch with white balustrade, side/rear additions, green wood-shingle exterior, white six-over-six windows/trim, east balcony + fire ladder, west fire ladders. Footprint is a 632 m2 merged church/manse outline (one-of-several); manse modelled at its north end where the NRHP point sits.
Local frame u at 0 deg from east. Sculpt origin = footprint ring
vertex-mean anchor, never the NRHP point. No arguments; writes
candidate.gltf beside itself. No generator, no photo textures.
Stage 5 fix (2026-12-30): true gambrel roof profile (steep lower slopes
eave 5.3 m to break 7.05 m, shallow upper slopes to ridge 8.1 m, gambrel
gable ends W/E), exterior shed skirts removed; east windows/balcony/fire
ladder added, west ladders runged with birdhouse, south windows per
Section 7 plus south shed addition and ventilation noses. Merged
church/manse outline: manse at north end, placement unverified.
PENDING RE-JUDGE."""
import math, sys
from pathlib import Path

REF = "83003447"; NAME = "Utkeagvik Church Manse"
GERS = "54ef1e74-9634-4b82-91ec-ab5407aa6635"
ANG = 0; EAVE = 5.3; TOTAL = 8.1
WALL = [0.16, 0.28, 0.2, 1]; ROOF = [0.3, 0.28, 0.26, 1]
ACCENT = [0.85, 0.84, 0.8, 1]; TEXTURE = "clapboard"
ANCHOR = (-156.78353936666667, 71.29232940555556)
WKB = "01030000000100000013000000c7bdf90d139963c0d7d2ed36b9d25140a73cba11169963c0b9a5d590b8d251401fecb9f1139963c0626c7c81b4d25140c392bc84149963c0155c0762b4d25140de9d6b4e149963c0c8ef6dfab3d25140e14ca7d0149963c0cedd53deb3d25140f0f15366149963c05163e712b3d251408807deda139963c03f541a31b3d251400837be9b139963c051f0b9b8b2d25140ada7b118109963c0d46f157ab3d25140920f30a9109963c0e5057d8eb4d251400dc7f319109963c09e561badb4d25140f2e95674109963c06280e959b5d25140b6132521119963c003339534b5d25140415eb46c129963c02bd780adb7d251406ec0e787119963c0ae9e93deb7d251406b3c22f0119963c078fb62a5b8d25140703e75ac129963c0c5afb37cb8d25140c7bdf90d139963c0d7d2ed36b9d25140"
# Overture footprints the model is built on; county index.yaml lists the same versions.
FOOTPRINTS=[
 {'gersId': '54ef1e74-9634-4b82-91ec-ab5407aa6635', 'version': 1, 'outline': [[-156.783576, 71.2925546], [-156.783944, 71.292515], [-156.7836846, 71.2922672], [-156.7837547, 71.2922597], [-156.7837288, 71.292235], [-156.7837909, 71.2922283], [-156.7837402, 71.2921798], [-156.7836737, 71.292187], [-156.7836436, 71.2921583], [-156.7832149, 71.2922044], [-156.7832838, 71.2922703], [-156.7832155, 71.2922776], [-156.7832586, 71.2923188], [-156.783341, 71.2923099], [-156.7834991, 71.2924608], [-156.78339, 71.2924725], [-156.7834397, 71.2925199], [-156.7835295, 71.2925102], [-156.783576, 71.2925546]]},
]
HERE = Path(__file__).resolve().parent
ROOT = next(q for q in HERE.parents if (q / "pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(ROOT / "pipeline")); sys.path.insert(0, str(ROOT / "pipeline" / "manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P

PTS = footprint_from_wkb(WKB, *ANCHOR)
T, _th = uv_transform(ANG)


def build():
    s = UVSculptor(PTS, T, _th)
    # Massing: two-story manse at north end of merged footprint, TRUE gambrel:
    # steep lower slopes (v 15/24, h 5.3 -> break v 16.6/22.4, h 7.05) and
    # shallow upper slopes to ridge (v 19.5, h 8.1); gambrel gable ends W/E.
    s.walls(-10.5, 0.5, 15.0, 24.0, 0.3, EAVE)
    prof = [(14.7, 4.97), (16.6, 7.05), (19.5, 8.1), (22.4, 7.05), (24.3, 4.97)]
    for (v0, h0), (v1, h1) in zip(prof, prof[1:]):
        s.B.roof_quad("roof", (s.T(-10.85, v0), h0), (s.T(0.85, v0), h0),
                      (s.T(0.85, v1), h1), (s.T(-10.85, v1), h1))
    gable = [(15.0, EAVE), (16.6, 7.05), (19.5, 8.1), (22.4, 7.05), (24.0, EAVE)]
    for u in (-10.5, 0.5):
        for i in range(1, len(gable) - 1):
            s.B.g.triangle("wall", P(s.T(u, gable[0][0]), gable[0][1]),
                           P(s.T(u, gable[i][0]), gable[i][1]),
                           P(s.T(u, gable[i + 1][0]), gable[i + 1][1]))
    s.walls(-6.6, -3.4, 24.0, 25.6, 0.3, 3.0, sides="NEW")         # entry vestibule + porch
    s.roof_gable(-6.6, -3.4, 24.0, 25.6, 3.0, 4.3, axis="v", over=0.2)
    s.walls(0.5, 3.2, 16.5, 21.5, 0.3, 2.8, sides="NES")           # east one-story addition
    s.roof_gable(0.5, 3.2, 16.5, 21.5, 2.8, 4.0, axis="v", over=0.25)
    s.walls(-1.6, 0.5, 13.7, 15.0, 0.3, 2.5, sides="SEW")          # south shed addition, E corner
    s.roof_shed_v(-1.6, 0.5, 13.7, 15.0, 2.35, 2.8, over=0.15)
    # === stage 2: openings/features ===
    s.win(((-6.6, 25.6), (-3.4, 25.6)), 0.5, 0.95, 0.3, 2.4, "door")  # front door
    for t in (0.14, 0.86):                                 # north facade windows
        s.win(((-10.5, 24.0), (0.5, 24.0)), t, 0.95, 1.1, 2.5)
        s.win(((-10.5, 24.0), (0.5, 24.0)), t, 0.95, 3.6, 4.9)
    for t in (0.25, 0.55, 0.85):                           # west gable-end windows (photo 5)
        s.win(((-10.5, 24.0), (-10.5, 15.0)), t, 0.95, 1.1, 2.5)
    s.win(((-10.5, 24.0), (-10.5, 15.0)), 0.35, 0.95, 3.6, 4.9)   # west upper (ladders below)
    s.win(((-10.5, 24.0), (-10.5, 15.0)), 0.65, 0.95, 3.6, 4.9)
    for t, w, h0 in ((0.16, 0.95, 1.1), (0.38, 0.95, 1.1), (0.6, 0.7, 1.5), (0.8, 0.7, 1.5)):
        s.win(((0.5, 15.0), (-10.5, 15.0)), t, w, h0, 2.5)        # south: 2 double-hung + 2 fixed
    s.win(((-1.6, 13.7), (0.5, 13.7)), 0.72, 0.85, 0.3, 2.2, "door")  # south addition flush door
    s.win(((-1.6, 13.7), (0.5, 13.7)), 0.28, 0.6, 1.4, 2.1)           # south addition fixed sash
    for v, h0, h1 in ((15.75, 1.1, 2.5), (22.9, 1.1, 2.5), (17.8, 3.6, 4.9), (22.9, 3.6, 4.9)):
        s.win(((0.5, 15.0), (0.5, 24.0)), (v - 15.0) / 9.0, 0.9, h0, h1)  # east 2 + 2 windows
    s.box(0.5, 1.45, 22.25, 23.55, 3.38, 3.5, "trim")      # east balcony platform
    s.rail(((1.45, 22.25), (1.45, 23.55)), 3.5, 4.35, n=6)
    s.rail(((0.5, 23.55), (1.45, 23.55)), 3.5, 4.35, n=5)
    s.dormer(-5.0, 23.55, "N", 5.3, w=1.3, h=1.25, depth=1.5)  # gambrel dormer, steep slope
    s.rail(((-6.6, 25.55), (-3.4, 25.55)), 0.3, 1.15, n=8)   # porch balustrade
    s.steps(((-6.6, 25.6), (-3.4, 25.6)), 0.5, w=1.5, top=0.3, n=2)
    # === stage 3/5: materials/refinement ===
    s.band(-10.5, 0.5, 15.0, 24.0, 0, 0.35, mat="accent", off=0.05)
    s.chimney(-7.6, 19.5, 7.3, 8.65, 0.55, mat="trim")
    def ladder(u, v, h_top):                               # open runged fire ladder
        for dv in (-0.24, 0.24):
            s.box(u - 0.04, u + 0.04, v + dv - 0.035, v + dv + 0.035, 0.35, h_top, "accent")
        h = 0.65
        while h < h_top:
            s.box(u - 0.035, u + 0.035, v - 0.24, v + 0.24, h, h + 0.06, "accent")
            h += 0.36
    ladder(-10.68, 20.85, 3.55)                            # west ladders below upper windows
    ladder(-10.68, 18.15, 3.55)
    ladder(1.58, 22.9, 3.42)                               # east balcony fire ladder
    s.box(-10.78, -10.5, 19.3, 19.7, 3.65, 4.05, "trim")   # birdhouse between west ladders
    s.pyramid(-10.64, 19.5, 0.2, 0.28, 4.05, 4.3)
    for u in (-8.6, -1.4):                                 # ventilation "noses", N and S
        s.box(u - 0.22, u + 0.22, 24.0, 24.26, 2.85, 3.25, "trim")
        s.box(u - 0.22, u + 0.22, 14.74, 15.0, 2.85, 3.25, "trim")
    for v in (16.8, 22.2):                                 # noses, W
        s.box(-10.76, -10.5, v - 0.22, v + 0.22, 2.85, 3.25, "trim")
    return s

SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 "Eave 5.3 m / total 8.1 m from nomination dimensions and photo proportion.")

if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate",
                      extras={"held": True,
                              "heldReason": "stage-5 fix; pending re-judge; one-of-several merged outline"}))
