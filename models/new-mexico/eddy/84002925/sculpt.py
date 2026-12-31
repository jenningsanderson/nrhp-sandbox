#!/usr/bin/env python3
"""Hodges-Runyan-Brainard House (84002925), 504 W. Quay Ave., Artesia.
Evidence read/viewed: NPS nomination Section 7 read; Photos PDF viewed (looking northeast). Hodges-Runyan-Brainard small 1.5-story gable cottage artificial stone shotgun rectangular, porch across front, wooden shed room rear, shingled gabled roof wood gable ends windows pent roof gable base, wrought-iron porch supports replacements, rock-face blocks smooth lintels/sills painted white.
MATCH: Score 90.0 point-in-footprint, 162m2 ML trace at 504 W. Quay even address north side front south (photo looking NE, road evidence). Anchor unverified.
Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u along front facade at 180deg, v outward to front (+v = front);
model envelope 10.5x13.0m centred at offset (0.0,0.0) from anchor.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="84002925"; NAME='Hodges-Runyan-Brainard House'; GERS="80cfff1b-691c-455a-b633-c72665062a58"
ANG=180; EAVE=3.6; TOTAL=6.9; W=10.5; D=13.0
OU=0.0; OV=0.0
WALL=[0.86, 0.84, 0.78, 1]; ROOF=[0.46, 0.44, 0.42, 1]; ACCENT=[0.6, 0.56, 0.5, 1]; TEXTURE="ashlar"
ANCHOR=(-104.4028726,32.841372575)
FOOTPRINTS=[
 {'gersId': '80cfff1b-691c-455a-b633-c72665062a58', 'version': 4, 'outline': [[-104.4029428, 32.8414292], [-104.4029435, 32.8413165], [-104.4028024, 32.841316], [-104.4028017, 32.8414286]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000280a99d0c9195ac021f3b7f3b36b4040b1a888d3c9195ac0e78a5242b06b404005b0b783c7195ac0ffcc203eb06b40407c11c880c7195ac0a475afeeb36b4040280a99d0c9195ac021f3b7f3b36b4040",-104.4028726,32.841372575)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2; U0=OU-W2; U1=OU+W2; V0=OV-D2; V1=OV+D2
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(U0,U1,V0+2.2,V1-1.9,0,EAVE)
    s.roof_gable(U0,U1,V0+2.2,V1-1.9,EAVE,TOTAL,axis='v',over=0.45)
    s.walls(U0+0.7,U1-0.7,V0,V0+2.2,0,2.9)
    s.roof_shed_v(U0+0.7,U1-0.7,V0,V0+2.2,2.7,3.4)
    CF=((U0,V1-1.9),(U1,V1-1.9))
    s.win(CF,0.34,1.15,0.2,2.75,'door'); s.win(CF,0.72,1.05,1.0,2.75)
    s.win(CF,0.5,0.85,4.5,5.7)
    for t in (0.3,0.58,0.84):
        s.win(Lf,t,0.95,1.0,2.75); s.win(Rt,t,0.95,1.0,2.75)
    s.box(U0,U1,V1-1.9,V1,0,0.35,mat='trim')
    s.box(U0-0.15,U1+0.15,V1-2.05,V1+0.15,2.85,3.15,mat='roof')
    for i in range(4): s.column(U0+0.7+i*(W-1.4)/3,V1-0.35,0.35,2.85,0.055)
    s.band(U0,U1,V0+2.2,V1-1.9,3.55,3.8,mat='roof',off=0.16)
    s.steps(F,0.34,w=2.0,top=0.35,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'1.5 stories front-gable shotgun from Section 7/photo.',photo_credit='NRHP nomination Photos PDF')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
