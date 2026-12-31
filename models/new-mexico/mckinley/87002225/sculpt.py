#!/usr/bin/env python3
"""Lebanon Lodge No. 22 (87002225), 106 W. Aztec, Gallup.
Evidence: 1932 two-story flat-roof Decorative Brick blond brick, symmetrical facade, concrete parapet cap/band, embossed Masonic symbols, square metal casements decorative lintels/keystone shields/concrete sills, classical central entrance pediment/entablature four steps up. Photo viewed.
MATCH: nearest 16.3m on Aztec Ave (score 23.7); merged 3367m2 block candidate rejected; assumptive nearest. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 13.4m at 20deg, v depth 28m, front facade at +v, centre offset (1.3,-3.0).
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="87002225"; NAME='Lebanon Lodge No. 22'; GERS="195ff525-1a17-4303-9a0d-fd0f88ab8cf2"
ANG=20; EAVE=8.6; TOTAL=9.6; W=13.4; D=28; CU=1.3; CV=-3.0
WALL=[0.84, 0.69, 0.47, 1]; ROOF=[0.3, 0.28, 0.26, 1]; ACCENT=[0.14, 0.18, 0.22, 1]; TEXTURE='brick'
ANCHOR=(-108.7415563,35.5267651)
FOOTPRINTS=[
 {'gersId': '195ff525-1a17-4303-9a0d-fd0f88ab8cf2', 'version': 1, 'outline': [[-108.7416835, 35.5268746], [-108.7415662, 35.5266146], [-108.7414291, 35.5266556], [-108.7415464, 35.5269156], [-108.7416835, 35.5268746]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('01030000000100000005000000e61e12be772f5bc0ea0b7ca070c341406a3414d2752f5bc04e4c721b68c3414060330a93732f5bc0ac20617369c34140dc1d087f752f5bc049e06af871c34140e61e12be772f5bc0ea0b7ca070c34140',-108.7415563,35.5267651)
T,_th=uv_transform(ANG)
U0,U1,V0,V1=CU-W/2,CU+W/2,CV-D/2,CV+D/2
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    # Stage 6 fix round (see README); stage 5: (judge HELD): dark casements (cream blank fixed), concrete cap+band, keystone shields/sills, Masonic disc+square/compass, columned pedimented entry, side reduced to 3 bays/party side blank
    s=UVSculptor(PTS,T,_th)
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.box(U0-0.18,U1+0.18,V0-0.18,V1+0.18,EAVE,TOTAL-0.1,mat='trim')  # concrete parapet cap
    s.band(U0,U1,V0,V1,EAVE-0.85,EAVE-0.45,mat='trim',off=0.1)  # concrete band
    # square casements with keystone shields + concrete sills, dark glass
    for t in (0.16,0.5,0.84):
        s.win(F,t,1.25,5.25,7.35,'rect')
        u=U0+W*t; s.win(F,t,0.62,7.55,8.05,'disc')
        s.box(u-0.8,u+0.8,V1,V1+0.2,4.98,5.2,mat='trim')
    for t in (0.16,0.84): s.win(F,t,1.25,1.15,3.3,'rect')
    for t in (0.24,0.52,0.8): s.win(Rt,t,1.05,5.25,7.25,'rect')  # ~3 side bays, other side party
    # embossed Masonic symbols: disc + square/compass bars on facade
    s.win(F,0.5,1.45,4.0,5.15,'disc')  # enlarged Masonic emblem disc
    s.box(CU-0.85,CU+0.85,V1+0.05,V1+0.2,3.68,3.9,mat='accent')  # square base bar, dark contrast
    s.box(CU-0.11,CU+0.11,V1+0.05,V1+0.2,3.9,4.75,mat='accent')  # compass vertical
    s.box(CU-0.62,CU-0.4,V1+0.05,V1+0.2,4.05,4.55,mat='accent'); s.box(CU+0.4,CU+0.62,V1+0.05,V1+0.2,4.05,4.55,mat='accent')  # compass legs
    # classical central entrance: columns, entablature, triangular pediment, steps
    for u in (CU-1.55,CU+1.55): s.column(u,V1+0.85,0.75,3.55,0.19,mat='trim')
    s.box(CU-2.05,CU+2.05,V1-0.1,V1+1.15,3.55,3.9,mat='trim')
    s.roof_gable(CU-2.05,CU+2.05,V1-0.1,V1+1.15,3.9,4.85,axis='v',over=0.12,mat='trim',gable='wall')
    s.win(F,0.5,1.75,0.75,3.45,'door')
    s.steps(F,0.5,w=3.0,top=0.75,n=4)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 8.6m/total 9.6m from nomination form + photo proportion; Overture height not relied on.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=6,texture_from_stage=6,wall_color_from_stage=6))  # stage 6: light texture + wall baseColorFactor
if __name__=="__main__":
    main()
