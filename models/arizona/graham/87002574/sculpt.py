#!/usr/bin/env python3
"""Olney, George A., House (87002574), 1104 Central, Safford.
Evidence: 1890 Western Colonial Revival brick 2 stories 50x40ft, hip roof asphalt, plain boxed cornice, 1/1 windows focal window second story, central entry sidelights/transom, full-length porch/veranda, oval vent at pediment, corbeled brick chimney; form+photo viewed (Text not digitized).
MATCH: chosen GERS 11ab8210-13ff-4287-845e-da93ccb26cb9 score 17.5 dist 45.1m area 256.5m2 name 'George A. Olney House'. named footprint 45m south chosen over nearer unnamed; identity_held
Anchor = footprint ring vertex-mean, never NRHP point. Frame u=21.7m at -2.1deg, v=14.0m, front +v long side (street side inferred).
Stage-5 fix: shrunk to 50x40 ft; attached two-level full-length veranda, focal upper window, pediment oval vent, corbeled chimney. Modelled block 15.2x12.2 m centred on footprint bbox centre (CU,CV); openings/porch on modelled walls, not footprint bbox.
No procedural generator; explicit dimensions/features from evidence above."""
import sys
from pathlib import Path
REF="87002574"; NAME='Olney, George A., House'; GERS="11ab8210-13ff-4287-845e-da93ccb26cb9"
ANG=-2.1; EAVE=6.8; TOTAL=8.8; W=15.24; D=12.19  # modelled dims (stage-5), footprint bbox 21.7x14.0 m
WALL=[0.6, 0.38, 0.3, 1]; ROOF=[0.42, 0.36, 0.3, 1]; ACCENT=[0.25,0.27,0.3,1]; TEXTURE="brick"
ANCHOR=(-109.71157163,32.82735620)
FOOTPRINTS=[{'gersId': '11ab8210-13ff-4287-845e-da93ccb26cb9', 'version': 2, 'outline': [[-109.711515, 32.8274068], [-109.7116541, 32.8274066], [-109.7116541, 32.8273701], [-109.7117159, 32.82737], [-109.7117157, 32.8272863], [-109.7115149, 32.8272866], [-109.7115149, 32.8272948], [-109.7114866, 32.8272948], [-109.7114867, 32.8273977], [-109.711515, 32.8273977], [-109.711515, 32.8274068]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000b00000043e73576896d5bc0773e4d77e86940401e64a3bd8b6d5bc04ebf9f75e86940401e64a3bd8b6d5bc019987043e7694040c4a2d8c08c6d5bc084d89942e76940402fe301c08c6d5bc0e4767984e46940407887ca75896d5bc0a3b5fd86e46940407887ca75896d5bc04f13c7cbe4694040b4a217ff886d5bc04f13c7cbe46940407e0283ff886d5bc08f24f72ae869404043e73576896d5bc08f24f72ae869404043e73576896d5bc0773e4d77e8694040",-109.71157163,32.82735620)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2; CU=-2.67; CV=-1.22  # footprint bbox centre in uv frame
U0,U1,V0,V1=CU-W2,CU+W2,CV-D2,CV+D2  # modelled walls
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.roof_hip(U0,U1,V0,V1,EAVE,TOTAL,5.75,over=0.45)
    s.roof_gable(CU-2.1,CU+2.1,V1-2.3,V1+0.3,EAVE-0.15,EAVE+1.55,axis='v',over=0.25)  # front pediment/cross gable
    s.win(((CU-2.1,V1+0.3),(CU+2.1,V1+0.3)),0.5,0.62,EAVE+0.35,EAVE+1.05,'disc')  # pediment vent, in pediment plane
    s.win(F,0.160,1.0,0.95,2.85)
    s.win(F,0.160,1.0,4.05,5.9)
    s.win(F,0.340,1.0,0.95,2.85)
    s.win(F,0.340,1.0,4.05,5.9)
    s.win(F,0.660,1.0,0.95,2.85)
    s.win(F,0.660,1.0,4.05,5.9)
    s.win(F,0.840,1.0,0.95,2.85)
    s.win(F,0.840,1.0,4.05,5.9)
    s.win(Lf,0.250,0.95,0.95,2.85)
    s.win(Lf,0.250,0.95,4.05,5.9)
    s.win(Lf,0.500,0.95,0.95,2.85)
    s.win(Lf,0.500,0.95,4.05,5.9)
    s.win(Lf,0.750,0.95,0.95,2.85)
    s.win(Lf,0.750,0.95,4.05,5.9)
    s.win(Rt,0.250,0.95,0.95,2.85)
    s.win(Rt,0.250,0.95,4.05,5.9)
    s.win(Rt,0.500,0.95,0.95,2.85)
    s.win(Rt,0.500,0.95,4.05,5.9)
    s.win(Rt,0.750,0.95,0.95,2.85)
    s.win(Rt,0.750,0.95,4.05,5.9)
    s.win(Bk,0.200,0.95,0.95,2.85)
    s.win(Bk,0.200,0.95,4.05,5.9)
    s.win(Bk,0.400,0.95,0.95,2.85)
    s.win(Bk,0.400,0.95,4.05,5.9)
    s.win(Bk,0.600,0.95,0.95,2.85)
    s.win(Bk,0.600,0.95,4.05,5.9)
    s.win(Bk,0.800,0.95,0.95,2.85)
    s.win(Bk,0.800,0.95,4.05,5.9)
    s.win(F,0.500,1.15,0.1,2.3,'door')
    s.box(-9.84,4.49,V1,V1+1.85,0,0.18,mat='trim')  # porch deck attached to front wall
    s.box(-9.84,4.49,V1,V1+1.85,3.02,3.22,mat='trim')  # upper veranda deck
    s.roof_hip(-9.84,4.49,V1-0.05,V1+1.85,6.05,6.7,1.55,over=0.22)  # veranda roof attached to front wall
    s.rail(((-9.84,V1+1.77),(-3.52,V1+1.77)),3.22,4.05,n=9)  # upper veranda rail
    s.rail(((-1.82,V1+1.77),(4.49,V1+1.77)),3.22,4.05,n=9)
    s.column(-9.54,V1+1.57,0.18,6.07,0.13)  # porch column under porch roof edge
    s.column(-4.96,V1+1.57,0.18,6.07,0.13)  # porch column under porch roof edge
    s.column(-0.38,V1+1.57,0.18,6.07,0.13)  # porch column under porch roof edge
    s.column(4.19,V1+1.57,0.18,6.07,0.13)  # porch column under porch roof edge
    s.steps(((-9.84,V1+1.85),(4.49,V1+1.85)),0.5,w=2.0,top=0.3,n=2)
    s.win(F,0.5,1.15,4.15,6.05,'arch')  # focal second-storey window
    s.chimney(CU+2.0,CV+0,6.20,9.4,0.75)  # documented chimney
    s.band(U0,U1,V0,V1,EAVE-0.28,EAVE,mat='trim',off=0.07)  # cornice/eaves band on modelled walls
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.8m/total 8.6m from form stories + photo proportion.",photo_credit="NRHP nomination Photos PDF / Historic Building Form")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
