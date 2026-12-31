#!/usr/bin/env python3
"""Woman's Club (87002586), 215 Main, Safford.
Evidence: 1930 Bungalow/Period Revival rough-cut ashlar stone 40x30ft, hip roof wood shingle plain boxed cornice, 4/4 metal sash casements, double wide carved wood doors with screen, no porch; form+photo+text viewed.
MATCH: chosen GERS 1041e613-cdd0-4f5a-acd4-b8e5e0f6ce93 score 39.0 dist 16.0m area 250.9m2 name "GFWC Woman's Club of Safford". Score>=34 with margin.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u=23.9m at 41.6deg, v=21.2m, front +v long side (street side inferred).
Stage-5 fix: shrunk to 40x30 ft (was 23.9x21.2 m bbox); regular 4/4 casement rhythm on all elevations, emphasised double carved doors, larger chimney; no porch. Modelled block 12.2x9.1 m centred on footprint bbox centre (CU,CV); openings/porch on modelled walls, not footprint bbox.
No procedural generator; explicit dimensions/features from evidence above."""
import sys
from pathlib import Path
REF="87002586"; NAME="Woman's Club"; GERS="1041e613-cdd0-4f5a-acd4-b8e5e0f6ce93"
ANG=41.6; EAVE=3.8; TOTAL=6.2; W=12.19; D=9.14  # modelled dims (stage-5), footprint bbox 23.9x21.2 m
WALL=[0.66, 0.58, 0.48, 1]; ROOF=[0.42, 0.36, 0.3, 1]; ACCENT=[0.25,0.27,0.3,1]; TEXTURE="stone"
ANCHOR=(-109.70978486,32.83302081)
FOOTPRINTS=[{'gersId': '1041e613-cdd0-4f5a-acd4-b8e5e0f6ce93', 'version': 2, 'outline': [[-109.70979, 32.8330576], [-109.7098817, 32.8330583], [-109.7098829, 32.8329613], [-109.7097852, 32.8329605], [-109.7097853, 32.832954], [-109.7096803, 32.8329531], [-109.7096787, 32.833092], [-109.7097896, 32.8330929], [-109.70979, 32.8330576]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000009000000c84109336d6d5bc095d7a5a1a16a4040d961a7b36e6d5bc0a71485a7a16a404056dfafb86e6d5bc0b52ad3799e6a4040d44be71e6d6d5bc00e2e1d739e6a40409eab521f6d6d5bc04489963c9e6a404064c7eb666b6d5bc008cd09359e6a4040bdca35606b6d5bc0954737c2a26a40409ec25b316d6d5bc0d003c4c9a26a4040c84109336d6d5bc095d7a5a1a16a4040",-109.70978486,32.83302081)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2; CU=0.71; CV=-1.49  # footprint bbox centre in uv frame
U0,U1,V0,V1=CU-W2,CU+W2,CV-D2,CV+D2  # modelled walls
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.roof_hip(U0,U1,V0,V1,EAVE,TOTAL,4.22,over=0.45)
    s.win(F,0.140,1.0,0.9,2.7)
    s.win(F,0.340,1.0,0.9,2.7)
    s.win(F,0.660,1.0,0.9,2.7)
    s.win(F,0.860,1.0,0.9,2.7)
    s.win(Lf,0.250,0.95,0.9,2.7)
    s.win(Lf,0.500,0.95,0.9,2.7)
    s.win(Lf,0.750,0.95,0.9,2.7)
    s.win(Rt,0.250,0.95,0.9,2.7)
    s.win(Rt,0.500,0.95,0.9,2.7)
    s.win(Rt,0.750,0.95,0.9,2.7)
    s.win(Bk,0.250,0.95,0.9,2.7)
    s.win(Bk,0.500,0.95,0.9,2.7)
    s.win(Bk,0.750,0.95,0.9,2.7)
    s.win(F,0.500,1.8,0.1,2.3,'door')
    s.steps(F,0.5,w=1.9,top=0.32,n=2)
    s.chimney(CU+2.0,CV+0,3.20,6.9,0.8)  # documented chimney
    s.band(U0,U1,V0,V1,EAVE-0.28,EAVE,mat='trim',off=0.07)  # cornice/eaves band on modelled walls
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.8m/total 6.0m from form stories + photo proportion.",photo_credit="NRHP nomination Photos PDF / Historic Building Form")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
