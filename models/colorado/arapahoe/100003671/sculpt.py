#!/usr/bin/env python3
"""Littleton Post Office (100003671), 5753 S. Prince St., Littleton, Colorado.
Evidence: Section 7 read, Photos PDF placeholder (text-only): 1939 one-story red-brown brick Colonial Revival post office side-gable copper standing-seam roof full basement, dentil cornice, cast stone water table/sills/lintels, wood cupola centered above east main entrance, oversized 12/12 windows, 1962 L flat-roof addition west/north matching brick.
MATCH: score115 point-in+name+address margin91; 1292m2 incl addition.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at -0.5deg, W=43.9m D=32.9m centred CU=-4.14 CV=2.69 (footprint extents); front facade +v.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="100003671"; NAME='Littleton Post Office'; GERS="7a805ae9-f814-4236-af4d-0d8b368c381e"
ANG=-0.5; EAVE=4.6; TOTAL=7.0; W=43.9; D=32.9; CU=-4.14; CV=2.69
WALL=[0.58, 0.36, 0.3, 1]; ROOF=[0.42, 0.5, 0.46, 1]; ACCENT=[0.88, 0.85, 0.78, 1]; TEXTURE='brick'
ANCHOR=(-105.01660466000001,39.6129588)
FOOTPRINTS=[
 {'gersId': '7a805ae9-f814-4236-af4d-0d8b368c381e', 'version': 2, 'outline': [[-105.0164076, 39.6131308], [-105.0169069, 39.6131339], [-105.0169086, 39.6129735], [-105.0168239, 39.612973], [-105.0168253, 39.6128462], [-105.0164852, 39.6128441], [-105.0164854, 39.6128336], [-105.0163984, 39.612833], [-105.0163965, 39.6130099], [-105.0164088, 39.61301], [-105.0164076, 39.6131308]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000B000000F95976D20C415AC0CD15EF117BCE4340E9A4AD0015415AC0D348F02B7BCE43405A01CF0715415AC047E867EA75CE4340A3128DA413415AC05E2A36E675CE4340B44F6CAA13415AC02B3D89BE71CE43408EB7F0170E415AC0F585EBAC71CE43402277C7180E415AC0EAF1D65471CE43403BEDDFAB0C415AC06D74CE4F71CE434035D1E7A30C415AC0E74FC01B77CE434076D77ED70C415AC07C0F971C77CE4340F95976D20C415AC0CD15EF117BCE4340",-105.01660466000001,39.6129588)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((CU-W2,CV+D2),(CU+W2,CV+D2)); Bk=((CU+W2,CV-D2),(CU-W2,CV-D2)); Lf=((CU-W2,CV-D2),(CU-W2,CV+D2)); Rt=((CU+W2,CV+D2),(CU+W2,CV-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(CU-W2,CU+W2,CV-D2,CV+D2,0,EAVE)
    s.roof_gable(CU-W2,CU+W2,CV-D2,CV+D2,EAVE,TOTAL,axis='u',over=0.35)
    # Stage 2: openings/features (bays hand-specified from evidence)
    FB=7; SB=5
    for i,(h0,h1) in enumerate([(0.9, 4.05)]):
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
    s.box(CU-0.8,CU+0.8,CV-0.8,CV+0.8,6.6,7.9,mat='trim')
    s.pyramid(CU,CV,1.0,1.0,7.9,8.8)
    s.steps(F,0.5,w=3.0,top=0.8,n=4)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Overture 4.71m ~eave; total ridge 7.0, cupola above.',photo_credit='NRHP nomination Photos/Text PDF')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
