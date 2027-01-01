#!/usr/bin/env python3
"""Chelsea Motel (04000525), Jct. First and OK 66, Chelsea.
Evidence: 1936 Ranch motel, rectangular ~75x16ft, six units, wood west front/stucco other elevations, gable asphalt roof eave overhang on five square piers over concrete walk, paired double-hung end windows, CHELSEA MOTEL sign. Photos p1 sign/p3 side viewed.
Match: score55.7 dist6m area169 named 'old Chelsea Motel'; 23.6x7.4m vs 22.9x4.9m nomination (porch/walk in footprint). Anchor=footprint ring vertex-mean, never NRHP point.
Frame: u width 23.16m at 88.6deg, v depth 7.3m, front facade at +v, centre offset (-0.0,-0.03).
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="04000525"; NAME='Chelsea Motel'; GERS="ccfdfc2c-3d45-42c4-93a2-8849230d3622"
ANG=88.6; EAVE=3.1; TOTAL=4.6; W=23.16; D=7.3; CU=-0.0; CV=-0.03
WALL=[0.82, 0.78, 0.7, 1]; ROOF=[0.35, 0.33, 0.3, 1]; ACCENT=[0.4, 0.3, 0.22, 1]; TEXTURE="stucco"
ANCHOR=(-95.42625900,36.53753580)
FOOTPRINTS=[{"gersId": "ccfdfc2c-3d45-42c4-93a2-8849230d3622", "version": 2, "outline": [[-95.4262202, 36.5374297], [-95.4262174, 36.5376419], [-95.4262949, 36.5376419], [-95.4263035, 36.5374297], [-95.4262202, 36.5374297]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000500000041f9163147db57c015b3147fca4442401d7f582547db57c0caba2473d1444240e77c676a48db57c0caba2473d1444240e7aa798e48db57c015b3147fca44424041f9163147db57c015b3147fca444240",-95.42625900,36.53753580)
T,_th=uv_transform(ANG)
U0,U1,V0,V1=CU-W/2,CU+W/2,CV-D/2,CV+D/2
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.roof_gable(U0,U1,V0,V1,EAVE,TOTAL,axis="u",over=0.45)
    # Stage 2: openings/features (bay rhythm from evidence)
    for t in [0.083, 0.25, 0.417, 0.583, 0.75, 0.917]:  # front floor 1
        if abs(t-0.5)>0.6/6: s.win(F,t,1.05,0.95,2.55)
    for t in [0.25, 0.75]: s.win(Lf,t,0.95,0.95,2.55); s.win(Rt,t,0.95,0.95,2.55)  # sides floor 1
    for t in [0.25, 0.75]: s.win(Bk,t,0.95,0.95,2.55)  # rear floor 1
    s.win(F,0.5,1.25,0.12,2.7,'door')  # main entry
    # Stage 3: materials/refinement + documented features
    s.box(CU-10.65,CU+10.65,V1,V1+1.9,0,0.22,mat="trim")  # porch deck
    s.box(CU-10.65,CU+10.65,V1,V1+2.0,2.92,3.1,mat="roof")  # porch roof tier 1
    for i in range(8): s.column(CU-10.65+21.31*(i+0.5)/8,V1+1.75,0.0,2.92,0.11,mat="trim")
    s.box(CU-7.00,CU+7.00,V1,V1+0.22,2.05,2.8000000000000003,mat="accent")  # sign/frieze band, lettering not modelled
    s.steps(F,0.5,w=2.2,top=0.4,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.1m/total 4.6m from nomination form, story count and photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
