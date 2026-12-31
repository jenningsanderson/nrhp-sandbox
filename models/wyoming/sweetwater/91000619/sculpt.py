#!/usr/bin/env python3
"""Evidence: Section 7 + Photos PDF (east/west side views 1986) viewed. 1936 steel
tipple: concrete foundation, riveted steel I-beam superstructure raised above
railbed, sorting/loading housing covered in corrugated metal, rotary dump at
south end, conveyor/shaker/chutes inside; wooden-tipple sandstone foundation
remains east (archaeological, unmodelled). Photos: stepped elevated corrugated
boxes on open steel legs, inclined conveyor gallery, flat/shed roofs, sparse
small square windows, chutes beneath housing. Match: point-in-footprint named
'Reliance Tipple' score 115; outline is whole complex (78 m long), housing
modelled inside it. u across (15 deg), v along length, south dump v=-45.
No arguments; writes candidate.gltf. No generator, no photo textures."""
FOOTPRINTS=[
 {'gersId': '0fd3693e-14cc-4582-8e1e-92380e8f42d2', 'version': 1, 'outline': [[-109.1969702, 41.6683401], [-109.1970893, 41.6683], [-109.1969352, 41.6679721], [-109.1968255, 41.6679948], [-109.1966854, 41.6676686], [-109.1965639, 41.6676913], [-109.1968208, 41.6682669], [-109.1969142, 41.6682355], [-109.1969702, 41.6683401]]},
]
import math, sys
from pathlib import Path
REF = "91000619"; NAME = "Reliance Tipple"; GERS = "0fd3693e-14cc-4582-8e1e-92380e8f42d2"
ANG = 15; EAVE = 9.4; TOTAL = 9.9
WALL = [0.45, 0.38, 0.32, 1]; ROOF = [0.35, 0.3, 0.27, 1]; ACCENT = [0.16, 0.15, 0.14, 1]; TEXTURE = "wood"
ANCHOR = (-109.19685056, 41.66805866)
WKB = "0103000000010000000900000057d2e5289b4c5bc07d0d1c2b8cd544400f79701c9d4c5bc05af5b9da8ad5444099db18969a4c5bc0fa111a1c80d544403561fbc9984c5bc0f4f285da80d5444072265c7e964c5bc076c8282a76d54440c084c080944c5bc070a994e876d544400bcb44b6984c5bc0e93f10c589d544408d47043e9a4c5bc05b43a9bd88d5444057d2e5289b4c5bc07d0d1c2b8cd54440"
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
    def brace_u(u, v0, v1, h0, h1):  # diagonal strip in a u=const plane
        s.B.g.quad("accent", P(s.T(u-0.07, v0), h0), P(s.T(u+0.07, v0), h0),
                   P(s.T(u+0.07, v1), h1), P(s.T(u-0.07, v1), h1))
    def brace_v(v, u0, u1, h0, h1):
        s.B.g.quad("accent", P(s.T(u0, v-0.07), h0), P(s.T(u0, v+0.07), h0),
                   P(s.T(u1, v+0.07), h1), P(s.T(u1, v-0.07), h1))
    # Stage 5 (judge fix): lower, more subdivided/stepped housing inside -- not
    # filling -- the oversize complex outline; open braced steel substructure.
    masses = [(-6, 4, -42, -32, 3.8, 6.8), (-8, 2, -10, 2, 4.2, 8.2),
              (-9, 4, 2, 14, 4.2, 9.4), (-8, 1, 14, 24, 4.6, 8.6),
              (-7, 0, 24, 32, 4.8, 7.8)]
    for u0, u1, v0, v1, h0, h1 in masses:
        s.walls(u0, u1, v0, v1, h0, h1)
        s.box(u0-0.2, u1+0.2, v0-0.2, v1+0.2, h1, h1+0.22, "roof")
        s.band(u0, u1, v0, v1, h0-0.3, h0, "accent", 0.08)  # sill beams
        vs = [v0+0.5+i*3.6 for i in range(int((v1-v0-1)//3.6)+1)]
        if vs[-1] < v1-0.6: vs.append(v1-0.5)
        for u in (u0+0.35, (u0+u1)/2, u1-0.35):  # paired I-beam leg rows
            for v in vs:
                s.column(u, v, 0.35, h0, r=0.17, mat="accent")
                s.box(u-0.42, u+0.42, v-0.42, v+0.42, 0, 0.38, "trim")  # concrete pier
        for u in (u0+0.35, u1-0.35):  # X cross-bracing, both long sides
            for va, vb in zip(vs, vs[1:]):
                brace_u(u, va, vb, 0.4, h0-0.2); brace_u(u, vb, va, 0.4, h0-0.2)
        for v in (vs[0], vs[-1]):  # end bracing
            brace_v(v, u0+0.35, u1-0.35, 0.4, h0-0.2)
            brace_v(v, u1-0.35, u0+0.35, 0.4, h0-0.2)
    s.box(-4, 1, 27, 32.5, 7.8, 9.5, "wall")  # small raised head house (photo)
    s.box(-4.2, 1.2, 26.8, 32.7, 9.5, 9.72, "roof")
    # railbed + twin rails + ties passing beneath the housing
    s.box(-2.6, 0.6, -44, 32, 0, 0.22, "roof")
    for u in (-1.75, -0.25):
        s.box(u-0.07, u+0.07, -44, 32, 0.22, 0.38, "accent")
    for v in range(-43, 32, 3):
        s.box(-2.3, 0.3, v-0.14, v+0.14, 0.2, 0.3, "accent")
    # narrower enclosed inclined conveyor gallery on braced supports
    s.B.g.quad("wall", P(s.T(-2.5, -32), 6.6), P(s.T(0.5, -32), 6.6),
               P(s.T(-1, -10), 8.6), P(s.T(-4, -10), 8.6))       # gallery roof
    s.B.g.quad("wall", P(s.T(-2.5, -32), 4.4), P(s.T(-4, -10), 6.4),
               P(s.T(-4, -10), 8.6), P(s.T(-2.5, -32), 6.6))    # west side
    s.B.g.quad("wall", P(s.T(0.5, -32), 4.4), P(s.T(0.5, -32), 6.6),
               P(s.T(-1, -10), 8.6), P(s.T(-1, -10), 6.4))      # east side
    for v, h in ((-28, 5.0), (-21, 5.7), (-14, 6.3)):
        for u in (-3.2, -0.2):
            s.column(u, v, 0.35, h, r=0.15, mat="accent")
            s.box(u-0.4, u+0.4, v-0.4, v+0.4, 0, 0.38, "trim")
        brace_v(v, -3.2, -0.2, 0.4, h-0.2); brace_v(v, -0.2, -3.2, 0.4, h-0.2)
    # photographed square openings/open bays: two levels, both elevations
    for u0, u1, v0, v1, h0, h1 in masses:
        n = max(2, int((v1-v0)//3.4))
        for side in (u0, u1):
            seg = ((side, v0), (side, v1))
            for i in range(n):
                t = (i+0.5)/n
                s.win(seg, t, 1.25, h1-1.9, h1-0.7, mat="roof")
                if h1-h0 > 3.6:
                    s.win(seg, t, 1.25, h0+0.7, h0+1.9, mat="roof")
        s.win(((u0, v1), (u1, v1)), 0.5, 1.1, h0+0.3, h0+2.3, "door")
        s.win(((u1, v0), (u0, v0)), 0.5, 1.6, h0+0.5, h0+2.4, mat="roof")
    # large loading chutes/hoppers beneath housing, both sides
    for v in (-4, 3, 10, 18):
        for u0, u1 in ((-6.5, -3.5), (0.5, 3.5)):
            s.box(u0, u1, v-1.3, v+1.3, 2.4, 4.4, "accent")
            s.box(u0+0.6, u1-0.6, v-0.8, v+0.8, 1.1, 2.4, "accent")
            s.box(u0+1.0, u1-1.0, v-0.45, v+0.45, 0.45, 1.1, "roof")
    # open rotary-dump south end: frame, dark void, hopper -- not a solid box
    s.box(-4.5, 2.5, -43.5, -42.6, 0.4, 3.8, "roof")
    for u in (-5.5, -1, 3.5):
        s.column(u, -43.2, 0.35, 3.8, r=0.18, mat="accent")
        s.box(u-0.42, u+0.42, -43.6, -42.8, 0, 0.38, "trim")
    brace_v(-43.2, -5.5, 3.5, 0.4, 3.6); brace_v(-43.2, 3.5, -5.5, 0.4, 3.6)
    s.box(-3, 1, -42.5, -40.5, 1.6, 3.8, "accent")  # dump hopper
    s.box(-2.2, 0.2, -42.2, -40.8, 0.6, 1.6, "roof")
    # corrugated coursing bands (no invented roof vents)
    for u0, u1, v0, v1, h0, h1 in masses:
        h = h0+1.1
        while h < h1-0.35:
            s.band(u0, u1, v0, v1, h, h+0.08, "roof", 0.05); h += 1.1
    return s
SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL, "Stage-5 fix: lower subdivided elevated corrugated housing on braced steel legs/piers over railbed; heights from photo proportion, unverified.")
if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate", stage=5, texture_from_stage=3, wall_color_from_stage=3,
                      extras={"stage": 5, "status": "HELD-PENDING-REJUDGE", "heldReason": "stage-3 mean 2.4 HELD complex-partial/too-big; stage-5 fix pending re-judge; wooden-tipple foundation/tailings east unmodelled; anchor unverified; footprint is whole tipple complex outline"}))
