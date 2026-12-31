#!/usr/bin/env python3
"""Santa Fe Depot (07000913), 101 SE Front, Marietta.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF. 1913 single-story Mission/Spanish Colonial Revival Santa Fe depot, ~28x90 ft, red brick lower/stucco upper ends with brick belt course, flat tar-gravel roofs with curvilinear stucco parapets at N/S ends, central all-brick section with green clay-tile side-gable roof and two brick chimneys, knee-brace eaves, triple 1/1 windows N and NE, pivot windows, paneled doors E, freight double sliding doors S end of E elevation. Photos 1-2 viewed.
MATCH: Nearest candidate 23.3 m, score 16.7, area 213.1 m2 vs nomination 28x90 ft=234 m2; elongated N-S plan and Front Ave address converge. Assumptive (<=25 m), identity_held. Next candidate 254 m away. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 9.9m at -2.56deg, v depth 21.52m, front facade at +v unless noted in build.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="07000913"; NAME="Santa Fe Depot"; GERS="020f69cc-8b1b-4386-ae26-5e9d67b61fa7"
ANG=-2.56; EAVE=4.2; TOTAL=6.1; W=9.9; D=21.52
WALL=[0.55, 0.28, 0.2, 1]; ROOF=[0.2, 0.42, 0.32, 1]; ACCENT=[0.15, 0.13, 0.12, 1]; TEXTURE="brick"
ANCHOR=(-97.11679095,33.93677635)
FOOTPRINTS=[
 {'gersId': '020f69cc-8b1b-4386-ae26-5e9d67b61fa7', 'version': 4, 'outline': [[-97.1167322, 33.9368716], [-97.1168393, 33.9368756], [-97.1168497, 33.9366811], [-97.1167426, 33.9366771], [-97.1167322, 33.9368716]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000f858558a784758c08e469968ebf74040cd188b4b7a4758c0cf35278aebf7404009032a777a4758c002a4912ae5f740403343f4b5784758c0c0b40309e5f74040f858558a784758c08e469968ebf74040",-97.11679095,33.93677635)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.box(-W2,W2,D2-6.5,D2,EAVE-0.15,EAVE,mat='accent'); s.box(-W2,W2,-D2,-D2+6.5,EAVE-0.15,EAVE,mat='accent')
    s.roof_gable(-W2+0.4,W2-0.4,-D2+6.5,D2-6.5,EAVE,TOTAL,axis='v',over=0.45)
    # Stage 2: openings/features
    for t in (0.32,0.5,0.68): s.win(F,t,0.95,1.3,3.3)
    s.win(F,0.12,0.7,1.9,3.1); s.win(F,0.88,0.7,1.9,3.1)
    for t in (0.15,0.3,0.45,0.6,0.85): s.win(Bk,t,0.7,1.7,3.1)
    for t in (0.78,0.86,0.94): s.win(Rt,t,0.9,1.3,3.3)
    s.win(Rt,0.66,1.1,0.15,2.9,'door'); s.win(Rt,0.48,0.85,1.4,3.2); s.win(Rt,0.38,0.85,1.4,3.2); s.win(Rt,0.28,1.1,0.15,2.9,'door')
    s.win(Rt,0.14,2.4,0.15,3.2,'door'); s.win(Rt,0.03,0.65,1.8,3.0)
    for t in (0.2,0.4,0.6,0.85): s.win(Lf,t,0.9,1.3,3.2)
    s.win(Lf,0.5,1.1,0.15,2.9,'door')
    # Stage 3: materials/refinement
    s.band(-W2,W2,-D2,D2,2.05,2.3,mat='trim',off=0.08)
    s.band(-W2,W2,-D2,-D2+6.5,3.15,4.2,mat='trim',off=0.04); s.band(-W2,W2,D2-6.5,D2,3.15,4.2,mat='trim',off=0.04)
    for v in (D2-0.35,-D2+0.35):
     s.box(-W2+0.7,W2-0.7,v-0.3,v+0.3,EAVE,5.15,mat='trim')
     s.win((( -W2+0.7,v),(W2-0.7,v)),0.5,1.5,4.35,5.05,'arch',mat='trim')
    s.brackets(Rt,4.05,n=10); s.brackets(Lf,4.05,n=10)
    s.chimney(1.6,2.5,5.2,6.7,0.65); s.chimney(-1.6,-2.5,5.2,6.7,0.65)
    s.box(W2,W2+1.1,-D2+0.5,-D2+4.5,0,0.75,mat='trim')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.2m/total 6.1m from nomination form, story count and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
