#!/usr/bin/env python3
"""First National Bank of Adams (86000442), 322 Main St., Adams.
Evidence: NPS nomination Section 7 + Photos PDF viewed. Purcell & Elmslie bank 60x30ft, two stories+basement, rough Oriental red Roman brick, soldier courses, multicolour glazed terracotta; symmetrical south front set back on raised parterre, central entry flanked projecting brick piers/portico with terracotta capitals flat roof, stoops/lamp standards, large central second-story window (stained glass, now glass block), three casements each side steel muntins; west facade repeats piers/casements with large stained-glass window. Photo viewed (west/south corner, later addition east).
MATCH: identity_held fragmented: ML splits bank into west fragment score32.4 dist7.6m 67m2 and east fragment 29.7/10.3m 50m2, together spanning documented 60x30ft; both embedded in FOOTPRINTS, primary GERS west fragment. North/east candidates rejected as additions/neighbours.
Frame: u width 18.3m at 178.74deg, v depth 9.1m, front facade at +v, centre offset (0,0).
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="86000442"; NAME='First National Bank of Adams'; GERS="2d547d5b-14ee-4136-9807-605c4918fa0b"
ANG=178.74; EAVE=7.2; TOTAL=8.0; W=18.3; D=9.1; CU=0; CV=0
WALL=[0.48, 0.26, 0.2, 1]; ROOF=[0.25, 0.24, 0.23, 1]; ACCENT=[0.65, 0.45, 0.3, 1]; TEXTURE="brick"
ANCHOR=(-92.7189491,43.5672763)
FOOTPRINTS=[{'gersId': '2d547d5b-14ee-4136-9807-605c4918fa0b', 'version': 4, 'outline': [[-92.7189972, 43.5672372], [-92.7189034, 43.5672357], [-92.718901, 43.5673154], [-92.7189948, 43.5673169], [-92.7189972, 43.5672372]]}, {'gersId': 'ddabbb77-32a9-4036-9101-ee1487e1279a', 'version': 4, 'outline': [[-92.7186961, 43.5672847], [-92.7187926, 43.5672856], [-92.7187937, 43.5672273], [-92.7186971, 43.5672264], [-92.7186961, 43.5672847]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000500000099fad40c042e57c08d89833a9bc84540edfe6783022e57c0d44fee2d9bc84540f3035779022e57c032c280ca9dc845409fffc302042e57c0ebfb15d79dc8454099fad40c042e57c08d89833a9bc84540",-92.7189491,43.5672763)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
# shift frame origin to building centre within footprint
_T0=T
def T(u,v): return _T0(u+CU,v+CV)
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE); s.box(-W2-0.18,W2+0.18,-D2-0.18,D2+0.18,EAVE,EAVE+0.5,mat='wall')
    # Stage 2: openings/features
    s.win(F,0.5,1.5,0.25,3.1,'door'); s.win(F,0.5,2.4,4.2,6.7)
    for t in (0.1,0.2,0.3,0.7,0.8,0.9): s.win(F,t,0.95,1.15,3.3)
    for t in (0.2,0.4,0.6,0.8): s.win(Lf,t,0.95,1.15,3.3); s.win(Rt,t,0.95,1.15,3.3)
    s.win(Lf,0.5,2.2,4.2,6.7)
    # Stage 3: materials/refinement
    for u in (-1.35,1.35): s.box(u-0.32,u+0.32,D2,D2+0.75,0,3.75,mat='wall'); s.box(u-0.42,u+0.42,D2,D2+0.85,3.75,4.05,mat='accent')
    s.box(-1.8,1.8,D2,D2+0.85,3.95,4.2,mat='trim')
    s.band(-W2,W2,-D2,D2,3.65,3.95,mat='accent',off=0.08); s.band(-W2,W2,-D2,D2,6.85,7.2,mat='accent',off=0.08)
    s.box(-W2-0.6,W2+0.6,D2,D2+2.2,0,0.35,mat='trim'); s.steps(F,0.5,w=2.2,top=0.5,n=3)
    s.chimney(-W2+0.8,-D2+0.8,7.4,8.8,0.65)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.2m/total 8.0m from nomination dimensions/storeys + photo proportion; Overture height not used as authority.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
