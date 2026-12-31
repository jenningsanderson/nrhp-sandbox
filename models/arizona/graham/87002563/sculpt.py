#!/usr/bin/env python3
"""Cross, T. D., House (87002563), 918 First Ave., Safford.
Evidence: 1910 Queen Anne brick 30x30ft, gable with cross gable wood shingle, 1/1 windows in pairs on gable ends, single-light door with transom, brick belt course/keystone voussoirs, decorative shingles in gable; form+photo viewed (Text not digitized).
MATCH: chosen GERS 48ae359a-e245-4a3d-a9c5-188fb19685b8 score 50.0 dist 8.3m area 248.8m2 name 'T. D. Cross House'. footprint larger than form dims (rear wood-frame addition)
Anchor = footprint ring vertex-mean, never NRHP point. Frame u=19.7m at -1.1deg, v=15.6m, front +v long side (street side inferred).
Stage-5 fix: shrunk to 30x30 ft main block + low rear addition; tall front gable, perpendicular cross gable, paired windows, belt course, gable vent. Modelled block 9.1x9.1 m centred on footprint bbox centre (CU,CV); openings/porch on modelled walls, not footprint bbox.
No procedural generator; explicit dimensions/features from evidence above."""
import sys
from pathlib import Path
REF="87002563"; NAME='Cross, T. D., House'; GERS="48ae359a-e245-4a3d-a9c5-188fb19685b8"
ANG=-1.1; EAVE=3.4; TOTAL=6.9; W=9.14; D=9.14  # modelled dims (stage-5), footprint bbox 19.7x15.6 m
WALL=[0.6, 0.36, 0.28, 1]; ROOF=[0.42, 0.36, 0.3, 1]; ACCENT=[0.25,0.27,0.3,1]; TEXTURE="brick"
ANCHOR=(-109.70791512,32.82962662)
FOOTPRINTS=[{'gersId': '48ae359a-e245-4a3d-a9c5-188fb19685b8', 'version': 2, 'outline': [[-109.7078954, 32.829689], [-109.7080432, 32.8296893], [-109.7080436, 32.8295504], [-109.7078969, 32.8295501], [-109.7078968, 32.8295887], [-109.7078347, 32.8295886], [-109.7078346, 32.8296472], [-109.7078955, 32.8296473], [-109.7078954, 32.829689]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000900000049ff81284e6d5bc0ec6cc83f336a4040ef096d94506d5bc0aaab4c42336a404018891a96506d5bc01e311fb52e6a4040259ccc2e4e6d5bc05ff29ab22e6a40405b3c612e4e6d5bc0cad067f62f6a404056dee9294d6d5bc0351191f52f6a40408b7e7e294d6d5bc0e69b23e1316a4040145fed284e6d5bc07b5bfae1316a404049ff81284e6d5bc0ec6cc83f336a4040",-109.70791512,32.82962662)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2; CU=-2.25; CV=-0.86  # footprint bbox centre in uv frame
U0,U1,V0,V1=CU-W2,CU+W2,CV-D2,CV+D2  # modelled walls
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.roof_gable(U0,U1,V0,V1,EAVE,TOTAL,axis='v',over=0.45)
    s.roof_gable(U0,U1,CV+0-2.3,CV+0+2.3,EAVE,6.55,axis='u',over=0.35)  # cross gable, perpendicular axis
    s.win(F,0.220,1.0,0.9,2.7)
    s.win(F,0.780,1.0,0.9,2.7)
    s.win(F,0.152,0.82,0.9,2.7)
    s.win(F,0.288,0.82,0.9,2.7)
    s.win(F,0.712,0.82,0.9,2.7)
    s.win(F,0.848,0.82,0.9,2.7)
    s.win(Lf,0.250,0.95,0.9,2.7)
    s.win(Lf,0.500,0.95,0.9,2.7)
    s.win(Lf,0.750,0.95,0.9,2.7)
    s.win(Rt,0.250,0.95,0.9,2.7)
    s.win(Rt,0.500,0.95,0.9,2.7)
    s.win(Rt,0.750,0.95,0.9,2.7)
    s.win(Bk,0.250,0.95,0.9,2.7)
    s.win(Bk,0.500,0.95,0.9,2.7)
    s.win(Bk,0.750,0.95,0.9,2.7)
    s.win(F,0.500,1.15,0.1,2.3,'door')
    s.steps(F,0.5,w=1.9,top=0.32,n=2)
    s.band(U0,U1,V0,V1,2.82,3.05,mat='trim',off=0.09)  # brick belt course
    s.box(CU-3.2,CU+3.2,V0-3.6,V0,0,2.7,mat='wall')  # rear addition, lower than main mass
    s.roof_shed_v(CU-3.2,CU+3.2,V0-3.6,V0,2.55,3.0)
    s.win(F,0.5,0.62,4.55,5.35,'disc')  # decorative-shingle gable vent, in front gable plane
    s.chimney(CU+1.8,CV+0,2.80,7.5,0.62)  # documented chimney
    s.band(U0,U1,V0,V1,EAVE-0.28,EAVE,mat='trim',off=0.07)  # cornice/eaves band on modelled walls
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.4m/total 6.2m from form stories + photo proportion.",photo_credit="NRHP nomination Photos PDF / Historic Building Form")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
