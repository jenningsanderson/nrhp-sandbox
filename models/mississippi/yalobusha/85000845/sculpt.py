#!/usr/bin/env python3
"""US Post Office--Water Valley (85000845) - bespoke hand-sculpted NRHP model, stage 5 fix.

Evidence: 1924-25 white stucco/painted-brick Neoclassical post office, 1.5-2 stories, partial basement, flat composition roof with parapet, east street facade 3 bays window-door-window, 12/12 windows in recessed arches, outsized Palladian central bay with arched multi-light transom, lanterns, granite steps (Section 7).
MATCH: candidates near wrong NRHP point (about 370 m SW) rejected. Chosen footprint 894a9221 at 501 N. Main / just north of Church St. (parcel frontage check), east edge on Main St. west side; ML footprint merged with neighbours north/west - PO block (14.4 m wide x 22.5 m deep) modelled within it, merged remainder flagged. Also claimed by district 12000158.
Frame: u south along east facade, v east (front +v to Main St.); PO block within merged ML footprint, rest flagged. Anchor = footprint ring vertex-mean (sculpt origin),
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

REF = "85000845"; NAME = "US Post Office--Water Valley"; GERS = "894a9221-4e55-4e8f-9ab8-31f4095c607f"
ANG = -90; EAVE = 6.4; TOTAL = 7.2
U0, U1, V0, V1 = -1.6, 12.8, 1.8, 24.3
WALL = [0.9, 0.88, 0.82, 1]; ROOF = [0.4, 0.39, 0.38, 1]; ACCENT = [0.3, 0.34, 0.38, 1]; TEXTURE = "stucco"
ANCHOR = (-89.6316518875, 34.153911225)
FOOTPRINTS = [{"gersId": GERS, "version": 4, "outline": [[-89.6316436, 34.1538245], [-89.6316438, 34.1537967], [-89.631389, 34.1537957], [-89.6313882, 34.1539256], [-89.6316323, 34.1539266], [-89.6316325, 34.1538855], [-89.631662, 34.1538856], [-89.6316619, 34.1539056], [-89.63173, 34.1539058], [-89.6317297, 34.1539658], [-89.6315677, 34.1539651], [-89.6315674, 34.1540218], [-89.6318313, 34.1540228], [-89.6318316, 34.1539639], [-89.6317592, 34.1539637], [-89.63176, 34.1538249], [-89.6316436, 34.1538245]]}]
WKB = "01030000000100000011000000932e47d96c6856c06a696e85b013414028ee1dda6c6856c0ca5d3a9caf134140778368ad686856c0fae1d693af13414024850daa686856c0330285d5b31341403ae6e1a96c6856c0037ee8ddb3134140cea5b8aa6c6856c010ea2285b2134140100874266d6856c0a5a9f985b213414045a808266d6856c0ec55bf2db3134140bc79aa436e6856c015d56c2fb31341405c5a68426e6856c0ebd9bd26b5134140702dee9a6b6856c0d99cde20b5134140100eac996b6856c07fef80fcb6134140b5858cec6f6856c04f6be404b713414014a5ceed6f6856c0dfa1cd16b51341409ebc23be6e6856c0b5222015b5134140f1ba7ec16e6856c0bd67c988b0134140932e47d96c6856c06a696e85b0134140"
PTS = footprint_from_wkb(WKB, ANCHOR[0], ANCHOR[1])
T, _th = uv_transform(ANG)
F = ((U0, V1), (U1, V1)); BK = ((U1, V0), (U0, V0))
LF = ((U0, V0), (U0, V1)); RT = ((U1, V1), (U1, V0))

def build():
    s = UVSculptor(PTS, T, _th)

    # Massing: PO block within merged footprint, parapet, rear wing step
    s.walls(U0, U1, 8.0, V1, 0, EAVE)
    s.walls(U0+1.2, U1-1.2, V0, 8.0, 0, 4.6)        # lower rear wing, PO-only outline in merged footprint
    s.band(U0, U1, 8.0, V1, EAVE-0.1, EAVE+0.65, mat='wall')
    s.box(U0+0.3, U1-0.3, 8.3, V1-0.3, EAVE+0.05, EAVE+0.3, mat='roof')
    s.box(U0+1.2, U1-1.2, V0, 8.0, 4.6, 4.85, mat='roof')


    # Openings: 3-bay east facade, Palladian center, arched windows
    for t in (0.18, 0.82):  # tall lower arch + SEPARATE small upper window (photo)
        s.win(F, t, 1.5, 1.8, 4.05, kind='arch')
        s.win(F, t, 1.15, 4.5, 5.6)
    s.win(F, 0.5, 1.7, 0.9, 3.8, kind='door')
    s.win(F, 0.5, 2.6, 3.95, 5.9, kind='arch')      # Palladian transom bay
    for seg, ts in ((LF, (0.62, 0.8, 0.94)), (RT, (0.06, 0.2, 0.38))):
        for t in ts:  # side windows RECTANGULAR as photographed
            s.win(seg, t, 1.25, 1.9, 4.2)
            s.win(seg, t, 1.05, 4.55, 5.6)
    s.steps(F, 0.5, w=3.0, top=0.9, n=5)
    for u in (3.4, 7.8):
        s.column(u, V1+1.4, 0, 3.0, r=0.07, mat='accent')   # lanterns
        s.box(u-0.24, u+0.24, V1+1.16, V1+1.64, 3.0, 3.5, mat='trim')


    # Materials/detail: parapet coping, entablature band, watertable
    s.band(U0, U1, 8.0, V1, EAVE+0.65, EAVE+0.82, mat='trim')
    s.band(U0, U1, 8.0, V1, 5.7, 6.05, mat='trim')
    s.band(U0, U1, 8.0, V1, 0.85, 1.05, mat='trim')

    return s

SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 "1.5-2 stories, flat roof behind parapet; photo proportion", photo_credit="NRHP nomination Photos PDF")

def main():
    print(write_model(SPEC, build().B.g, HERE, "candidate"))

if __name__ == "__main__":
    main()
