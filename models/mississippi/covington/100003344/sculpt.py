#!/usr/bin/env python3
"""Carver Central High School (100003344) - bespoke hand-sculpted NRHP model, stage 5 fix.

Evidence: 7-building Equalization-era campus (1954-c.1965); modelled building is Main Hall / former high school (1957), just north of J.R. Todd elementary at a slight angle (Section 7 layout).
MATCH: campus polygon overlap (score 30, no point score); identity by Section 7 layout: northernmost long building at slight angle to Todd elementary (70a04f91). Footprint 1180.9 m2 appears merged with the perpendicular hall behind; annex wing flagged.
Frame: u SW along Main Hall (library at +u south end), v SE (east facade +v); merged annex wing behind (v to 17) not modelled as Main Hall. Anchor = footprint ring vertex-mean (sculpt origin),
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

REF = "100003344"; NAME = "Carver Central High School"; GERS = "57b7f573-d181-4439-be9c-9fa6b8787fe6"
ANG = -136; EAVE = 4.2; TOTAL = 6.4
U0, U1, V0, V1 = -34, 26, -11, 0
WALL = [0.58, 0.3, 0.22, 1]; ROOF = [0.38, 0.38, 0.4, 1]; ACCENT = [0.13, 0.19, 0.23, 1]; TEXTURE = "brick"
ANCHOR = (-89.56481261818182, 31.647313863636363)
FOOTPRINTS = [{"gersId": GERS, "version": 5, "outline": [[-89.5646481, 31.6475908], [-89.5647376, 31.6476323], [-89.5649012, 31.6473767], [-89.5650414, 31.6471576], [-89.5649683, 31.6471237], [-89.5649477, 31.6471558], [-89.5649277, 31.6471465], [-89.5648184, 31.6470959], [-89.5646835, 31.6473067], [-89.5647066, 31.6473174], [-89.5645583, 31.6475491], [-89.5646481, 31.6475908]]}]
WKB = "0103000000010000000c000000e8cfc831236456c0c330bb82c8a53f4094b42ca9246456c05155fc3acba53f4027de5c57276456c041b1ba7abaa53f40b57867a3296456c09c5bd71eaca53f40b6f1cc70286456c06ef717e6a9a53f40d4dc651a286456c0ae6aa400aca53f40b00683c6276456c08b389d64aba53f40750b13fc256456c02de0af13a8a53f40d04543c6236456c050fb52e4b5a53f4076b52627246456c0ba21d797b6a53f40ddcb22b9216456c0e20d1fc7c5a53f40e8cfc831236456c0c330bb82c8a53f40"
PTS = footprint_from_wkb(WKB, ANCHOR[0], ANCHOR[1])
T, _th = uv_transform(ANG)
F = ((U0, V1), (U1, V1)); BK = ((U1, V0), (U0, V0))
LF = ((U0, V0), (U0, V1)); RT = ((U1, V1), (U1, V0))

def build():
    s = UVSculptor(PTS, T, _th)

    # Massing: Main Hall bar + raised library section at south (+u) end
    s.walls(U0, U1, V0, V1, 0, EAVE)
    s.box(U0-0.3, U1+0.3, V0-0.3, V1+0.3, EAVE, EAVE+0.35, mat='roof')
    s.walls(16, U1, V0-1.2, V1+1.2, 0, 5.6)         # projecting library section
    s.roof_shed_u(16, U1, V0-1.2, V1+1.2, 5.6, TOTAL)  # reverse-shed raised roof


    # Openings: paired groups of 3 windows, continuous sill, entrances
    for i in range(9):
        uc = -30 + i * 5.2
        if uc > 12: continue
        for du in (-1.25, 0, 1.25):  # paired triples, near-continuous glazing
            t = (uc + du - U0) / (U1 - U0)
            s.win(F, t, 1.1, 1.35, 3.55)
            s.win(BK, 1 - t, 1.1, 1.35, 3.55)
    LIB = ((16, V1+1.2), (U1, V1+1.2))
    for t in (0.22, 0.5, 0.78):
        s.win(LIB, t, 2.3, 1.35, 4.3)               # library window wall
    s.win(RT, 0.5, 1.8, 0, 3.0, kind='door')        # south end entrance
    s.win(LF, 0.5, 1.8, 0, 3.0, kind='door')        # north end entrance
    s.win(BK, 0.5, 1.8, 0, 3.0, kind='door')        # center west entrance


    # Materials/detail: concrete sill band, coping, entrance canopy
    s.band(U0, U1, V0, V1, 1.18, 1.38, mat='trim')  # continuous concrete sill
    s.band(U0, U1, V0, V1, 3.55, 3.72, mat='trim')  # continuous head band
    s.band(U0, U1, V0, V1, EAVE-0.18, EAVE+0.05, mat='trim')
    s.box(U1, U1+2.2, -7.6, -3.4, 3.25, 3.48, mat='roof')  # south entrance canopy
    for v in (-7.3, -3.7):
        s.column(U1+1.9, v, 0, 3.25, r=0.09)
    # covered walk along east facade (Section 7: walks connect all buildings)
    s.box(-32, 16, V1, V1+1.7, 3.02, 3.2, mat='roof')
    for i in range(9):
        s.column(-30 + i*5.2, V1+1.45, 0, 3.02, r=0.08)

    return s

SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 "1-story Main Hall; raised library roof at south end; photo proportion", photo_credit="NRHP nomination Photos PDF")

def main():
    print(write_model(SPEC, build().B.g, HERE, "candidate"))

if __name__ == "__main__":
    main()
