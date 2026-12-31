#!/usr/bin/env python3
"""Lukins, F. L., House (84002928), 801 W. Richardson Ave., Artesia.
Evidence read/viewed: NPS nomination Section 7 read; Photos PDF viewed (looking southwest). F.L. Lukins one-story artificial stone Queen Anne, projecting angular entrance recessed under corner porch wooden Doric columns, rectangular plan small east wing, hipped asbestos roof two small dormers pitch up at eaves, clapboard rear, rock-face black penciled mortar smooth lintels/sills belt course near foundation.
MATCH: Assumptive nearest <=25m: 177m2 ML footprint 7.8m SE of point south side W. Richardson odd address front north (road evidence); score 32.2. Anchor unverified.
Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u along front facade at 0deg, v outward to front (+v = front);
model envelope 14.5x12.0m centred at offset (0.0,0.0) from anchor.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="84002928"; NAME='Lukins, F. L., House'; GERS="d75786d1-efd7-469b-9612-d343ae9e653f"
ANG=0; EAVE=3.8; TOTAL=6.3; W=14.5; D=12.0
OU=0.0; OV=0.0
WALL=[0.7, 0.66, 0.6, 1]; ROOF=[0.48, 0.46, 0.44, 1]; ACCENT=[0.15, 0.19, 0.23, 1]; TEXTURE="ashlar"
ANCHOR=(-104.40631880000001,32.8397292)
FOOTPRINTS=[
 {'gersId': 'd75786d1-efd7-469b-9612-d343ae9e653f', 'version': 4, 'outline': [[-104.4063926, 32.8398105], [-104.4063974, 32.8396642], [-104.4062983, 32.8396619], [-104.4062965, 32.8397159], [-104.4062655, 32.8397152], [-104.4062625, 32.8398075]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000700000088951b56021a5ac0302b14e97e6b40407c8b3d6a021a5ac09e4fd31d7a6b4040e8ba95ca001a5ac03f19880a7a6b4040acfe08c3001a5ac0323784cf7b6b40408fff0241001a5ac020faa4c97b6b4040d6c56d34001a5ac0bfb7e9cf7e6b404088951b56021a5ac0302b14e97e6b4040",-104.40631880000001,32.8397292)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2; U0=OU-W2; U1=OU+W2; V0=OV-D2; V1=OV+D2
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(U0,U1-2.2,V0,V1-1.8,0,EAVE)
    s.roof_hip(U0,U1-2.2,V0,V1-1.8,EAVE,TOTAL,3.0,over=0.55)
    s.walls(U1-2.2,U1,V0+2,V1-3.2,0,3.05,mat='roof')  # small east wing demoted below stone core
    s.roof_hip(U1-2.2,U1,V0+2,V1-3.2,3.3,4.7,1.0,over=0.3)
    CF=((U0,V1-1.8),(U1-2.2,V1-1.8))
    for t in (0.18,0.45,0.72): s.win(CF,t,1.05,1.0,2.85)
    Rt=((U1,V1-3.2),(U1,V0+2)); Bk=((U1-2.2,V0),(U0,V0))
    for t in (0.3,0.65):
        s.win(Lf,t,1.0,1.0,2.85); s.win(Rt,t,1.0,1.0,2.85)  # rear sash moved to clapboard plane below
    s.prism([(OU+1.2,V1-1.8),(U1,V1-1.8),(U1,V1),(OU+2.6,V1)],0,0.35,mat='trim',cap='trim')  # corner porch floor
    s.prism([(OU+1.7,V1-1.8),(U1-0.7,V1-1.8),(U1-0.7,V1-0.55),(OU+2.7,V1-0.55)],0.35,2.95,mat='wall')  # projecting angular entrance
    s.win(((OU+2.7,V1-0.55),(U1-0.7,V1-0.55)),0.5,1.2,0.35,2.8,'door')
    s.box(OU+1.0,U1+0.15,V1-1.95,V1+0.15,3.0,3.35,mat='roof')
    for cu,cv in ((OU+2.4,V1-0.35),(U1-0.4,V1-0.35),(U1-0.4,V1-1.6)):
        s.column(cu,cv,0.35,3.0,0.12)
    s.dormer(OU-2.6,V1-2.9,'N',4.45,w=1.1,h=1.1,depth=1.25)  # two small dormers at documented scale
    s.dormer(OU+1.8,V1-2.9,'N',4.45,w=1.1,h=1.1,depth=1.25)
    s.band(U0,U1-2.2,V0,V1-1.8,0.45,0.95,mat='accent',off=0.13)  # belt course near foundation, dark read
    s.band(U0,U1-2.2,V0,V1-1.8,0.95,1.12,mat='trim',off=0.1)  # smooth sill course above belt
    for k in range(6):  # black penciled mortar coursing on stone walls
        zz=1.35+k*0.42; s.band(U0,U1-2.2,V0,V1-1.8,zz,zz+0.055,mat='accent',off=0.045)
    s.box(U0+0.08,U1-2.28,V0-0.1,V0,0.15,EAVE,mat='trim')  # clapboard rear panel, proud of stone
    for k in range(9):  # clapboard shadow lines
        zz=0.55+k*0.36; s.box(U0+0.08,U1-2.28,V0-0.14,V0-0.1,zz,zz+0.05,mat='accent')
    for t in (0.3,0.65): s.win(((U1-2.2,V0-0.14),(U0,V0-0.14)),t,1.0,1.0,2.85)  # rear sash on clapboard plane
    s.chimney(OU-3.5,OV,5.4,6.8,0.6,mat='wall')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'One story + hip/dormers from Section 7/photo.',photo_credit='NRHP nomination Photos PDF')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=6,texture_from_stage=6,wall_color_from_stage=6))  # explicit baseColorFactor on every material
if __name__=="__main__":
    main()
