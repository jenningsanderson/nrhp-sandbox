#!/usr/bin/env python3
"""Lathrop, J. V., House (88001016), 718 Main St., Montrose, Colorado.
Evidence: Section 7 + Photo 1 viewed: 1902 Free Classic Queen Anne 2.5-story wood clapboard stone foundation asymmetrical multi-gable, large steep front gable geometric stickwork squares cross gables, wraparound porch classical columns spindle balustrade conical porch tower, Palladian window pedimented porch.
MATCH: score37 dist3m margin1 over named duplicate 232m2 at 23m; nearest chosen flagged duplicate ambiguity.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at -48.7deg, W=11.7m D=9.3m centred CU=-1.39 CV=-0.38 (footprint extents); front facade +v.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="88001016"; NAME='Lathrop, J. V., House'; GERS="abd7df51-96b3-482f-a313-bef950ed6260"
ANG=-48.7; EAVE=6.6; TOTAL=10.8; W=11.7; D=9.3; CU=-1.39; CV=-0.38
WALL=[0.78, 0.68, 0.56, 1]; ROOF=[0.44, 0.4, 0.36, 1]; ACCENT=[0.9, 0.87, 0.8, 1]; TEXTURE='wood'
ANCHOR=(-107.87253708333333,38.48192343333333)
FOOTPRINTS=[
 {'gersId': 'abd7df51-96b3-482f-a313-bef950ed6260', 'version': 2, 'outline': [[-107.8724795, 38.48193], [-107.8725548, 38.4819975], [-107.8726351, 38.4819427], [-107.8725467, 38.4818635], [-107.8724967, 38.4818976], [-107.8725097, 38.4819093], [-107.8724795, 38.48193]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000070000008CBB41B4D6F75AC00B7BDAE1AF3D4340F17D16F0D7F75AC07BA01518B23D4340DEF5E340D9F75AC0E185634CB03D4340E52E1DCED7F75AC06CD102B4AD3D43408C1766FCD6F75AC0AD0210D2AE3D434056BCEC32D7F75AC0B2913534AF3D43408CBB41B4D6F75AC00B7BDAE1AF3D4340",-107.87253708333333,38.48192343333333)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((CU-W2,CV+D2),(CU+W2,CV+D2)); Bk=((CU+W2,CV-D2),(CU-W2,CV-D2)); Lf=((CU-W2,CV-D2),(CU-W2,CV+D2)); Rt=((CU+W2,CV+D2),(CU+W2,CV-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(CU-W2,CU+W2,CV-D2,CV+D2,0,EAVE)
    s.roof_gable(CU-W2,CU+W2,CV-D2,CV+D2,EAVE,TOTAL,axis='v',over=0.35)
    # Stage 2: openings/features (bays hand-specified from evidence)
    FB=3; SB=3
    for i,(h0,h1) in enumerate([(0.9, 2.75), (4.3, 6.05)]):
        for j in range(FB):
            t=(j+0.5)/FB
            if i==0 and abs(t-0.5)<0.51/FB: continue
            s.win(F,t,1.05,h0,h1,'rect')
            s.win(Bk,t,1.05,h0,h1,'rect')
        for j in range(SB):
            t=(j+0.5)/SB
            s.win(Lf,t,1.05,h0,h1,'rect')
            s.win(Rt,t,1.05,h0,h1,'rect')
    s.win(F,0.5,1.4,0.15,2.6,'door')
    # Stage 3: materials/refinement
    s.band(CU-W2,CU+W2,CV-D2,CV+D2,0.0,0.55,mat='trim',off=0.07)
    s.cyl(CU-W2+1.9,CV+D2-0.4,1.9,0,3.4); s.cone(CU-W2+1.9,CV+D2-0.4,2.3,3.4,5.2)
    s.box(CU-W2,CU+W2,CV+D2,CV+D2+2.2,3.1,3.35,mat='roof')
    for u in (CU-1,CU+2,CU+W2-0.6): s.column(u,CV+D2+1.9,0.6,3.1,0.13)
    s.rail(((CU-W2,CV+D2+2.0),(CU+W2,CV+D2+2.0)),0.6,1.5,n=16)
    s.chimney(CU+2,CV,8.8,11.4,0.7)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Overture 4.74m below eave; form/photo.',photo_credit='NRHP nomination Photos/Text PDF')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
