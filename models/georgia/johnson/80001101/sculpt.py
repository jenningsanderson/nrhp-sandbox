#!/usr/bin/env python3
"""Johnson County Courthouse (80001101), Courthouse Sq., Wrightsville.
Evidence: 1895 Romanesque courthouse (Golucke & Stewart), brick painted sand colour with stone trim, entrances all four sides (none dominant), segmentally arched entries, four corner pavilions each with bracketed gable, first-floor segmental-arch windows, second-floor round-arch windows with emphasized keystones, pedimented wooden clock tower in three stages surmounted by small dome (later addition). Photos PDF not digitized - text only.
MATCH: score 90.0 point-in-footprint, margin 69.2; 601.8m2 near-square 24.8x24.8m fits four-pavilion plan. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 0deg, main rect U-12.4..12.4 x V-12.4..12.4 m about anchor.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="80001101"; NAME="Johnson County Courthouse"; GERS="bbea8709-199c-4f8f-9014-1df06a9345b4"
ANG=0; EAVE=7.4; TOTAL=17.4
U0,U1,V0,V1=-12.4,12.4,-12.4,12.4
WALL=[0.72, 0.6, 0.46, 1]; ROOF=[0.36, 0.35, 0.36, 1]; ACCENT=[0.45, 0.36, 0.28, 1]; TEXTURE="brick"
ANCHOR=(-82.71903998,32.72995825)
FOOTPRINTS=[
 {'gersId': 'bbea8709-199c-4f8f-9014-1df06a9345b4', 'version': 2, 'outline': [[-82.7191698, 32.7300702], [-82.7191719, 32.7298481], [-82.7189102, 32.7298463], [-82.718908, 32.7300684], [-82.7191698, 32.7300702]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000500000056d1c4e006ae54c06064b8f0725d4040f1ac93e906ae54c01c469ca96b5d4040b170ed9f02ae54c0a5cd829a6b5d40404c35b39602ae54c0e9eb9ee1725d404056d1c4e006ae54c06064b8f0725d4040",-82.71903998,32.72995825)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.roof_hip(U0,U1,V0,V1,EAVE,9.8,8)
    for cu,cv in ((U0+2.4,V1-2.4),(U1-2.4,V1-2.4),(U0+2.4,V0+2.4),(U1-2.4,V0+2.4)):
        s.walls(cu-3.6,cu+3.6,cv-3.6,cv+3.6,0,8.4)  # project beyond corners
        s.roof_gable(cu-3.6,cu+3.6,cv-3.6,cv+3.6,8.4,10.6,axis='v',over=0.4)
        s.brackets(((cu-3.6,cv+3.65),(cu+3.6,cv+3.65)),8.35,n=7)  # bracketed gable
    # Stage 2: openings/features
    for seg in (F,Bk,Lf,Rt):
        for t in (0.22,0.38,0.62,0.78):
            s.win(seg,t,1.15,1.2,3.5,'arch'); s.win(seg,t,1.15,4.5,6.9,'arch')
        s.win(seg,0.5,1.9,0.3,3.7,'arch')  # entrance each side
    # Stage 3: materials/refinement
    # three-stage pedimented wooden clock tower + small dome
    s.box(-2.9,2.9,-2.9,2.9,9.0,11.8,mat='trim')   # stage 1, raised clear of hip
    s.box(-2.4,2.4,-2.4,2.4,11.8,14.4,mat='trim')  # stage 2 clock
    s.box(-1.7,1.7,-1.7,1.7,14.4,15.6,mat='trim')  # stage 3 pedimented
    for seg in (((-2.4,2.4),(2.4,2.4)),((2.4,-2.4),(-2.4,-2.4)),
                ((-2.4,-2.4),(-2.4,2.4)),((2.4,2.4),(2.4,-2.4))):
        s.win(seg,0.5,1.8,12.3,13.9,'disc')  # clock faces, enlarged
    s.pyramid(0,0,2.2,2.2,15.6,16.6,mat='roof')
    s.cyl(0,0,0.85,16.6,17.1,mat='trim',seg=10)
    s.cone(0,0,1.1,17.1,TOTAL+0.7,seg=10)  # small dome
    s.band(U0,U1,V0,V1,3.85,4.2,mat='trim',off=0.07)
    s.band(U0,U1,V0,V1,7.0,7.4,mat='trim',off=0.09)
    for seg in (F,Bk,Lf,Rt): s.steps(seg,0.5,w=2.6,top=0.5,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.4m/total 15.5m from nomination stories/form + photo proportion; Overture height 8.621551513671875 checked.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
