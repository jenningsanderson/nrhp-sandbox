#!/usr/bin/env python3
"""Wood Home for Boys (84002448) - bespoke hand-sculpted NRHP model, stage 5 fix.

Evidence: 1914 Wood Hall: 2-story brick Italianate vernacular on raised basement, 3x7 bays, originally double-hipped roof modified at east end into 2-story gabled portico (c.1936) with 4 large square columns (Section 7).
MATCH: score 34.1, dist 5.9 m, area 292.9 m2, huge margin; outline 25.4x11.5 m rectangle, long axis E-W, main entrance east end.
Frame: u south across east front, v east (portico at +v end); long axis E-W, 7-bay south elevation is LF side. Anchor = footprint ring vertex-mean (sculpt origin),
never the NRHP point. Overture release 2026-12-16.0.
Stage 5 fix addressing independent judge largest discrepancy; held awaiting re-judge, no new score claimed.
"""
import sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
for _p in [HERE, *HERE.parents]:
    if (_p / "pipeline" / "sculpt_lib.py").exists():
        sys.path.insert(0, str(_p / "pipeline")); sys.path.insert(0, str(_p / "pipeline" / "manual")); break
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model

REF = "84002448"; NAME = "Wood Home for Boys"; GERS = "1cb48de1-4fde-42c2-bd62-43599ad47ce4"
ANG = -90; EAVE = 8.6; TOTAL = 11.4
U0, U1, V0, V1 = -5.75, 5.75, -12.7, 12.7
WALL = [0.55, 0.3, 0.22, 1]; ROOF = [0.35, 0.34, 0.33, 1]; ACCENT = [0.15, 0.2, 0.24, 1]; TEXTURE = "brick"
ANCHOR = (-89.1256168, 33.545026525)
FOOTPRINTS = [{"gersId": GERS, "version": 4, "outline": [[-89.1254792, 33.5449761], [-89.1254809, 33.54508], [-89.1257544, 33.545077], [-89.1257527, 33.544973], [-89.1254792, 33.5449761]]}]
WKB = "010300000001000000050000000215e9d9074856c0024ddfc6c1c5404073710ae1074856c012da722ec5c5404000d52e5c0c4856c0a1664815c5c540408f780d550c4856c0fc19deacc1c540400215e9d9074856c0024ddfc6c1c54040"
PTS = footprint_from_wkb(WKB, ANCHOR[0], ANCHOR[1])
T, _th = uv_transform(ANG)
F = ((U0, V1), (U1, V1)); BK = ((U1, V0), (U0, V0))
LF = ((U0, V0), (U0, V1)); RT = ((U1, V1), (U1, V0))

def build():
    s = UVSculptor(PTS, T, _th)

    # Massing: main block, double-hipped roof, east portico
    s.walls(U0, U1, V0, V1-2.2, 0, EAVE)
    s.roof_hip(U0, U1, V0, V1-2.2, EAVE, TOTAL, inset=3.6, over=0.45)
    # 2-story gabled portico, east end
    s.box(U0-0.2, U1+0.2, V1-2.2, V1+0.4, 4.35, 4.6, mat='trim')
    s.roof_gable(U0-0.2, U1+0.2, V1-2.4, V1+0.6, 8.75, 10.7, axis='v', over=0.25)
    for u in (-4.6, -1.6, 1.6, 4.6):  # four large SQUARE columns, open between
        s.box(u-0.27, u+0.27, V1-0.08, V1+0.46, 0.8, 4.35, mat='trim')
        s.box(u-0.27, u+0.27, V1-0.08, V1+0.46, 4.6, 8.75, mat='trim')
    s.walls(U0+0.3, U1-0.3, V1-0.85, V1-0.7, 4.6, 8.75)  # enclosed sleeping porch wall
    s.chimney(-2.8, -4.0, 9.4, 11.9, w=0.9)
    s.chimney(2.8, -4.0, 9.4, 11.9, w=0.9)


    # Openings: 7-bay sides, east entry, sleeping-porch casements
    for seg in (LF, RT):
        for i in range(7):
            t = 0.09 + i * 0.135
            s.win(seg, t, 1.0, 1.6, 3.9)
            s.win(seg, t, 1.0, 5.1, 7.9)
    EF = ((U0, V1-2.2), (U1, V1-2.2))
    s.win(EF, 0.5, 1.8, 0.8, 3.9, kind='door')
    for t in (0.18, 0.82):
        s.win(EF, t, 1.05, 1.6, 3.9)
    SP = ((U0+0.3, V1-0.7), (U1-0.3, V1-0.7))
    for t in (0.14, 0.32, 0.5, 0.68, 0.86):
        s.win(SP, t, 1.15, 5.15, 8.25)              # dark casement range behind columns
    # north pedimented entrance (north side = LF, u=U0)
    s.win(LF, 0.5, 1.6, 0.8, 3.9, kind='door')
    s.roof_gable(U0-2.0, U0+0.2, -2.0, 2.0, 4.15, 5.1, axis='u', over=0.2)
    for v in (-1.7, 1.7):
        s.column(U0-1.7, v, 0.8, 4.15, r=0.13)
    s.steps(LF, 0.5, w=2.6, top=0.8, n=4)
    for seg in (LF, RT):                            # lunette ventilators
        s.win(seg, 0.5, 0.95, 7.95, 8.55, kind='disc')
    PF = ((U0, V1+0.6), (U1, V1+0.6))
    s.win(PF, 0.5, 1.15, 9.0, 10.05, kind='disc')   # circular tracery light
    s.steps(EF, 0.5, w=3.2, top=0.8, n=4)


    # Materials/detail: belt courses, modillioned cornice band, lunettes
    s.band(U0, U1, V0, V1-2.2, 4.45, 4.7, mat='trim')
    s.band(U0, U1, V0, V1-2.2, 1.32, 1.55, mat='trim')  # lower belt course
    s.rail(((U0+0.4, V1+0.35), (-1.2, V1+0.35)), 0.85, 1.75, n=7)   # divided stair rails
    s.rail(((1.2, V1+0.35), (U1-0.4, V1+0.35)), 0.85, 1.75, n=7)
    s.band(U0, U1, V0, V1-2.2, EAVE-0.4, EAVE-0.05, mat='trim')
    s.brackets(LF, EAVE-0.05, n=15)
    s.brackets(RT, EAVE-0.05, n=15)

    return s

SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 "2 stories on raised basement, double-hipped roof; photo proportion", photo_credit="NRHP nomination Photos PDF")

def main():
    print(write_model(SPEC, build().B.g, HERE, "candidate"))

if __name__ == "__main__":
    main()
