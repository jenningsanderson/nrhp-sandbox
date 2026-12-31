#!/usr/bin/env python3
"""US Post Office, Old--Ripley (00001056) - bespoke hand-sculpted NRHP model, stages 1-3.

Evidence: 1938 brick Colonial Revival post office, 1 story over raised basement, flat built-up roof behind brick parapet with limestone coping (Section 7).
MATCH: score 38.8, dist 1.2 m, area 350.5 m2, margin 11.8 over 116.9 m2 neighbour; footprint main block plus west rear platform matches Section 7.
Frame: u south along east facade, v east (front +v); main block v -1.5..12.9, rear mailing platform to v -10.2. Anchor = footprint ring vertex-mean (sculpt origin),
never the NRHP point. Overture release 2026-12-16.0.
Sculptor only - held awaiting independent judge; no score claimed.
"""
import sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
for _p in [HERE, *HERE.parents]:
    if (_p / "pipeline" / "sculpt_lib.py").exists():
        sys.path.insert(0, str(_p / "pipeline")); sys.path.insert(0, str(_p / "pipeline" / "manual")); break
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model

REF = "00001056"; NAME = "US Post Office, Old--Ripley"; GERS = "a2aacbc6-77b3-4d56-ad7b-e539464449ac"
ANG = -90; EAVE = 6.2; TOTAL = 6.8
U0, U1, V0, V1 = -9.2, 10.2, -1.5, 12.9
WALL = [0.55, 0.32, 0.24, 1]; ROOF = [0.28, 0.27, 0.26, 1]; ACCENT = [0.85, 0.82, 0.72, 1]; TEXTURE = "brick"
ANCHOR = (-88.94941725, 34.731897875)
FOOTPRINTS = [{"gersId": GERS, "version": 4, "outline": [[-88.949429, 34.731806], [-88.949276, 34.731807], [-88.949278, 34.731981], [-88.949434, 34.73198], [-88.949434, 34.731942], [-88.949529, 34.731941], [-88.949529, 34.731863], [-88.949429, 34.731863], [-88.949429, 34.731806]]}]
WKB = "01030000000100000009000000ef37da71c33c56c01f82aad1ab5d41402cb81ff0c03c56c0f0fd0ddaab5d4140fd3383f8c03c56c08d25ac8db15d414078edd286c33c56c0bda94885b15d414078edd286c33c56c0cf488446b05d4140a1664815c53c56c0ffcc203eb05d4140a1664815c53c56c08313d1afad5d4140ef37da71c33c56c08313d1afad5d4140ef37da71c33c56c01f82aad1ab5d4140"
PTS = footprint_from_wkb(WKB, ANCHOR[0], ANCHOR[1])
T, _th = uv_transform(ANG)
F = ((U0, V1), (U1, V1)); BK = ((U1, V0), (U0, V0))
LF = ((U0, V0), (U0, V1)); RT = ((U1, V1), (U1, V0))

def build():
    s = UVSculptor(PTS, T, _th)

    # Stage 1: footprint lock + massing (main block + rear platform)
    s.walls(U0, U1, V0, V1, 0, EAVE)
    s.walls(-4.8, 3.9, -10.2, V0, 0, 3.4)          # rear mailing vestibule/platform
    s.band(U0, U1, V0, V1, EAVE-0.15, EAVE+0.55, mat='wall')   # parapet
    s.box(U0+0.3, U1-0.3, V0+0.3, V1-0.3, EAVE+0.1, EAVE+0.35, mat='roof')
    s.box(-4.8, 3.9, -10.6, V0, 3.4, 3.65, mat='roof')         # loading canopy


    # Stage 2: openings/features (5-bay east facade)
    for t in (0.14, 0.32, 0.68, 0.86):
        s.win(F, t, 1.3, 2.2, 4.9)
    s.win(F, 0.5, 1.5, 0.9, 3.6, kind='door')
    s.win(F, 0.5, 1.7, 3.75, 4.35)                # 7-light transom
    for t in (0.25, 0.5, 0.75):
        s.win(LF, t, 1.2, 2.2, 4.9); s.win(RT, t, 1.2, 2.2, 4.9)
    s.steps(F, 0.5, w=2.6, top=0.9, n=5)
    s.chimney(-6.5, 0.5, EAVE, EAVE+1.6, w=0.9)


    # Stage 3: materials/refinement (limestone coping, dentil cornice, pilasters)
    s.band(U0, U1, V0, V1, EAVE+0.55, EAVE+0.72, mat='trim')
    s.band(U0, U1, V0, V1, 5.35, 5.6, mat='trim')
    s.band(U0, U1, V0, V1, 0.85, 1.05, mat='trim')  # watertable
    for du in (-1.15, 1.15):
        s.box(0.5+du-0.14, 0.5+du+0.14, V1, V1+0.22, 0.9, 4.5, mat='trim')
    s.box(-0.9, 1.9, V1, V1+0.3, 4.5, 4.72, mat='trim')

    return s

SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 "1 story over raised basement, flat roof behind parapet; height from photo proportion", photo_credit="NRHP nomination Photos PDF")

def main():
    print(write_model(SPEC, build().B.g, HERE, "candidate"))

if __name__ == "__main__":
    main()
