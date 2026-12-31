#!/usr/bin/env python3
"""Covington County Courthouse (91001894) - bespoke hand-sculpted NRHP model, stage 5 fix.

Evidence: 1907 Classical Revival courthouse, orange brick, limestone/pressed-metal trim, 2.5 stories over rusticated base, central drum (courtroom) between front/rear blocks, hipped asphalt roof throughout (Section 7).
MATCH: score 90, NRHP point in footprint, area 934.6 m2, 16-vertex H-plan outline with central drum matches Section 7.
Frame: u NE (front +u end), v NW; width v -18.8..5.0, drum protrudes NW to v 8.9, portico to u 15. Anchor = footprint ring vertex-mean (sculpt origin),
never the NRHP point. Overture release 2026-12-16.0.
Stage 5 fix addressing independent judge largest discrepancy; held awaiting re-judge, no new score claimed.
"""
import math, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
for _p in [HERE, *HERE.parents]:
    if (_p / "pipeline" / "sculpt_lib.py").exists():
        sys.path.insert(0, str(_p / "pipeline")); sys.path.insert(0, str(_p / "pipeline" / "manual")); break
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model

REF = "91001894"; NAME = "Covington County Courthouse"; GERS = "2f3a3d2a-fec7-4037-8c51-0b5f568ef903"
ANG = 51; EAVE = 11.0; TOTAL = 13.5
U0, U1, V0, V1 = -22.7, 10.6, -18.8, 5.0
WALL = [0.72, 0.38, 0.2, 1]; ROOF = [0.3, 0.29, 0.28, 1]; ACCENT = [0.15, 0.2, 0.24, 1]; TEXTURE = "brick"
ANCHOR = (-89.55658508666667, 31.643738793333334)
FOOTPRINTS = [{"gersId": GERS, "version": 4, "outline": [[-89.5564892, 31.6438178], [-89.5565723, 31.6438744], [-89.5566389, 31.6438035], [-89.5565976, 31.6437753], [-89.5566297, 31.6437769], [-89.5566746, 31.6437573], [-89.5566902, 31.6437269], [-89.5566792, 31.6436613], [-89.5567397, 31.6437025], [-89.5568098, 31.6436279], [-89.5565812, 31.643472], [-89.5563611, 31.6437061], [-89.556435, 31.6437565], [-89.5564048, 31.6437885], [-89.556473, 31.643835], [-89.5564892, 31.6438178]]}]
WKB = "01030000000100000010000000f1a4e0849d6356c02a954b3ed1a43f4002976ce19e6356c04cbbe2f3d4a43f409ccbc3f89f6356c0e38c614ed0a43f400e428a4b9f6356c0fc784375cea43f40de5e2dd29f6356c0966b1b90cea43f40e360808ea06356c0af0f4647cda43f403dc0eecfa06356c0330e3f49cba43f404397cba1a06356c06b33a9fcc6a43f40a1f88c9fa16356c07bdae1afc9a43f40e84592c5a26356c00c4b4dccc4a43f4061e4c0069f6356c047e4bb94baa43f401051966b9b6356c057bc47ecc9a43f4062d68ba19c6356c06116da39cda43f4098d5e0229c6356c0780ab952cfa43f40d906ee409d6356c02905dd5ed2a43f40f1a4e0849d6356c02a954b3ed1a43f40"
PTS = footprint_from_wkb(WKB, ANCHOR[0], ANCHOR[1])
T, _th = uv_transform(ANG)
F = ((U0, V1), (U1, V1)); BK = ((U1, V0), (U0, V0))
LF = ((U0, V0), (U0, V1)); RT = ((U1, V1), (U1, V0))

