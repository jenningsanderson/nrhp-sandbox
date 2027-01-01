#!/usr/bin/env python3
"""Femco Farm No. 2 (80002184), CR 153, Kent.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-mn12).
Femco Farm No.2 c.1922 complex of nine buildings; matched footprint is the dairy barn: two large gambrel-roofed barns joined by lower gambrel connector in U arrangement around cattle yard, double concrete-stave silo at rear, oversized machinery door replacing original on right barn (photo 1 shows a gable machine shed/garage door; dairy-barn form from text). Other buildings (house, granary, milk/hog/sheep/horse barns, machine shed) not in this footprint.
MATCH: GERS d56615b5 score34.7 dist5.3m area741m2, U-shaped 34x27m outline matching dairy-barn description; margin 29.3. Complex: matched building only, identity of sub-building inferred from U shape - flagged.
Chosen GERS d56615b5-884a-4174-8e6a-3b5afccdcb6d v4 score 34.7 dist 5.3m area 741.0m2.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u width 34.4m at 0deg, v depth 27.3m, front facade at +v, centre offset (1.43,1.88).
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="80002184"; NAME='Femco Farm No. 2'; GERS="d56615b5-884a-4174-8e6a-3b5afccdcb6d"
ANG=0; EAVE=6.2; TOTAL=9.0; W=34.4; D=27.3; CU=1.43; CV=1.88
WALL=[0.92, 0.9, 0.84, 1]; ROOF=[0.32, 0.3, 0.3, 1]; ACCENT=[0.18, 0.18, 0.2, 1]; TEXTURE="clapboard"
ANCHOR=(-96.65969610,46.45756150)
FOOTPRINTS=[
 {'gersId': 'd56615b5-884a-4174-8e6a-3b5afccdcb6d', 'version': 4, 'outline': [[-96.659779, 46.457701], [-96.659779, 46.45764], [-96.659902, 46.45764], [-96.659901, 46.457455], [-96.659753, 46.457456], [-96.659754, 46.457548], [-96.659593, 46.457549], [-96.659592, 46.457462], [-96.659453, 46.457462], [-96.659455, 46.457702], [-96.659779, 46.457701]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000b0000009be5b2d1392a58c05a2c45f2953a47409be5b2d1392a58c0b4ab90f2933a4740292499d53b2a58c0b4ab90f2933a4740416667d13b2a58c02332ace28d3a4740069ca564392a58c0f3ad0feb8d3a4740ef59d768392a58c0d42cd0ee903a4740eaea8ec5362a58c0a4a833f7903a4740022d5dc1362a58c0d594641d8e3a4740f10f5b7a342a58c0d594641d8e3a4740c18bbe82342a58c02aa8a8fa953a47409be5b2d1392a58c05a2c45f2953a4740",-96.65969610,46.45756150)
T,_th=uv_transform(ANG)
U0=CU-W/2; U1=CU+W/2; V0=CV-D/2; V1=CV+D/2
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing; Stage 2: openings/features; Stage 3: materials/refinement (folded, final only)

    # two gambrel barns + lower connector (U open to +v/front)
    for (a,b) in ((U0,U0+11.5),(U1-11.5,U1)):
        s.walls(a,b,V0,V1,0,EAVE)
        s.roof_gable(a,b,V0,V1,EAVE,TOTAL,axis='v',over=0.35)
        s.box((a+b)/2-2.6,(a+b)/2+2.6,V0+2,V1-2,TOTAL-1.15,TOTAL-0.15,mat='roof')  # gambrel shoulder hint
    s.walls(U0+11.5,U1-11.5,V0,V0+9,0,4.6)
    s.roof_gable(U0+11.5,U1-11.5,V0,V0+9,4.6,6.8,axis='u',over=0.3)
    s.win(F,0.17,4.6,0.1,4.4,'door'); s.win(F,0.83,5.4,0.1,4.8,'door')
    for seg in (Lf,Rt):
        for t in (0.25,0.5,0.75): s.win(seg,t,1.0,2.2,3.8)
    for t in (0.1,0.3,0.5,0.7,0.9): s.win(Bk,t,1.0,2.2,3.8)
    s.cyl(U1-3.2,V0-2.2,1.9,0,11.5,mat='trim',seg=14); s.cone(U1-3.2,V0-2.2,2.05,11.5,13.0,seg=14)
    s.cyl(U1-7.0,V0-2.2,1.9,0,11.5,mat='trim',seg=14); s.cone(U1-7.0,V0-2.2,2.05,11.5,13.0,seg=14)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.2m/total 9.0m from nomination storeys/form + photo proportion; Overture height 3.953601121902466 noted not solely relied on.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
