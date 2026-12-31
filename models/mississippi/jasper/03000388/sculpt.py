#!/usr/bin/env python3
"""Montrose Presbyterian Church (03000388) - bespoke hand-sculpted NRHP model, stage 5 fix.

Evidence: ca. 1910 Carpenter Gothic weatherboard church on brick piers, steep front-gable composition-shingle roof (Section 7).
MATCH: score 108.6, NRHP point in footprint, area 164.4 m2, OSM+ML sources. OSM name reads "Montrose Baptist Church" - judged a mislabel: nomination says the church is surrounded by other modern churches and the 826.6 m2 footprint 28 m NW is presumably the Baptist church.
Frame: u SW across front, v NW (front +v, tower projection to v 12.7); nave v -5.3..9.5. Anchor = footprint ring vertex-mean (sculpt origin),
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

REF = "03000388"; NAME = "Montrose Presbyterian Church"; GERS = "a531c3bf-bb3f-47b4-afb8-2dcce11a8b27"
ANG = -161; EAVE = 5.5; TOTAL = 14.6
U0, U1, V0, V1 = -4.8, 4.8, -5.3, 9.5
WALL = [0.92, 0.9, 0.84, 1]; ROOF = [0.24, 0.22, 0.2, 1]; ACCENT = [0.16, 0.26, 0.34, 1]; TEXTURE = "clapboard"
ANCHOR = (-89.2365962125, 32.1233652625)
FOOTPRINTS = [{"gersId": GERS, "version": 2, "outline": [[-89.2366298, 32.1233921], [-89.2366564, 32.1233845], [-89.2366, 32.123243], [-89.2365033, 32.1232707], [-89.2365591, 32.1234105], [-89.2365904, 32.1234015], [-89.236596, 32.1234154], [-89.2366347, 32.1234044], [-89.2366298, 32.1233921]]}]
WKB = "01030000000100000009000000941051f1244f56c0d90af54fcb0f4040e798e260254f56c0aa2a3410cb0f4040f38e5374244f56c0003b376dc60f404059b9bcde224f56c00b879455c70f40408e84c7c8234f56c0d3bd4eeacb0f40400ba30f4c244f56c08063cf9ecb0f404053978c63244f56c050696913cc0f40405266de05254f56c05c1723b7cb0f4040941051f1244f56c0d90af54fcb0f4040"
PTS = footprint_from_wkb(WKB, ANCHOR[0], ANCHOR[1])
T, _th = uv_transform(ANG)
F = ((U0, V1), (U1, V1)); BK = ((U1, V0), (U0, V0))
LF = ((U0, V0), (U0, V1)); RT = ((U1, V1), (U1, V0))

def build():
    s = UVSculptor(PTS, T, _th)

    # Massing: nave massing + front tower + rear apse
    s.seg((U0, V1), (U1, V1), 0.5, EAVE); s.seg((U1, V0), (U0, V0), 0.5, EAVE)
    for i in range(5):  # nave side walls segmented per bay (window regularity)
        va, vb = V0 + i*(V1-V0)/5, V0 + (i+1)*(V1-V0)/5
        s.seg((U0, va), (U0, vb), 0.5, EAVE); s.seg((U1, vb), (U1, va), 0.5, EAVE)
    s.roof_gable(U0, U1, V0, V1, EAVE, 9.2, axis='v', over=0.45)
    s.walls(-1.7, 1.7, V1-0.4, 12.7, 0.5, 9.8)      # bell tower (48 ft total with spire)
    s.pyramid(0, 10.9, 2.3, 2.3, 9.55, 10.35)        # flared spire eaves
    s.pyramid(0, 10.9, 1.85, 1.85, 10.1, TOTAL)      # steep spire
    s.walls(-2.0, 2.0, V0-1.3, V0+0.2, 0.5, 4.0)    # small rear apse bay
    s.roof_gable(-2.0, 2.0, V0-1.3, V0+0.2, 4.0, 5.4, axis='v', over=0.3)


    # Openings: Gothic windows, entry, round windows, vents
    for t in (0.12, 0.31, 0.5, 0.69, 0.88):  # five equal 11 ft Gothic windows/side
        s.win(LF, t, 0.95, 1.6, 4.95, kind='gothic')
        s.win(RT, t, 0.95, 1.6, 4.95, kind='gothic')
    TF = ((-1.7, 12.7), (1.7, 12.7))
    s.win(TF, 0.5, 1.7, 0.7, 3.4, kind='door')
    s.roof_gable(-1.5, 1.5, 12.7, 14.1, 3.7, 4.9, axis='v', over=0.15)  # entry overhang
    s.win(F, 0.16, 0.85, 4.6, 5.45, kind='disc')
    s.win(F, 0.84, 0.85, 4.6, 5.45, kind='disc')
    for seg in (TF, ((-1.7, 12.7), (-1.7, V1-0.4)), ((1.7, V1-0.4), (1.7, 12.7))):
        s.win(seg, 0.5, 0.9, 8.0, 9.45, mat='roof')    # louvered vent, not glass
        for h in (8.35, 8.7, 9.05):
            s.win(seg, 0.5, 0.95, h, h+0.09, mat='trim')  # louver slats
    AP = ((-2.0, V0-1.3), (2.0, V0-1.3))
    s.win(AP, 0.5, 1.0, 1.6, 3.7, kind='gothic')       # apse window on apse face
    s.win(BK, 0.82, 0.95, 0.7, 3.1, kind='door')
    for u in (-1.35, 1.35):  # entry overhang posts + beam (cross-brace suggestion)
        s.box(u-0.09, u+0.09, 13.8, 13.98, 0.7, 3.7, mat='trim')
    s.box(-1.5, 1.5, 13.8, 13.98, 3.45, 3.7, mat='trim')
    s.steps(TF, 0.5, w=2.2, top=0.7, n=4)


    # Materials/detail: brick piers, trim bands, cross brace suggestion
    for u in (-4.2, -1.5, 1.5, 4.2):
        for v in (V0+0.4, 2.0, V1-0.4):
            s.box(u-0.28, u+0.28, v-0.28, v+0.28, 0, 0.55, mat='wall')
    s.band(-1.7, 1.7, V1-0.4, 12.7, 9.35, 9.8, mat='trim')  # decorative tower band
    s.band(U0, U1, V0, V1, EAVE-0.28, EAVE, mat='trim')
    s.box(-0.07, 0.07, 13.95, 14.1, 3.0, 4.55, mat='trim')

    return s

SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 "bell tower about 48 ft (14.6 m) per Section 7; nave eave from photo", photo_credit="NRHP nomination Photos PDF")

def main():
    print(write_model(SPEC, build().B.g, HERE, "candidate"))

if __name__ == "__main__":
    main()
