#!/usr/bin/env python3
"""Sculpt Pike's Peak Grange No. 163 (90001502), 3093 CO 83, Franktown.
Evidence (text+photos): Other; Vernacular Wood Frame - Front Gable________ foundations Stone walls _______Wood ___________ roof _______Asphalt other _____ ____ _____ Describe present and historic physical appearance. Built primarily by Grange members who donated their labor, the hall was dedicated on 5 March 1909 and is a nice example of the front gabled Vernacular Wood Frame type and rectangular shaped building typically constructed in rural Colorado from the 1860s. (See Photos 1, 2, 3, and Floor Plan 1.) The grange hall, with its single-story 26-by-60-by-12-feet rectangular shape sheathed in fir clapboard, painted white, rests on a foundation of rhyolite stone and concrete. Its original entry door at the west end was reached by climbing five wooden stairs onto a small porch through the single door to the 24-by-8-feet anteroom. Two nine-feet high, transomed doors open into the meeting hall. Twelve, original double-hung sash windows measuring 7-by-2-feet are found on the west, north, and south walls.
MATCH: REJECT nearest unnamed footprints; chosen candidate named "Pikes Peak Grange" (name-sim 0.81) 365m2 long hall fits photo, NRHP point offset 220m; chosen GERS 136a6e52-3922-429f-8b6c-115674be1efd v2. Anchor=footprint ring vertex-mean, never NRHP point.
Frame: u width 25.0m at 10.1deg, v depth 14.6m, front facade at +v (street side inference where not documented).
Form: 1-story gable roof, wood; long grange hall. No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF='90001502'; NAME="Pike's Peak Grange No. 163"; GERS='136a6e52-3922-429f-8b6c-115674be1efd'
ANG=10.1; EAVE=3.6; TOTAL=8.6; W=25.0; D=14.6
WALL=[0.9, 0.88, 0.82, 1]; ROOF=[0.32, 0.3, 0.3, 1]; ACCENT=[0.92,0.90,0.84,1]; TEXTURE='wood'
ANCHOR=(-104.7606282,39.407191069999996)
FOOTPRINTS=[{"gersId":'136a6e52-3922-429f-8b6c-115674be1efd',"version":2,"outline":[[-104.7607276, 39.4071839], [-104.760793, 39.4071748], [-104.7607703, 39.4070774], [-104.7604594, 39.4071206], [-104.760482, 39.4072177], [-104.7605506, 39.4072081], [-104.7605558, 39.4072303], [-104.7606002, 39.4072241], [-104.7606053, 39.4072461], [-104.7607378, 39.4072277], [-104.7607276, 39.4071839]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('0103000000010000000b00000088cad0c2af305ac097fa1e9a1eb44340a6811fd5b0305ac0afe0c84d1eb443402991e975b0305ac069f8bb1c1bb44340e43be75dab305ac092431f871cb4434096ccb1bcab305ac019eda7b51fb44340017d6cdcac305ac0491520651fb443401ff23bf2ac305ac05b385a1f20b44340301576acad305ac04fd257eb1fb44340832adac1ad305ac03776e4a320b443402ff598edaf305ac03dc38a0920b4434088cad0c2af305ac097fa1e9a1eb44340',-104.7606282,39.407191069999996)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_gable(-W2,W2,-D2,D2,EAVE,TOTAL,axis='u',over=0.45)
    # Stage 2: openings/features
    s.win(F,0.071,1.05,0.9,2.8,'rect')
    s.win(Bk,0.071,1.0,0.9,2.8,'rect')
    s.win(F,0.214,1.05,0.9,2.8,'rect')
    s.win(Bk,0.214,1.0,0.9,2.8,'rect')
    s.win(F,0.357,1.05,0.9,2.8,'rect')
    s.win(Bk,0.357,1.0,0.9,2.8,'rect')
    s.win(F,0.5,1.5,0.12,2.75,'door')
    s.win(Bk,0.5,1.0,0.9,2.8,'rect')
    s.win(F,0.643,1.05,0.9,2.8,'rect')
    s.win(Bk,0.643,1.0,0.9,2.8,'rect')
    s.win(F,0.786,1.05,0.9,2.8,'rect')
    s.win(Bk,0.786,1.0,0.9,2.8,'rect')
    s.win(F,0.929,1.05,0.9,2.8,'rect')
    s.win(Bk,0.929,1.0,0.9,2.8,'rect')
    s.win(Lf,0.125,1.0,0.9,2.8,'rect'); s.win(Rt,0.125,1.0,0.9,2.8,'rect')
    s.win(Lf,0.375,1.0,0.9,2.8,'rect'); s.win(Rt,0.375,1.0,0.9,2.8,'rect')
    s.win(Lf,0.625,1.0,0.9,2.8,'rect'); s.win(Rt,0.625,1.0,0.9,2.8,'rect')
    s.win(Lf,0.875,1.0,0.9,2.8,'rect'); s.win(Rt,0.875,1.0,0.9,2.8,'rect')
    # Stage 3: materials/refinement
    s.band(-W2,W2,-D2,D2,EAVE-0.45,EAVE,mat='trim',off=0.09)  # cornice/eave band
    s.band(-W2,W2,-D2,D2,0.0,0.55,mat='trim',off=0.07)  # foundation/watertable
    s.prism([(-6.9,D2),(6.9,D2),(6.9,D2+1.9),(-6.9,D2+1.9)],2.95,3.18,mat='roof',cap='roof')  # porch roof
    s.prism([(-6.9,D2),(6.9,D2),(6.9,D2+1.9),(-6.9,D2+1.9)],0.25,0.45,mat='trim',cap='trim')  # porch deck
    s.column(-6.65,D2+1.65,0.45,2.95,0.12)
    s.column(0,D2+1.65,0.45,2.95,0.12)
    s.column(6.65,D2+1.65,0.45,2.95,0.12)
    s.chimney(7.0,0,EAVE-0.4,TOTAL+0.55,0.75)
    s.steps(F,0.5,w=2.3,top=0.5,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.6m/total 8.6m from nomination stories/form + photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
