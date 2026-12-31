#!/usr/bin/env python3
"""U.S. Post Office, Carthage (83000956) - bespoke hand-sculpted NRHP model, stage 5 fix.

Evidence: 1939 brick Colonial Revival/Art Deco post office, 1 story over raised basement with areaway, granite steps, limestone frieze/cornice, hipped slate roof over lobby and flat roof over work area, square cupola over central bay (Section 7).
MATCH: score 43.7, dist 13.4 m, area 326.7 m2, Overture name "Carthage Post Office", margin 18.7; huge merged neighbours (3103 m2, 1599 m2) rejected. Outline about 17.6x18.5 m NW of NRHP point.
Frame: u south along east facade, v east (front +v to N. Pearl St.). Anchor = footprint ring vertex-mean (sculpt origin),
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

REF = "83000956"; NAME = "U.S. Post Office, Carthage"; GERS = "1dc04cc0-ba8c-4bae-bbd4-28837733d318"
ANG = -90; EAVE = 5.8; TOTAL = 10.6
U0, U1, V0, V1 = -9.25, 9.25, -8.8, 8.8
WALL = [0.68, 0.48, 0.34, 1]; ROOF = [0.4, 0.44, 0.47, 1]; ACCENT = [0.15, 0.2, 0.24, 1]; TEXTURE = "brick"
ANCHOR = (-89.5348, 32.737892724999995)
FOOTPRINTS = [{"gersId": GERS, "version": 4, "outline": [[-89.5347088, 32.737807], [-89.5347034, 32.7379742], [-89.5348912, 32.7379785], [-89.5348966, 32.7378112], [-89.5347088, 32.737807]]}]
WKB = "010300000001000000050000008a3842ab386256c043e1b375705e4040d7039c94386256c0582547f0755e4040c4ba4ca83b6256c058535914765e404076eff2be3b6256c0af4fef98705e40408a3842ab386256c043e1b375705e4040"
PTS = footprint_from_wkb(WKB, ANCHOR[0], ANCHOR[1])
T, _th = uv_transform(ANG)
F = ((U0, V1), (U1, V1)); BK = ((U1, V0), (U0, V0))
LF = ((U0, V0), (U0, V1)); RT = ((U1, V1), (U1, V0))

def build():
    s = UVSculptor(PTS, T, _th)

    # Massing: main block, hipped roof, cupola, rear vestibule
    s.walls(U0, U1, V0, V1, 0, EAVE)
    s.roof_hip(U0, U1, 0.5, V1, EAVE, 8.0, inset=3.6, over=0.4)  # hip over LOBBY only
    s.box(U0+0.25, U1-0.25, V0+0.25, 0.7, EAVE+0.05, EAVE+0.3, mat='roof')  # flat work-area roof
    s.band(U0, U1, V0, 0.5, EAVE, EAVE+0.55, mat='wall')  # work-area parapet
    s.band(U0, U1, V0, 0.5, EAVE+0.55, EAVE+0.7, mat='trim')
    s.walls(-1.5, 1.5, 1.2, 4.2, 7.0, 9.5)          # square cupola over lobby
    s.pyramid(0, 2.7, 1.85, 1.85, 9.5, TOTAL)
    s.walls(-3.2, 3.2, V0-2.4, V0, 0, 3.6)          # rear loading vestibule
    s.box(-3.2, 3.2, V0-2.7, V0, 3.6, 3.85, mat='roof')


    # Openings: 5-bay facade, triple-hung windows, side bays
    for t in (0.13, 0.31, 0.69, 0.87):
        s.win(F, t, 1.25, 1.7, 4.8)
    s.win(F, 0.5, 1.6, 0.9, 3.7, kind='door')
    s.win(F, 0.5, 1.9, 3.85, 4.6)                   # eagle transom grille
    for seg in (LF, RT):
        for t in (0.16, 0.39, 0.61, 0.84):
            s.win(seg, t, 1.2, 1.7, 4.8)
    for t in (0.25, 0.5, 0.75):
        s.win(BK, t, 1.1, 1.8, 4.4)
    s.steps(F, 0.5, w=3.0, top=0.9, n=5)
    for u in (-2.6, 2.6):
        s.column(u, V1+1.5, 0, 3.1, r=0.07, mat='trim')   # lamp standards
        s.box(u-0.22, u+0.22, V1+1.28, V1+1.72, 3.1, 3.55, mat='trim')


    # Materials/detail: limestone frieze/cornice, watertable, cupola vents
    s.band(U0, U1, V0, V1, 5.15, 5.55, mat='trim')
    s.band(U0, U1, V0, V1, 0.8, 1.0, mat='trim')
    s.band(U0, U1, V0, V1, 1.42, 1.66, mat='trim')  # limestone sill panels
    for t in (0.13, 0.31, 0.69, 0.87):              # triple-hung 6/6/6 divisions
        u = U0 + t*(U1-U0)
        for h in (2.72, 3.76):
            s.box(u-0.62, u+0.62, V1+0.02, V1+0.16, h, h+0.1, mat='trim')
        s.win(F, t, 0.9, 0.18, 0.72)                # basement/areaway windows
    for seg in (LF, RT):
        for t in (0.16, 0.39, 0.61, 0.84):
            s.win(seg, t, 0.9, 0.18, 0.72)
    CF = ((-1.5, 4.2), (1.5, 4.2))
    s.win(CF, 0.5, 1.5, 8.2, 9.25)
    s.box(-0.05, 0.05, 2.65, 2.75, TOTAL, TOTAL+0.85, mat='trim')  # weathervane

    return s

SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 "1 story over raised basement, hipped slate roof, square cupola; photo proportion", photo_credit="NRHP nomination Photos PDF")

def main():
    print(write_model(SPEC, build().B.g, HERE, "candidate"))

if __name__ == "__main__":
    main()
