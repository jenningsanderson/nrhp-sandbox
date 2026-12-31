#!/usr/bin/env python3
"""Simmons House (100005035) - bespoke hand-sculpted NRHP model, stage 5 fix.

Evidence: NPS nomination not digitized (placeholder PDFs); substitute nomination from MDAH (apps.mdah.ms.gov/nom/prop/30754.pdf) read instead, labelled honestly.
MATCH: score 120, NRHP point in footprint with polygon overlap, area 251.2 m2. Outline fits west main block plus rear wing east on south side. Wikipedia coordinates about 85 m off; NRHP point in footprint is correct.
Frame: u north along west front, v west (front +v); rear wing east (v to -12.3) on south (u<0) side. Anchor = footprint ring vertex-mean (sculpt origin),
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

REF = "100005035"; NAME = "Simmons House"; GERS = "592077e5-35f7-402b-9162-e02d45530a0e"
ANG = 90; EAVE = 7.6; TOTAL = 10.2
U0, U1, V0, V1 = -8.2, 6.2, -1.5, 7.9  # narrowed to footprint proportions
WALL = [0.92, 0.9, 0.84, 1]; ROOF = [0.3, 0.29, 0.28, 1]; ACCENT = [0.25, 0.35, 0.4, 1]; TEXTURE = "clapboard"
ANCHOR = (-89.63124575, 34.14730175)
FOOTPRINTS = [{"gersId": GERS, "version": 4, "outline": [[-89.631307, 34.147368], [-89.631308, 34.14732], [-89.631329, 34.147321], [-89.631332, 34.147218], [-89.631115, 34.147212], [-89.631112, 34.147303], [-89.631233, 34.147306], [-89.63123, 34.147366], [-89.631307, 34.147368]]}]
WKB = "0103000000010000000900000019af7955676856c00c3d62f4dc124140016dab59676856c0fb05bb61db1241400c01c0b1676856c0cb811e6adb124140c53a55be676856c0f7b0170ad8124140f6402b30646856c015cac2d7d71241403e079623646856c025cd1fd3da124140fbc9181f666856c096404aecda12414043908312666856c06b459be3dc12414019af7955676856c00c3d62f4dc124140"
PTS = footprint_from_wkb(WKB, ANCHOR[0], ANCHOR[1])
T, _th = uv_transform(ANG)
F = ((U0, V1), (U1, V1)); BK = ((U1, V0), (U0, V0))
LF = ((U0, V0), (U0, V1)); RT = ((U1, V1), (U1, V0))

def build():
    s = UVSculptor(PTS, T, _th)

    # Massing: I-house main block, rear wing, kitchen, portico massing
    s.walls(U0, U1, V0, V1, 0.6, EAVE)
    s.roof_gable(U0, U1, V0, V1, EAVE, TOTAL, axis='u', over=0.45)
    s.walls(-8.8, -0.5, -9.5, V0, 0.6, 6.8)         # 2-story rear (east) wing, narrowed
    s.roof_gable(-8.8, -0.5, -9.5, V0, 6.8, 8.9, axis='v', over=0.35)
    s.walls(-8.2, -1.8, -12.3, -9.5, 0.6, 3.6, mat='roof')  # 1-story BRICK kitchen
    s.roof_gable(-8.2, -1.8, -12.3, -9.5, 3.6, 4.9, axis='v', over=0.3)
    # north double-tier porch (north gable end, +u)
    s.box(U1, U1+1.9, -0.5, 5.5, 3.7, 3.95, mat='trim')
    s.roof_shed_u(U1-0.2, U1+2.1, -0.7, 5.7, 7.3, 6.7)
    for v in (-0.2, 2.5, 5.2):
        s.column(U1+1.65, v, 0.6, 3.7, r=0.13)
        s.column(U1+1.65, v, 3.95, 6.85, r=0.12)
    s.rail(((U1+1.65, -0.2), (U1+1.65, 5.2)), 3.95, 4.8, n=9)
    # south enclosed porch (south end, within footprint u>=-9.9)
    s.walls(-9.9, U0, 0.5, 6.0, 0.6, 3.5)
    s.roof_shed_u(-10.1, U0+0.2, 0.3, 6.2, 3.9, 4.5)
    # 2-story tetrastyle portico, west front, equal column spacing
    s.box(-4.8, 2.8, V1, V1+2.5, 3.85, 4.1, mat='trim')
    s.roof_gable(-4.8, 2.8, V1-0.2, V1+2.7, 7.9, 9.3, axis='v', over=0.25)
    for u in (-4.3, -2.2, -0.1, 2.0):
        s.column(u, V1+2.25, 0.6, 3.85, r=0.17)
        s.column(u, V1+2.25, 4.1, 7.9, r=0.16)


    # Openings: paired floor-length windows, entries, balcony door
    for t in (0.16, 0.84):
        for dt in (-0.035, 0.035):
            s.win(F, t+dt, 0.85, 1.0, 3.5)
            s.win(F, t+dt, 0.85, 4.3, 6.9)
    s.win(F, 0.5, 1.5, 0.7, 3.5, kind='door')
    s.win(F, 0.5, 1.3, 4.3, 6.9, kind='door')       # upper door to balcony
    for seg in (LF, RT):
        for t in (0.35, 0.65):
            s.win(seg, t, 0.95, 1.2, 3.4); s.win(seg, t, 0.95, 4.4, 6.8)
        s.win(seg, 0.5, 0.85, 8.35, 9.2, kind='disc')  # jigsaw gable ventilator
    SP = ((-9.9, 0.5), (-9.9, 6.0))  # enclosed south porch glazing
    for t in (0.25, 0.55, 0.85):
        s.win(SP, t, 1.0, 1.2, 3.1)
    WING_S = ((-8.8, -9.5), (-8.8, V0))
    for t in (0.25, 0.55, 0.85):
        s.win(WING_S, t, 0.95, 1.2, 3.2); s.win(WING_S, t, 0.95, 4.2, 6.2)
    s.steps(F, 0.5, w=2.4, top=0.65, n=4)


    # Materials/detail: bracketed frieze, balcony, piers
    s.band(U0, U1, V0, V1, EAVE-0.45, EAVE-0.08, mat='trim')
    s.brackets(F, EAVE-0.08, n=11)
    s.box(-2.3, 0.1, V1, V1+1.1, 4.05, 4.22, mat='trim')   # cantilevered balcony
    s.rail(((-2.3, V1+1.05), (0.1, V1+1.05)), 4.22, 5.05, n=7)
    for u in (-8.5, -4, 1, 6.5):
        s.box(u-0.3, u+0.3, V1-0.6, V1, 0, 0.65, mat='wall')

    return s

SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 "2-story I-house, side-gabled; footprint height 4.82 m is ML partial, photo/nomination proportion used", photo_credit="MDAH nomination PDF (NPS not digitized)")

def main():
    print(write_model(SPEC, build().B.g, HERE, "candidate"))

if __name__ == "__main__":
    main()
