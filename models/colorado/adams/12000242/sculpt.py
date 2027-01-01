#!/usr/bin/env python3
"""Fuller, Granville, House (12000242), 2027 Galena St., Aurora, Colorado.
Evidence: Section7 (photos embedded): 1892 two-story Queen Anne brick stucco scored ashlar grey-blue, front-gabled rectangular asymmetrical, full-width hipped front porch inset NE entrance, paired 1/1 sash rhyolite sills dogtooth bands, fishscale front gable, south 2-story bay conical roof.
MATCH: score48.9 name Fuller dist8.8; nearer 572m2 merged candidate rejected.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 2.3deg, W=14.8m D=9.3m centred CU=1.41 CV=-0.71 (footprint extents); front facade E side.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="12000242"; NAME='Fuller, Granville, House'; GERS="1502c009-d03e-4d86-99de-fd7b10d2dfd7"
ANG=2.3; EAVE=6.0; TOTAL=9.6; W=14.8; D=9.3; CU=1.41; CV=-0.71
WALL=[0.62, 0.66, 0.7, 1]; ROOF=[0.4, 0.36, 0.34, 1]; ACCENT=[0.88, 0.86, 0.8, 1]; TEXTURE="stucco"
ANCHOR=(-104.86962263000001,39.74805037)
FOOTPRINTS=[
 {'gersId': '1502c009-d03e-4d86-99de-fd7b10d2dfd7', 'version': 2, 'outline': [[-104.8696025, 39.7480772], [-104.869603, 39.7480867], [-104.8696571, 39.7480849], [-104.8696565, 39.7480753], [-104.8696937, 39.7480741], [-104.8696897, 39.7479997], [-104.8696419, 39.7480012], [-104.8696424, 39.7480105], [-104.869518, 39.7480144], [-104.8695215, 39.7480797], [-104.8696025, 39.7480772]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000b00000045813e91a7375ac00e7162fec0df434039605793a7375ac04a89134ec1df4340fdce4076a8375ac0d310fa3ec1df43403f90bc73a8375ac0033972eec0df434062c2c30fa9375ac0083e61e4c0df4340c1cafcfea8375ac07b754474bedf4340ceee7f36a8375ac033afd980bedf4340c2cd9838a8375ac04548ddcebedf43402252d32ea6375ac0f27794efbedf4340cf6a813da6375ac097265b13c1df434045813e91a7375ac00e7162fec0df4340",-104.86962263000001,39.74805037)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((W2+CU,-D2+CV),(W2+CU,D2+CV)); Bk=((-W2+CU,D2+CV),(-W2+CU,-D2+CV)); Lf=((-W2+CU,-D2+CV),(W2+CU,-D2+CV)); Rt=((W2+CU,D2+CV),(-W2+CU,D2+CV))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(CU-W2,CU+W2,CV-D2,CV+D2,0,EAVE)
    s.roof_gable(CU-W2,CU+W2,CV-D2,CV+D2,EAVE,TOTAL,axis='u',over=0.4)
    s.cyl(CU+1.5,CV-D2-0.4,2.5,0,6.0,mat='wall',seg=8)
    s.cone(CU+1.5,CV-D2-0.4,2.9,6.0,9.0,seg=8)
    # STAGE2 openings/features
    s.win(F,0.78,1.35,0.5,3.3,'door')
    for t in (0.3,0.48):
        s.win(F,t,1.15,1.3,3.6,'arch'); s.win(F,t,1.15,4.3,6.1)
    s.win(F,0.5,0.95,7.3,8.7)
    for seg in (Lf,Bk):
        for t in (0.3,0.7):
            s.win(seg,t,1.1,1.4,3.6); s.win(seg,t,1.1,4.4,6.1)
    s.win(Rt,0.35,1.1,1.4,3.6); s.win(Rt,0.35,1.1,4.4,6.1)
    # STAGE3 materials/refinement
    s.box(CU+W2,CU+W2+2.1,CV-D2,CV+D2,3.55,3.8,mat='roof')
    s.roof_hip(CU+W2-0.2,CU+W2+2.3,CV-D2-0.2,CV+D2+0.2,3.8,4.7,1.6,over=0.15)
    for v in (CV-D2+0.7,CV,CV+D2-0.7):
        s.column(CU+W2+1.9,v,0.45,3.55,0.11)
    s.band(CU-W2,CU+W2,CV-D2,CV+D2,3.95,4.2,mat='trim',off=0.09)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.0m/total 9.6m photo/text; Overture 4.60m low.',photo_credit="NRHP nomination Photos/Text PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
