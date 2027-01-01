#!/usr/bin/env python3
"""Summit Creek Ranger Station (04000735), Cty Rd. 129, Columbine, Colorado.
Evidence: Section 7 + Photo 1 (main cabin east wall) viewed: one-story 5-room log cabin, original 1912 side-gabled 37.5x17.25ft N-S axis plus perpendicular west addition 18.25x16.5ft, stone/mortar foundation, saddle-notched logs, intersecting gables, metal roof, east front door; separate 1921 garage not modelled.
MATCH: assumptive nearest: score30.6 dist9.4m, 107m2/11.8x11.3m cross-plan fits cabin+addition (~88m2); 32m2 candidate 29m away is garage-scale, rejected for main cabin. Flagged assumptive (<34).
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at -75.4deg, W=11.8m D=11.3m centred CU=0.92 CV=0.37 (footprint extents); front facade +v.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="04000735"; NAME='Summit Creek Ranger Station'; GERS="6aff1d1e-1f77-484f-92b7-2bf52390c260"
ANG=-75.4; EAVE=3.0; TOTAL=5.0; W=11.8; D=11.3; CU=0.92; CV=0.37
WALL=[0.45, 0.33, 0.22, 1]; ROOF=[0.45, 0.42, 0.4, 1]; ACCENT=[0.9, 0.88, 0.82, 1]; TEXTURE='log'
ANCHOR=(-106.97602575,40.879628275)
FOOTPRINTS=[
 {'gersId': '6aff1d1e-1f77-484f-92b7-2bf52390c260', 'version': 1, 'outline': [[-106.9760334, 40.8796621], [-106.976098, 40.8796494], [-106.9760808, 40.8795992], [-106.9760321, 40.8796088], [-106.9760176, 40.8795664], [-106.9759359, 40.8795824], [-106.9759712, 40.8796854], [-106.976037, 40.8796725], [-106.9760334, 40.8796621]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000090000007033CB5477BE5AC0ED8387C49870444039ECBE6378BE5AC01779FE59987044403A909A1B78BE5AC03CCBE2B4967044402856574F77BE5AC00CA36A05977044408214861277BE5AC08A54BDA195704440825FD9BB75BE5AC08F11F52796704440A075E84F76BE5AC064E2FB8799704440E7ABE46377BE5AC06458C51B997044407033CB5477BE5AC0ED8387C498704440",-106.97602575,40.879628275)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((CU-W2,CV+D2),(CU+W2,CV+D2)); Bk=((CU+W2,CV-D2),(CU-W2,CV-D2)); Lf=((CU-W2,CV-D2),(CU-W2,CV+D2)); Rt=((CU+W2,CV+D2),(CU+W2,CV-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(CU-W2,CU+W2,CV-D2,CV+D2,0,EAVE)
    s.roof_gable(CU-W2,CU+W2,CV-D2,CV+D2,EAVE,TOTAL,axis='u',over=0.35)
    # Stage 2: openings/features (bays hand-specified from evidence)
    FB=4; SB=3
    for i,(h0,h1) in enumerate([(0.9, 2.45)]):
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
    s.chimney(CU+2.0,CV,EAVE,6.0,0.7)
    s.box(CU-1.4,CU+1.4,CV+D2,CV+D2+1.6,2.5,2.7,mat='trim')
    s.column(CU-1.2,CV+D2+1.4,0,2.5,0.14); s.column(CU+1.2,CV+D2+1.4,0,2.5,0.14)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'one-story log cabin photo proportion, steep gable.',photo_credit='NRHP nomination Photos/Text PDF')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
