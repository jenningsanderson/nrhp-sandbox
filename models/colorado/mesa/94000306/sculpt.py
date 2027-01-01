#!/usr/bin/env python3
"""Saddlehorn Caretaker's House and Garage (94000306), Colorado National Monument, Grand Junction, Colorado.
Evidence: Section 7 + Photo 1 viewed: NPS Rustic CCC native red sandstone caretaker residence one-story rectangular cedar shake gable entry gablet, stone chimney; garage separate footprint not modelled.
MATCH: score56 dist9m name margin10 over garage candidate; residence 134m2 chosen, garage rejected as ancillary.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 10.6deg, W=15.1m D=8.8m centred CU=0.0 CV=0.0 (footprint extents); front facade +v.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="94000306"; NAME="Saddlehorn Caretaker's House and Garage"; GERS="d83e2c7e-5d7a-46c8-926a-e27a50d387cb"
ANG=10.6; EAVE=3.3; TOTAL=5.8; W=15.1; D=8.8; CU=0.0; CV=0.0
WALL=[0.72, 0.54, 0.42, 1]; ROOF=[0.5, 0.44, 0.38, 1]; ACCENT=[0.7, 0.56, 0.44, 1]; TEXTURE='sandstone'
ANCHOR=(-108.7337444,39.101598575)
FOOTPRINTS=[
 {'gersId': 'd83e2c7e-5d7a-46c8-926a-e27a50d387cb', 'version': 2, 'outline': [[-108.7336683, 39.1016502], [-108.7338395, 39.1016252], [-108.7338205, 39.1015469], [-108.7336493, 39.101572], [-108.7336683, 39.1016502]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000002AA7E26BF42E5BC0E150AEDF028D4340D540F339F72E5BC08839F70D028D4340992842EAF62E5BC04E41237DFF8C4340EE8E311CF42E5BC03B18B14F008D43402AA7E26BF42E5BC0E150AEDF028D4340",-108.7337444,39.101598575)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((CU-W2,CV+D2),(CU+W2,CV+D2)); Bk=((CU+W2,CV-D2),(CU-W2,CV-D2)); Lf=((CU-W2,CV-D2),(CU-W2,CV+D2)); Rt=((CU+W2,CV+D2),(CU+W2,CV-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(CU-W2,CU+W2,CV-D2,CV+D2,0,EAVE)
    s.roof_gable(CU-W2,CU+W2,CV-D2,CV+D2,EAVE,TOTAL,axis='u',over=0.35)
    # Stage 2: openings/features (bays hand-specified from evidence)
    FB=3; SB=2
    for i,(h0,h1) in enumerate([(0.9, 2.75)]):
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
    s.box(CU-1.7,CU+1.7,CV+D2,CV+D2+1.5,0,3.1,mat='wall')
    s.roof_gable(CU-1.7,CU+1.7,CV+D2,CV+D2+1.5,3.1,4.5,axis='v',over=0.2)
    s.chimney(CU+3,CV,4.8,6.8,0.7,mat='accent')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Overture 3.66m ~eave/ridge mid; form.',photo_credit='NRHP nomination Photos/Text PDF')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
