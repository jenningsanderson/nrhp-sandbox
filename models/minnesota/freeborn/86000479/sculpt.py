#!/usr/bin/env python3
"""Lodge Zare Zapadu No. 44 (86000479), CH 30, Hayward.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-mn12).
Bohemian Brick Hall (Lodge Zare Zapadu No.44), yellow brick, no basement, 1.5 stories with 2-story front + mezzanine, plain functional hall with rear stage, slightly gabled roof appearing flat from front, 5 high windows each lateral wall + south door, symmetrical front: double door flanked by windows, 3 windows above, stone heads/sills, elaborately corbelled brick cornice/parapet, 4 brick piers dividing facade in 3 bays, carved name/date block (photo, scaffolding, confirms).
MATCH: GERS 28580794 score39.5 dist0.5m area245m2 bbox23.4x11.0 (long hall, east front); margin 33.6.
Chosen GERS 28580794-ff4e-4664-8003-a36baa3c5ea7 v4 score 39.5 dist 0.5m area 244.9m2.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u width 11.0m at -90deg, v depth 23.4m, front facade at +v, centre offset (0.0,-0.0).
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="86000479"; NAME='Lodge Zare Zapadu No. 44'; GERS="28580794-ff4e-4664-8003-a36baa3c5ea7"
ANG=-90; EAVE=6.4; TOTAL=7.6; W=11.0; D=23.4; CU=0.0; CV=-0.0
WALL=[0.78, 0.62, 0.38, 1]; ROOF=[0.32, 0.3, 0.3, 1]; ACCENT=[0.82, 0.78, 0.68, 1]; TEXTURE="brick"
ANCHOR=(-93.16954913,43.60829005)
FOOTPRINTS=[
 {'gersId': '28580794-ff4e-4664-8003-a36baa3c5ea7', 'version': 4, 'outline': [[-93.1694071, 43.6083399], [-93.169694, 43.6083354], [-93.1696911, 43.6082402], [-93.1694043, 43.6082447], [-93.1694071, 43.6083399]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000748de090d74a57c00badf314decd4540f5143944dc4a57c0e2ff33efddcd4540063b0f38dc4a57c0668e9bd0dacd454050132285d74a57c0903b5bf6dacd4540748de090d74a57c00badf314decd4540",-93.16954913,43.60829005)
T,_th=uv_transform(ANG)
U0=CU-W/2; U1=CU+W/2; V0=CV-D/2; V1=CV+D/2
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing; Stage 2: openings/features; Stage 3: materials/refinement (folded, final only)

    s.walls(U0,U1,V0,V1,0,EAVE)
    s.roof_gable(U0,U1,V0,V1,EAVE-0.55,TOTAL-0.7,axis='v',over=0.25)
    s.box(U0-0.2,U1+0.2,V1-0.45,V1+0.15,EAVE-0.7,EAVE+0.75,mat='wall')  # front parapet
    for u in (U0+0.3,-1.9,1.9,U1-0.3): s.box(u-0.35,u+0.35,V1-0.5,V1+0.28,EAVE-0.7,EAVE+1.25,mat='wall')
    s.band(U0,U1,V0,V1,EAVE-1.05,EAVE-0.7,mat='trim',off=0.09)
    s.box(-1.9,1.9,V1+0.15,V1+0.3,EAVE-0.25,EAVE+0.7,mat='trim')  # carved block, lettering not modelled
    s.win(F,0.5,1.8,0.1,3.0,'door')
    for t in (0.2,0.8): s.win(F,t,1.1,1.2,3.1)
    for t in (0.2,0.5,0.8): s.win(F,t,1.1,4.0,5.9)
    for seg in (Lf,Rt):
        for t in (0.14,0.32,0.5,0.68,0.86): s.win(seg,t,1.05,2.6,5.2)
    s.win(Lf,0.08,1.2,0.1,2.7,'door')
    s.win(Bk,0.5,1.1,2.6,5.2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.4m/total 7.6m from nomination storeys/form + photo proportion; Overture height 4.721603870391846 noted not solely relied on.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
