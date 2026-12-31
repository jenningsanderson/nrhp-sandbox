#!/usr/bin/env python3
"""Newton County American Legion Post No. 89 Hut (07000148), MS 15 N, 0.4 mi. N of jct. Country Club Rd., Decatur.
Evidence: 1934 one-story horizontal-log Rustic hut on brick piers, north-south axis, west main facade, dual-pitched hip roof with broad eaves over three-quarter wrap gallery on double log pillars with Y-braces, two front gablets, brick end chimneys, 8/1 front and 6/6 side sash, French doors flanking center door. Photos 1-2 viewed.
MATCH: NPS point ~1 km east of building; corrected coords 32.4200,-89.1102 (14051 MS-15) give footprint at point, area ~715 m2 incl gallery roof, 36.6x21.2 m. Fresh Overture 2026-12-16.0 fetch, flagged reassigned. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u along facade at 90deg, +v toward front (180deg from east). Blocks (ou,ov,W,D,eave,roof): [(5, 0, 30, 13, 3.6, 'hip')].
No procedural generator; explicit dimensions from evidence above. Stage-5 fix round addressing the independent judge's largest discrepancy; still HELD pending re-judge."""
import math, sys
from pathlib import Path
REF='07000148'; NAME='Newton County American Legion Post No. 89 Hut'; GERS='290fe221-79b0-4ece-b180-d832d50a065a'
ANG=90; EAVE=3.6; TOTAL=5.6; W=30; D=13
WALL=[0.35, 0.24, 0.15, 1]; ROOF=[0.42, 0.36, 0.3, 1]; ACCENT=[0.15, 0.19, 0.23, 1]; TEXTURE='board'  # dark log walls, dark glass
ANCHOR=(-89.1101665,32.4199666)
FOOTPRINTS=[
 {'gersId': '290fe221-79b0-4ece-b180-d832d50a065a', 'version': 4, 'outline': [[-89.1100535, 32.4198503], [-89.1100619, 32.4201793], [-89.1102791, 32.4201754], [-89.1102714, 32.4198721], [-89.1101668, 32.419874], [-89.1101662, 32.4198483], [-89.1100535, 32.4198503]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('01030000000100000007000000ddd3d51d0b4756c09fdb95a7bd354040484211410b4756c064fa6f6fc8354040abfb11d00e4756c0b7cab84ec8354040c92bc6af0e4756c05d00755ebe354040b8c60cf90c4756c06938656ebe354040f98788f60c4756c0fee3ce96bd354040ddd3d51d0b4756c09fdb95a7bd354040',-89.1101665,32.4199666)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Massing (footprint-rooted documented blocks)
    s.walls(-10.0,20.0,-6.5,6.5,0,3.6)
    s.roof_hip(-10.0,20.0,-6.5,6.5,3.6,5.6,inset=5.2,over=0.4)  # Stage-5: hip lowered
    # Openings/features (bay rhythm from nomination/photos)
    F=((-10.0,6.5),(20.0,6.5)); Bk=((20.0,-6.5),(-10.0,-6.5))
    Lf=((-10.0,-6.5),(-10.0,6.5)); Rt=((20.0,6.5),(20.0,-6.5))
    for t in [0.071, 0.214, 0.357, 0.5, 0.643, 0.786, 0.929]:
        if abs(t-0.5)<0.01 or abs(abs(t-0.5)-0.143)<0.01: s.win(F,t,1.5,0.15,2.6,"door")  # centre + flanking French doors
        else: s.win(F,t,1.40,0.90,3.10,'rect')
    for t in [0.167, 0.5, 0.833]:
        s.win(Lf,t,0.95,0.90,3.10,'rect'); s.win(Rt,t,0.95,0.90,3.10,'rect')
        s.win(Bk,t,0.95,0.90,3.10,'rect')
    # Details (porch, chimneys, documented features)
    # Stage-5: three-quarter gallery widened toward the 36.6x21.2 m footprint
    s.box(-12.8,22.8,6.5,10.6,0.35,0.55,mat="trim")
    s.box(-12.8,-10.0,-6.5,10.6,0.35,0.55,mat="trim"); s.box(20.0,22.8,-6.5,10.6,0.35,0.55,mat="trim")
    s.roof_shed_v(-12.8,22.8,6.5,10.6,3.55,2.75,over=0.25)
    s.roof_shed_u(-12.8,-10.0,-6.5,10.6,2.75,3.55,over=0.25)
    s.roof_shed_u(20.0,22.8,-6.5,10.6,3.55,2.75,over=0.25)
    for i in range(9):  # double log pillars with Y-braces on brick piers
        u=-11.5+31*i/8
        s.box(u-0.55,u+0.55,9.9,10.55,0,0.4,mat="roof")  # brick pier
        s.column(u-0.3,10.25,0.4,2.85,0.17,mat="wall"); s.column(u+0.3,10.25,0.4,2.85,0.17,mat="wall")
        for k in range(3):
            s.box(u-0.95+k*0.3,u-0.72+k*0.3,10.14,10.36,2.15+k*0.24,2.38+k*0.24,mat="wall")
            s.box(u+0.72-k*0.3,u+0.95-k*0.3,10.14,10.36,2.15+k*0.24,2.38+k*0.24,mat="wall")
    s.rail(((-12.5,10.45),(3.9,10.45)),0.55,1.4,n=10)
    s.rail(((6.1,10.45),(22.5,10.45)),0.55,1.4,n=10)
    s.steps(((-12.8,10.6),(22.8,10.6)),0.5,w=2.4,top=0.55,n=3)
    s.chimney(-9.6,0,3.2,6.4,0.95,mat="roof"); s.chimney(19.6,0,3.2,6.4,0.95,mat="roof")  # brick end chimneys
    s.roof_gable(-4.7,-0.3,5.5,10.3,4.0,5.6,axis="v",over=0.2)  # front gablets reach the widened gallery
    s.roof_gable(10.3,14.7,5.5,10.3,4.0,5.6,axis="v",over=0.2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave/total from nomination form, documented dimensions and photo proportion; Overture height not used.",photo_credit="NRHP nomination Photos PDF / Text PDF photos / MDAH substitute as noted in README")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
