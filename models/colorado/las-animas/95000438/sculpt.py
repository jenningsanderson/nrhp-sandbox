#!/usr/bin/env python3
"""Carnegie Public Library (95000438), 202 N. Animas St., Trinidad, Colorado.
Evidence: Section 7 + Photo 1 viewed: Carnegie library one story raised garden level ashlar quarry/smooth sandstone, metal standing seam hipped+gable roof parapet, full-height pedimented portal classical columns dentiled cornice water table, round-arched windows stained transoms keystones.
MATCH: score115 point-in+name+address margin95; 502m2.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 35.1deg, W=25.4m D=25.2m centred CU=1.79 CV=0.67 (footprint extents); front facade +v.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="95000438"; NAME='Carnegie Public Library'; GERS="39caf345-aa3a-4c95-82be-5fd287378684"
ANG=35.1; EAVE=6.4; TOTAL=9.2; W=25.4; D=25.2; CU=1.79; CV=0.67
WALL=[0.74, 0.62, 0.48, 1]; ROOF=[0.5, 0.55, 0.52, 1]; ACCENT=[0.86, 0.8, 0.68, 1]; TEXTURE='sandstone'
ANCHOR=(-104.50834645,37.168284050000004)
FOOTPRINTS=[
 {'gersId': '39caf345-aa3a-4c95-82be-5fd287378684', 'version': 2, 'outline': [[-104.5084029, 37.1683505], [-104.5084921, 37.1683002], [-104.5084456, 37.1682478], [-104.5084588, 37.1682404], [-104.5084415, 37.1682209], [-104.5084167, 37.168193], [-104.5083967, 37.1681979], [-104.5083528, 37.1681485], [-104.5082411, 37.1682116], [-104.5082577, 37.1682303], [-104.5081785, 37.168275], [-104.5082179, 37.1683194], [-104.5082688, 37.1683768], [-104.5082414, 37.1683923], [-104.5082992, 37.1684574], [-104.5084315, 37.1683828], [-104.5084029, 37.1683505]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000011000000422C51AC89205AC0F4E159828C9542408FF172228B205AC0837467DC8A954240E3F2695F8A205AC0DE4FD724899542404257C7968A205AC0D8EEC3E688954240789B374E8A205AC0790030438895424060CF32E689205AC044352559879542403DF94F9289205AC0C1E03F82879542401FB52EDA88205AC08C2FDAE385954240EBBEAD0587205AC067672CF5879542402CDC4D4B87205AC01F590A9288954240F1811DFF85205AC001DE02098A9542407AEF5EA486205AC02424777D8B954240F064DC7987205AC0DBB3F85E8D9542404ADEEF0687205AC0F9B2FEE08D9542404F255EF987205AC075E2170390954240663046248A205AC0BE9A4D918D954240422C51AC89205AC0F4E159828C954240",-104.50834645,37.168284050000004)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((CU-W2,CV+D2),(CU+W2,CV+D2)); Bk=((CU+W2,CV-D2),(CU-W2,CV-D2)); Lf=((CU-W2,CV-D2),(CU-W2,CV+D2)); Rt=((CU+W2,CV+D2),(CU+W2,CV-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(CU-W2,CU+W2,CV-D2,CV+D2,0,EAVE)
    s.roof_hip(CU-W2,CU+W2,CV-D2,CV+D2,EAVE,TOTAL,5,over=0.4)
    # Stage 2: openings/features (bays hand-specified from evidence)
    FB=3; SB=4
    for i,(h0,h1) in enumerate([(0.9, 5.85)]):
        for j in range(FB):
            t=(j+0.5)/FB
            if i==0 and abs(t-0.5)<0.51/FB: continue
            s.win(F,t,1.05,h0,h1,'arch')
            s.win(Bk,t,1.05,h0,h1,'arch')
        for j in range(SB):
            t=(j+0.5)/SB
            s.win(Lf,t,1.05,h0,h1,'arch')
            s.win(Rt,t,1.05,h0,h1,'arch')
    s.win(F,0.5,1.4,0.15,2.6,'door')
    # Stage 3: materials/refinement
    s.band(CU-W2,CU+W2,CV-D2,CV+D2,0.0,0.55,mat='trim',off=0.07)
    s.box(CU-3.4,CU+3.4,CV+D2,CV+D2+2.6,5.8,6.2,mat='trim')
    s.roof_gable(CU-3.4,CU+3.4,CV+D2,CV+D2+2.6,6.2,8.0,axis='u',over=0.2)
    for u in (CU-2.6,CU+2.6): s.column(u,CV+D2+2.2,1.0,5.8,0.26)
    s.steps(F,0.5,w=4.0,top=1.0,n=6)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Overture 8.45m ~roof; form eave/total.',photo_credit='NRHP nomination Photos/Text PDF')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
