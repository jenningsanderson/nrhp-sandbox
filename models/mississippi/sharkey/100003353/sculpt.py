#!/usr/bin/env python3
"""Georgianna (100003353) - bespoke hand-sculpted NRHP model, stage 5 fix.

Evidence: c.1850 2.5-story raised planter cottage, south-facing: brick first-floor pens about 20 ft wide x 34 ft deep each side of open center passage, sawn heavy-timber second floor with horizontal battens, transverse gable roof now corrugated tin (Section 7).
MATCH: campus/tract polygon overlap (score 30); only 2 footprints within 220 m. Chosen southern, larger footprint (136.5 m2, h 3.41) as the house; northern 103.3 m2 footprint judged a former slave dwelling (two stood on site per Delta Magazine). ML footprint is smaller than documented plan (pens+passage about 15 m wide) - partial capture flagged.
Frame: u WSW across south front, v SSE (front +v, gallery beyond v1); footprint smaller than documented plan, flagged. Anchor = footprint ring vertex-mean (sculpt origin),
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

REF = "100003353"; NAME = "Georgianna"; GERS = "e82737ca-4559-489e-aaa6-5ba2ac95a57a"
ANG = -165; EAVE = 7.2; TOTAL = 9.6
U0, U1, V0, V1 = -7.3, 7.3, -5.2, 5.2  # documented pens+passage plan (footprint undersize, flagged)
WALL = [0.88, 0.84, 0.76, 1]; ROOF = [0.46, 0.48, 0.49, 1]; ACCENT = [0.52, 0.3, 0.22, 1]; TEXTURE = "clapboard"
ANCHOR = (-90.952935725, 32.791487975)
FOOTPRINTS = [{"gersId": GERS, "version": 4, "outline": [[-90.9528941, 32.7915536], [-90.9530106, 32.7915277], [-90.9529774, 32.7914223], [-90.9528608, 32.7914483], [-90.9528941, 32.7915536]]}]
WKB = "0103000000010000000500000049038937fcbc56c0fa83dca05165404072ef2b20febc56c066b098c750654040efb4eb94fdbc56c09de96f534d654040fc68ddabfbbc56c0c67c8a2d4e65404049038937fcbc56c0fa83dca051654040"
PTS = footprint_from_wkb(WKB, ANCHOR[0], ANCHOR[1])
T, _th = uv_transform(ANG)
F = ((U0, V1), (U1, V1)); BK = ((U1, V0), (U0, V0))
LF = ((U0, V0), (U0, V1)); RT = ((U1, V1), (U1, V0))

def build():
    s = UVSculptor(PTS, T, _th)

    # Massing: brick ground floor pens + timber upper floor + transverse gable
    # brick pens either side of OPEN centre passage (no ground-floor front door)
    s.walls(U0, -1.2, V0, V1, 0, 3.1, mat='accent')
    s.walls(1.2, U1, V0, V1, 0, 3.1, mat='accent')
    s.box(-0.8, 0.8, V0, V0+1.4, 0, 2.2, mat='accent')  # brick cistern, passage north end
    s.walls(U0, U1, V0, V1, 3.1, EAVE)              # heavy-timber upper floor
    s.roof_gable(U0, U1, V0, V1, EAVE, TOTAL, axis='u', over=0.5)
    # undercut 2-story south gallery, roof integrated with main slope
    s.box(U0-0.2, U1+0.2, V1, V1+3.4, 3.05, 3.3, mat='wall')
    s.shed_v_step = 30
    s.roof_shed_v(U0, U1, V1-0.2, V1+3.6, EAVE-0.05, EAVE-0.65)  # continuation of main slope
    for u in (-6.9, -3.45, 0, 3.45, 6.9):
        s.column(u, V1+3.25, 0, 3.05, r=0.11, mat='wall')
        s.column(u, V1+3.25, 3.3, EAVE-0.55, r=0.10, mat='wall')
    # north gabled porch over passage only: ground floor OPEN (posts, no walls)
    s.box(-1.7, 1.7, V0-2.2, V0, 3.05, 3.3, mat='wall')
    s.roof_gable(-1.6, 1.6, V0-2.2, V0, 6.4, 7.6, axis='v', over=0.3)
    for u in (-1.45, 1.45):
        s.column(u, V0-2.05, 0, 3.05, r=0.10, mat='wall')
        s.column(u, V0-2.05, 3.3, 6.4, r=0.10, mat='wall')


    # Openings: 3-bay front, side bays, gable windows, center passage
    for t in (0.18, 0.82):  # regular pen bays; sash removed, dark openings
        s.win(F, t, 1.1, 3.9, 6.3, mat='roof')
        s.win(F, t, 1.1, 0.9, 2.7, mat='roof')
    # second-floor passage doors with sidelights/transoms, both ends
    for seg in (F, BK):
        s.win(seg, 0.5, 1.3, 3.3, 6.2, kind='door')
        s.win(seg, 0.5, 2.5, 6.25, 6.7, mat='roof')
        for dt in (-0.085, 0.085):
            s.win(seg, 0.5+dt, 0.5, 3.9, 6.2, mat='roof')
    for t in (0.22, 0.5, 0.78):
        s.win(LF, t, 1.05, 3.9, 6.3, mat='roof'); s.win(RT, t, 1.05, 3.9, 6.3, mat='roof')
        s.win(LF, t, 1.05, 0.9, 2.7, mat='roof'); s.win(RT, t, 1.05, 0.9, 2.7, mat='roof')
    for seg in (LF, RT):
        s.win(seg, 0.38, 0.9, 7.7, 9.0, mat='roof'); s.win(seg, 0.62, 0.9, 7.7, 9.0, mat='roof')


    # Materials/detail: floor band, gallery rail suggestion, weathered trim
    s.band(U0, U1, V0, V1, 3.0, 3.25, mat='trim')
    for h in (3.85, 4.45, 5.05, 5.65, 6.25, 6.85):  # horizontal timber battens
        s.band(U0, U1, V0, V1, h, h+0.09, mat='trim', off=0.04)
    s.rail(((U0, V1+3.25), (U1, V1+3.25)), 3.3, 4.25, n=17)

    return s

SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 "2.5-story raised cottage; brick first floor, timber second floor, transverse gable; photo proportion", photo_credit="NRHP nomination Photos PDF")

def main():
    print(write_model(SPEC, build().B.g, HERE, "candidate"))

if __name__ == "__main__":
    main()
