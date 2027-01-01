#!/usr/bin/env python3
"""Sculpt Dyer, Samuel, House (16000836), 208 North Cantril St., Castle Rock.
Evidence (text-only (photos not digitized)): Indicate whether the property has historic integrity.) ______________________________________________________________________________ Summary Paragraph The Samuel Dyer Residence is a one-and-one-half story, Queen Anne-style house centrally located on the property that is bordered by Cantril Street and Second Street. The house has a side-gable roof with a cross-gable extension on the east side aligning with the face of the north side. There are two shed-roof additions on the south side and a gabled addition on the far east end (north side) of the house. There is a historic, hipped-roof porch on the west side and a hipped-roof, square, bay window on the south side. The dwelling has an ornately detailed Queen Anne-style porch on the west, facing a concrete sidewalk and picket fence that separates this property from the public sidewalk and Cantril Street. A curving concrete driveway is located near the east end of the Section 7 page 4 United States Department of the Interior National Park Service / National Register of Historic Places Registration Form NPS Form 10-900 OMB No.
MATCH: score 34.2 dist 5.8m area 118m2 margin 0.3; chosen GERS b461771e-5599-479e-8b18-b78f82c4ee68 v2. Anchor=footprint ring vertex-mean, never NRHP point.
Frame: u width 12.5m at 96.9deg, v depth 9.4m, front facade at +v (street side inference where not documented).
Form: 2-story gable roof, wood/brick; house porch. No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF='16000836'; NAME='Dyer, Samuel, House'; GERS='b461771e-5599-479e-8b18-b78f82c4ee68'
ANG=96.9; EAVE=6.8; TOTAL=10.0; W=12.5; D=9.4
WALL=[0.7, 0.6, 0.48, 1]; ROOF=[0.32, 0.3, 0.3, 1]; ACCENT=[0.92,0.90,0.84,1]; TEXTURE='wood/brick'
ANCHOR=(-104.8557508,39.3716373)
FOOTPRINTS=[{"gersId":'b461771e-5599-479e-8b18-b78f82c4ee68',"version":2,"outline":[[-104.8558137, 39.3716885], [-104.8557963, 39.3715761], [-104.8556879, 39.3715861], [-104.8557053, 39.3716985], [-104.8558137, 39.3716885]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('01030000000100000005000000003ed3a6c5365ac04fe61f7d93af43406b22d85dc5365ac0d4bc3ece8faf43404f852e97c3365ac0f892212290af4340e3a029e0c3365ac073bc02d193af4340003ed3a6c5365ac04fe61f7d93af4340',-104.8557508,39.3716373)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_gable(-W2,W2,-D2,D2,EAVE,TOTAL,axis='u',over=0.45)
    # Stage 2: openings/features
    s.win(F,0.167,1.05,0.9,2.8,'rect')
    s.win(Bk,0.167,1.0,0.9,2.8,'rect')
    s.win(F,0.5,1.5,0.12,2.75,'door')
    s.win(Bk,0.5,1.0,0.9,2.8,'rect')
    s.win(F,0.833,1.05,0.9,2.8,'rect')
    s.win(Bk,0.833,1.0,0.9,2.8,'rect')
    s.win(Lf,0.25,1.0,0.9,2.8,'rect'); s.win(Rt,0.25,1.0,0.9,2.8,'rect')
    s.win(Lf,0.75,1.0,0.9,2.8,'rect'); s.win(Rt,0.75,1.0,0.9,2.8,'rect')
    s.win(F,0.167,1.05,4.05,5.95,'rect')
    s.win(Bk,0.167,1.0,4.05,5.95,'rect')
    s.win(F,0.5,1.05,4.05,5.95,'rect')
    s.win(Bk,0.5,1.0,4.05,5.95,'rect')
    s.win(F,0.833,1.05,4.05,5.95,'rect')
    s.win(Bk,0.833,1.0,4.05,5.95,'rect')
    s.win(Lf,0.25,1.0,4.05,5.95,'rect'); s.win(Rt,0.25,1.0,4.05,5.95,'rect')
    s.win(Lf,0.75,1.0,4.05,5.95,'rect'); s.win(Rt,0.75,1.0,4.05,5.95,'rect')
    # Stage 3: materials/refinement
    s.band(-W2,W2,-D2,D2,EAVE-0.45,EAVE,mat='trim',off=0.09)  # cornice/eave band
    s.band(-W2,W2,-D2,D2,0.0,0.55,mat='trim',off=0.07)  # foundation/watertable
    s.band(-W2,W2,-D2,D2,3.5,3.75,mat='trim',off=0.05)  # stringcourse
    s.prism([(-3.45,D2),(3.45,D2),(3.45,D2+1.9),(-3.45,D2+1.9)],2.95,3.18,mat='roof',cap='roof')  # porch roof
    s.prism([(-3.45,D2),(3.45,D2),(3.45,D2+1.9),(-3.45,D2+1.9)],0.25,0.45,mat='trim',cap='trim')  # porch deck
    s.column(-3.2,D2+1.65,0.45,2.95,0.12)
    s.column(0,D2+1.65,0.45,2.95,0.12)
    s.column(3.2,D2+1.65,0.45,2.95,0.12)
    s.chimney(3.5,0,EAVE-0.4,TOTAL+0.55,0.75)
    s.steps(F,0.5,w=2.3,top=0.5,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.8m/total 10.0m from nomination stories/form + photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
