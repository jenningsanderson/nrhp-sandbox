#!/usr/bin/env python3
"""Wickersham, David, House (87002583), 1101 Fifth Ave., Safford.
Evidence: 1930 Craftsman Bungalow wood frame shingle siding 1.5 stories 40x30ft, low-pitch gable shed dormer central brick chimney, wide overhang exposed rafters, eight-light multi-pane over single windows, six-light door, verandah porch square wood columns on brick piers triangular knee braces; form+photo viewed (Text not digitized).
MATCH: chosen GERS 0435d87e-ae80-4809-9a1c-a359a899e2c6 score 35.4 dist 22.8m area 297.5m2 name 'David Wickersham House'. 2 contributing; garage/porte-cochere not modelled
Anchor = footprint ring vertex-mean, never NRHP point. Frame u=24.2m at -14.2deg, v=18.1m, front +v long side (street side inferred).
Stage-5 fix: shrunk to 40x30 ft; verandah porch square columns on brick piers with knee braces attached, wide shed dormer, central chimney, exposed-rafter brackets. Modelled block 12.2x9.1 m centred on footprint bbox centre (CU,CV); openings/porch on modelled walls, not footprint bbox.
No procedural generator; explicit dimensions/features from evidence above."""
import sys
from pathlib import Path
REF="87002583"; NAME='Wickersham, David, House'; GERS="0435d87e-ae80-4809-9a1c-a359a899e2c6"
ANG=-14.2; EAVE=3.8; TOTAL=6.4; W=12.19; D=9.14  # modelled dims (stage-5), footprint bbox 24.2x18.1 m
WALL=[0.72, 0.62, 0.48, 1]; ROOF=[0.4, 0.34, 0.28, 1]; ACCENT=[0.25,0.27,0.3,1]; TEXTURE="wood"
ANCHOR=(-109.71209533,32.82725475)
FOOTPRINTS=[{'gersId': '0435d87e-ae80-4809-9a1c-a359a899e2c6', 'version': 2, 'outline': [[-109.7121193, 32.8273217], [-109.7121994, 32.8273227], [-109.7122012, 32.8272273], [-109.7121736, 32.827227], [-109.7121748, 32.8271662], [-109.7119797, 32.8271636], [-109.7119784, 32.8272291], [-109.7119922, 32.8272293], [-109.711991, 32.827296], [-109.7121197, 32.8272977], [-109.7121193, 32.8273217]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000b0000006d16d45c936d5bc0b4626eade5694040c6cecaac946d5bc085ded1b5e5694040018b57b4946d5bc0dfed8b95e2694040c6449440946d5bc021af0793e269404043c29c45946d5bc0a5ad0095e06940409eba4d13916d5bc08738317fe069404057ddd90d916d5bc05666a5a4e26940407480bb47916d5bc080e552a6e2694040f702b342916d5bc0490ed8d5e46940409795815e936d5bc02cc71ae4e46940406d16d45c936d5bc0b4626eade5694040",-109.71209533,32.82725475)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2; CU=0.84; CV=-2.25  # footprint bbox centre in uv frame
U0,U1,V0,V1=CU-W2,CU+W2,CV-D2,CV+D2  # modelled walls
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.roof_gable(U0,U1,V0,V1,EAVE,TOTAL,axis='u',over=0.45)
    s.win(F,0.180,1.0,0.9,2.7)
    s.win(F,0.820,1.0,0.9,2.7)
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
    s.box(-4.89,6.57,V1,V1+1.85,0,0.18,mat='trim')  # porch deck attached to front wall
    s.roof_shed_v(-4.89,6.57,V1-0.05,V1+1.85,3.28,2.95,over=0.25)  # verandah roof attached to front wall
    s.box(-4.85,-4.33,V1+1.33,V1+1.83,0.18,1.05,mat='wall')  # brick pier
    s.box(-4.72,-4.46,V1+1.45,V1+1.71,1.05,2.97,mat='trim')  # square wood column
    s.box(-4.99,-4.19,V1+1.30,V1+1.77,2.47,2.6700000000000004,mat='trim')  # knee brace
    s.box(-1.23,-0.71,V1+1.33,V1+1.83,0.18,1.05,mat='wall')  # brick pier
    s.box(-1.10,-0.84,V1+1.45,V1+1.71,1.05,2.97,mat='trim')  # square wood column
    s.box(-1.37,-0.57,V1+1.30,V1+1.77,2.47,2.6700000000000004,mat='trim')  # knee brace
    s.box(2.39,2.91,V1+1.33,V1+1.83,0.18,1.05,mat='wall')  # brick pier
    s.box(2.52,2.78,V1+1.45,V1+1.71,1.05,2.97,mat='trim')  # square wood column
    s.box(2.25,3.05,V1+1.30,V1+1.77,2.47,2.6700000000000004,mat='trim')  # knee brace
    s.box(6.01,6.53,V1+1.33,V1+1.83,0.18,1.05,mat='wall')  # brick pier
    s.box(6.14,6.40,V1+1.45,V1+1.71,1.05,2.97,mat='trim')  # square wood column
    s.box(5.87,6.67,V1+1.30,V1+1.77,2.47,2.6700000000000004,mat='trim')  # knee brace
    s.steps(((-4.89,V1+1.85),(6.57,V1+1.85)),0.5,w=2.0,top=0.3,n=2)
    s.walls(CU-2.7,CU+2.7,V1-1.7,V1-0.15,4.15,5.45,sides='EWN')  # shed dormer cheeks/front
    s.roof_shed_v(CU-2.7,CU+2.7,V1-1.7,V1-0.15,5.75,5.45,over=0.18)
    s.win(((CU-2.7,V1-0.15),(CU+2.7,V1-0.15)),0.5,3.4,4.4,5.3)
    s.brackets(F,EAVE-0.08,n=10)  # exposed rafters
    s.chimney(CU+0,CV+0,3.20,7.1,0.65)  # documented chimney
    s.band(U0,U1,V0,V1,EAVE-0.28,EAVE,mat='trim',off=0.07)  # cornice/eaves band on modelled walls
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.8m/total 6.6m from form stories + photo proportion.",photo_credit="NRHP nomination Photos PDF / Historic Building Form")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