def build():
    s = UVSculptor(PTS, T, _th)
    # H-plan from footprint: front/rear end blocks, recessed central block,
    # semicircular drums FLUSH-ish within recesses (not cylinders outside a slab).
    # Plan area: ends 2x(7.6x23.8)=362 + centre 18.5x17.2=318 + drums ~28 = ~708 m2
    # walls inside 934.6 m2 footprint incl. portico/recesses; no filled rectangle.
    s.walls(3.0, U1, V0, V1, 0, EAVE)               # front (NE) block
    s.walls(U0, -15.5, V0, V1, 0, EAVE)             # rear (SW) block
    s.walls(-15.5, 3.0, -15.5, 1.7, 0, EAVE)        # recessed central block
    s.roof_hip(3.0, U1, V0, V1, EAVE, TOTAL, inset=3.4, over=0.5)
    s.roof_hip(U0, -15.5, V0, V1, EAVE, TOTAL, inset=3.4, over=0.5)
    s.roof_hip(-15.5, 3.0, -15.5, 1.7, EAVE, TOTAL-0.3, inset=4.2, over=0.4)
    # semicircular drums: prism arc points, 7 bays of windows each
    for cv, sgn in ((1.7, 1), (-15.5, -1)):
        cu, r = -6.25, 3.0
        pts = [(cu + r*math.cos(math.pi*i/12), cv + sgn*r*math.sin(math.pi*i/12))
               for i in range(13)]
        s.prism(pts, 0, EAVE)
        s.cone(cu, cv, r+0.35, EAVE, TOTAL-0.5, seg=16)  # hipped drum roof
        for k in range(7):  # seven drum bays, lower arch + upper elongated
            a = math.pi*(k+0.5)/7
            px, py = cu + r*math.cos(a), cv + sgn*r*math.sin(a)
            tx, ty = -math.sin(a), sgn*math.cos(a)
            seg = ((px-tx*0.7, py-ty*0.7), (px+tx*0.7, py+ty*0.7))
            s.win(seg, 0.5, 0.85, 1.6, 4.6, kind='arch')
            s.win(seg, 0.5, 0.85, 6.2, 9.9)
    # tetrastyle portico, NE front (u max end), upper level
    s.box(U1, 15.0, -9.8, -1.6, 5.6, 5.9, mat='trim')
    s.box(U1-0.2, 15.2, -10.1, -1.3, 10.6, 11.15, mat='trim')
    for v in (-9.2, -6.9, -4.6, -2.3):
        s.column(14.55, v, 5.9, 10.6, r=0.34)
        s.box(14.2, 14.9, v-0.35, v+0.35, 0, 5.6, mat='wall')

    # Openings: front 5-part, recessed-bay + end-block side windows, rear centre
    FF = ((U1, V1), (U1, V0))
    for t in (0.10, 0.24, 0.76, 0.90):
        s.win(FF, t, 1.35, 1.6, 4.6, kind='arch')
        s.win(FF, t, 1.35, 6.4, 9.9)
    for t in (0.42, 0.5, 0.58):
        s.win(FF, t, 1.5, 1.2, 5.2, kind='arch')    # arcaded loggia
        s.win(FF, t, 1.4, 6.4, 9.9)
        s.win(FF, t, 0.85, 10.15, 11.0, kind='disc')
    s.win(FF, 0.5, 1.9, 0, 3.6, kind='door')
    for seg in (((3.0, V1), (U1, V1)), ((U0, V1), (-15.5, V1)),
                ((U1, V0), (3.0, V0)), ((-15.5, V0), (U0, V0))):
        s.win(seg, 0.5, 1.3, 1.6, 4.6, kind='arch')
        s.win(seg, 0.5, 1.3, 6.4, 9.9)
    for seg in (((-15.5, 1.7), (3.0, 1.7)), ((3.0, -15.5), (-15.5, -15.5))):
        for t in (0.1, 0.9):                        # recessed-bay windows
            s.win(seg, t, 1.25, 1.6, 4.6, kind='arch')
            s.win(seg, t, 1.25, 6.4, 9.9)
    BKF = ((U0, V0), (U0, V1))
    for t in (0.16, 0.34, 0.5, 0.66, 0.84):
        s.win(BKF, t, 1.35, 1.6, 4.6, kind='arch')
        s.win(BKF, t, 1.35, 6.4, 9.9)
    for t in (0.38, 0.5, 0.62):                     # rear 3-bay centre pilasters
        v = V0 + t*(V1-V0)
        s.box(U0-0.16, U0+0.05, v-0.22, v+0.22, 0, EAVE-0.6, mat='trim')
    s.steps(FF, 0.5, w=4.2, top=0.9, n=5)
    s.steps(BKF, 0.5, w=3.4, top=0.9, n=5)          # rear centre steps

    # Materials/detail: entablature + rusticated base per block, balustrade
    for a, b, c, d in ((3.0, U1, V0, V1), (U0, -15.5, V0, V1), (-15.5, 3.0, -15.5, 1.7)):
        s.band(a, b, c, d, EAVE-0.65, EAVE-0.1, mat='trim')
        s.band(a, b, c, d, 0, 1.25, mat='roof')
        s.band(a, b, c, d, 5.35, 5.65, mat='trim')
    s.rail(((14.9, -9.8), (14.9, -1.6)), 5.9, 6.85, n=11)

    return s

SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 "2.5 stories over rusticated base, hipped roof; footprint ML h 8.98, photo proportion", photo_credit="NRHP nomination Photos PDF")

def main():
    print(write_model(SPEC, build().B.g, HERE, "candidate"))

if __name__ == "__main__":
    main()
