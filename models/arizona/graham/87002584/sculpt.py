#!/usr/bin/env python3
"""Williams, Dan, House (87002584), 603 Relation, Safford.
Evidence: 1895 Queen Anne brick 30x40ft, medium gable with cross gable wood shingle, chimney center right, projecting eaves, 1/1 windows in pairs, recessed low hip-roof corner porch on posts; form+photo viewed (Text not digitized).
MATCH: chosen GERS b43fc514-36a9-4e65-adf2-d2e404ef2edd score 21.7 dist 37.8m area 129.5m2 name 'Dan Williams House'. named footprint 37.8m south chosen; identity_held
Anchor = footprint ring vertex-mean, never NRHP point. Frame u=15.2m at -86.5deg, v=9.8m, front +v long side (street side inferred).
Stage-5 fix: modelled at documented 40x30 ft; perpendicular cross gable closing valley, paired windows, recessed corner porch with hip roof on posts attached. Modelled block 12.2x9.1 m centred on footprint bbox centre (CU,CV); openings/porch on modelled walls, not footprint bbox.
No procedural generator; explicit dimensions/features from evidence above."""
import sys
from pathlib import Path
REF="87002584"; NAME='Williams, Dan, House'; GERS="b43fc514-36a9-4e65-adf2-d2e404ef2edd"
ANG=-86.5; EAVE=3.4; TOTAL=6.2; W=12.19; D=9.14  # modelled dims (stage-5), footprint bbox 15.2x9.8 m
WALL=[0.6, 0.38, 0.3, 1]; ROOF=[0.44, 0.38, 0.32, 1]; ACCENT=[0.25,0.27,0.3,1]; TEXTURE="brick"
ANCHOR=(-109.71404560,32.82373785)
FOOTPRINTS=[{'gersId': 'b43fc514-36a9-4e65-adf2-d2e404ef2edd', 'version': 2, 'outline': [[-109.7140554, 32.8237858], [-109.7141138, 32.8237852], [-109.7141119, 32.8236509], [-109.714019, 32.8236519], [-109.7140197, 32.8236997], [-109.7140136, 32.8236998], [-109.7140143, 32.8237491], [-109.7140214, 32.823749], [-109.7140218, 32.8237797], [-109.7140553, 32.8237794], [-109.7140554, 32.8237858]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000b00000010a26b15b36d5bc061f426d071694040d4275e0ab46d5bc0e4761ecb71694040ce0b6602b46d5bc0156987646d6940403f6ebf7cb26d5bc0e6e4ea6c6d694040c80caf7fb26d5bc0cd9ce4fd6e6940408d391966b26d5bc0625cbbfe6e69404016d80869b26d5bc0024e4a9c706940403969d086b26d5bc06d8e739b7069404063e87d88b26d5bc0ea4dfb9c7169404045420015b36d5bc02b0f779a7169404010a26b15b36d5bc061f426d071694040",-109.71404560,32.82373785)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2; CU=2.01; CV=-1.89  # footprint bbox centre in uv frame
U0,U1,V0,V1=CU-W2,CU+W2,CV-D2,CV+D2  # modelled walls
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.roof_gable(U0,U1,V0,V1,EAVE,TOTAL,axis='u',over=0.45)
    s.roof_gable(CU+2.4-2.3,CU+2.4+2.3,V0,V1,EAVE,5.95,axis='v',over=0.35)  # cross gable, perpendicular axis
    s.win(F,0.550,1.0,0.9,2.7)
    s.win(F,0.850,1.0,0.9,2.7)
    s.win(F,0.499,0.82,0.9,2.7)
    s.win(F,0.601,0.82,0.9,2.7)
    s.win(F,0.799,0.82,0.9,2.7)
    s.win(F,0.901,0.82,0.9,2.7)
    s.win(Lf,0.250,0.95,0.9,2.7)
    s.win(Lf,0.500,0.95,0.9,2.7)
    s.win(Lf,0.750,0.95,0.9,2.7)
    s.win(Rt,0.250,0.95,0.9,2.7)
    s.win(Rt,0.500,0.95,0.9,2.7)
    s.win(Rt,0.750,0.95,0.9,2.7)
    s.win(Bk,0.250,0.95,0.9,2.7)
    s.win(Bk,0.500,0.95,0.9,2.7)
    s.win(Bk,0.750,0.95,0.9,2.7)
    s.win(F,0.220,1.15,0.1,2.3,'door')
    s.box(-4.09,1.41,V1,V1+1.7,0,0.18,mat='trim')  # recessed corner porch deck
    s.roof_hip(-4.09,1.41,V1-0.05,V1+1.7,2.72,3.3,1.3,over=0.2)  # recessed corner porch hip roof
    s.column(-3.84,V1+1.45,0.18,2.8,0.13)  # porch column under porch roof edge
    s.column(1.16,V1+1.45,0.18,2.8,0.13)  # porch column under porch roof edge
    s.steps((( -4.09,V1+1.7),(1.41,V1+1.7)),0.72,w=1.6,top=0.3,n=2)
    s.chimney(CU+1.4,CV+0,2.80,6.9,0.62)  # documented chimney
    s.band(U0,U1,V0,V1,EAVE-0.28,EAVE,mat='trim',off=0.07)  # cornice/eaves band on modelled walls
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.4m/total 6.0m from form stories + photo proportion.",photo_credit="NRHP nomination Photos PDF / Historic Building Form")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
