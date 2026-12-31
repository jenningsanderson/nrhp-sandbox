#!/usr/bin/env python3
"""Alamosa County Courthouse (95001149), 702 Fourth St., Alamosa.
Evidence (text+photos): U-shaped two-story courthouse complex 3 units covered walkways + jail SW, 19500 sq ft concrete foundation brick walls clay tile roofs, 6/6 sash concrete sills, central gabled/curvilinear parapets Palladian brickwork, arcades, entry porch front gable tile roof arched openings. Photo 1 viewed: U complex twin gabled ends arcade.
MATCH: point-in+name score115; chosen GERS 235a7bf8-498b-44ac-b18d-13c3551a4b99 v1 score115.0 dist0.0m area1396.9m2. Anchor=footprint ring vertex-mean, never NRHP point.
Frame: u width 41.2m at 179.5deg, v depth 33.9m, front facade at +v (street side inference where not documented).
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF='95001149'; NAME='Alamosa County Courthouse'; GERS='235a7bf8-498b-44ac-b18d-13c3551a4b99'
ANG=179.5; EAVE=7.6; TOTAL=9.0; W=41.2; D=33.9
WALL=[0.45, 0.22, 0.18, 1]; ROOF=[0.62, 0.36, 0.28, 1]; ACCENT=[0.92,0.90,0.84,1]; TEXTURE='brick/clay tile'
ANCHOR=(-105.86759783636363, 37.46892317727273)
FOOTPRINTS=[{"gersId":'235a7bf8-498b-44ac-b18d-13c3551a4b99',"version":1,"outline":[[-105.8677008, 37.4691434], [-105.8678349, 37.4691443], [-105.8678368, 37.4689247], [-105.8677683, 37.4689243], [-105.8677685, 37.4689022], [-105.8678482, 37.4689027], [-105.8678486, 37.4688571], [-105.8678606, 37.4688572], [-105.8678612, 37.4687931], [-105.8677744, 37.4687926], [-105.8677747, 37.468766], [-105.8673337, 37.4687632], [-105.8673328, 37.4688593], [-105.8673505, 37.4688595], [-105.86735, 37.4689083], [-105.8673888, 37.4689085], [-105.8673886, 37.4689243], [-105.8672841, 37.4689236], [-105.8672819, 37.469141], [-105.86743, 37.469142], [-105.8674321, 37.4689354], [-105.8677029, 37.4689372], [-105.8677008, 37.4691434]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('01030000000100000017000000a2adef6888775ac02f1114e40cbc4240f574649b8a775ac06bcda0eb0cbc4240fb905ca38a775ac0b0647db905bc42405a400d8489775ac05c6622b605bc4240efffe38489775ac0e002bffc04bc42401e392dd38a775ac0c8c0f00005bc424048b8dad48a775ac0ab7f6b8203bc42402a9f2f078b775ac0403f428303bc4240e8ddb3098b775ac0948b8c6901bc42409613a39d89775ac0accd5a6501bc4240f532e59e89775ac006bd378600bc4240ff0d356582775ac0bec8ba6e00bc4240e1af6e6182775ac075f6df9403bc4240d5eaabab82775ac09f758d9603bc4240e10b93a982775ac057a9ea2f05bc4240ab3a504c83775ac08028983105bc4240167b794b83775ac05c6622b605bc4240d0752b9581775ac04a2943b005bc42406a3af18b81775ac03b1bf2cf0cbc42406f641ef983775ac00b9755d80cbc42400a40ed0184775ac0e5773f1306bc42403d89be7188775ac05cf0582206bc4240a2adef6888775ac02f1114e40cbc4240',-105.86759783636363,37.46892317727273)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_gable(-W2,W2,-D2,D2,EAVE,9.0,axis="u",over=0.4)
    # Stage 2: openings/features
    s.win(F,0.12,1.05,0.9,3.35,"arch")
    s.win(F,0.215,1.05,0.9,3.35,"arch")
    s.win(F,0.31,1.05,0.9,3.35,"arch")
    s.win(F,0.405,1.05,0.9,3.35,"arch")
    s.win(F,0.5,1.7,0.12,2.90,"door")
    s.win(F,0.595,1.05,0.9,3.35,"arch")
    s.win(F,0.69,1.05,0.9,3.35,"arch")
    s.win(F,0.785,1.05,0.9,3.35,"arch")
    s.win(F,0.88,1.05,0.9,3.35,"arch")
    s.win(Bk,0.12,1.05,0.9,3.35,"arch")
    s.win(Bk,0.229,1.05,0.9,3.35,"arch")
    s.win(Bk,0.337,1.05,0.9,3.35,"arch")
    s.win(Bk,0.446,1.05,0.9,3.35,"arch")
    s.win(Bk,0.554,1.05,0.9,3.35,"arch")
    s.win(Bk,0.663,1.05,0.9,3.35,"arch")
    s.win(Bk,0.771,1.05,0.9,3.35,"arch")
    s.win(Bk,0.88,1.05,0.9,3.35,"arch")
    s.win(Lf,0.18,1.0,0.9,3.35,"arch"); s.win(Rt,0.18,1.0,0.9,3.35,"arch")
    s.win(Lf,0.308,1.0,0.9,3.35,"arch"); s.win(Rt,0.308,1.0,0.9,3.35,"arch")
    s.win(Lf,0.436,1.0,0.9,3.35,"arch"); s.win(Rt,0.436,1.0,0.9,3.35,"arch")
    s.win(Lf,0.564,1.0,0.9,3.35,"arch"); s.win(Rt,0.564,1.0,0.9,3.35,"arch")
    s.win(Lf,0.692,1.0,0.9,3.35,"arch"); s.win(Rt,0.692,1.0,0.9,3.35,"arch")
    s.win(Lf,0.82,1.0,0.9,3.35,"arch"); s.win(Rt,0.82,1.0,0.9,3.35,"arch")
    s.win(F,0.12,1.05,4.8,7.15,"arch")
    s.win(F,0.215,1.05,4.8,7.15,"arch")
    s.win(F,0.31,1.05,4.8,7.15,"arch")
    s.win(F,0.405,1.05,4.8,7.15,"arch")
    s.win(F,0.5,1.05,4.8,7.15,"arch")
    s.win(F,0.595,1.05,4.8,7.15,"arch")
    s.win(F,0.69,1.05,4.8,7.15,"arch")
    s.win(F,0.785,1.05,4.8,7.15,"arch")
    s.win(F,0.88,1.05,4.8,7.15,"arch")
    s.win(Bk,0.12,1.05,4.8,7.15,"arch")
    s.win(Bk,0.229,1.05,4.8,7.15,"arch")
    s.win(Bk,0.337,1.05,4.8,7.15,"arch")
    s.win(Bk,0.446,1.05,4.8,7.15,"arch")
    s.win(Bk,0.554,1.05,4.8,7.15,"arch")
    s.win(Bk,0.663,1.05,4.8,7.15,"arch")
    s.win(Bk,0.771,1.05,4.8,7.15,"arch")
    s.win(Bk,0.88,1.05,4.8,7.15,"arch")
    s.win(Lf,0.18,1.0,4.8,7.15,"arch"); s.win(Rt,0.18,1.0,4.8,7.15,"arch")
    s.win(Lf,0.308,1.0,4.8,7.15,"arch"); s.win(Rt,0.308,1.0,4.8,7.15,"arch")
    s.win(Lf,0.436,1.0,4.8,7.15,"arch"); s.win(Rt,0.436,1.0,4.8,7.15,"arch")
    s.win(Lf,0.564,1.0,4.8,7.15,"arch"); s.win(Rt,0.564,1.0,4.8,7.15,"arch")
    s.win(Lf,0.692,1.0,4.8,7.15,"arch"); s.win(Rt,0.692,1.0,4.8,7.15,"arch")
    s.win(Lf,0.82,1.0,4.8,7.15,"arch"); s.win(Rt,0.82,1.0,4.8,7.15,"arch")
    # Stage 3: materials/refinement
    s.band(-W2,W2,-D2,D2,EAVE-0.55,EAVE,mat="trim",off=0.1)
    s.band(-W2,W2,-D2,D2,0.0,0.55,mat="trim",off=0.07)  # foundation/watertable
    s.band(-W2,W2,-D2,D2,3.62,3.85,mat="trim",off=0.06)
    s.prism([(-7.0,D2),(7.0,D2),(7.0,D2+1.9),(-7.0,D2+1.9)],3.05,3.25,mat="roof",cap="roof")  # porch/canopy roof
    s.prism([(-7.0,D2),(7.0,D2),(7.0,D2+1.9),(-7.0,D2+1.9)],0.28,0.48,mat="trim",cap="trim")  # porch deck
    s.column(-7.0,D2+1.65,0.48,3.05,0.12)
    s.column(-3.5,D2+1.65,0.48,3.05,0.12)
    s.column(0.0,D2+1.65,0.48,3.05,0.12)
    s.column(3.5,D2+1.65,0.48,3.05,0.12)
    s.column(7.0,D2+1.65,0.48,3.05,0.12)
    s.steps(F,0.5,w=2.4,top=0.5,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.6m/total 9.0m from nomination stories/form + photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
