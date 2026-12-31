#!/usr/bin/env python3
"""Idabel Armory (88001409), Washngton and SE Avenue F Sts., Idabel.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF in cache-ok4-1. 1936 Idabel Armory single-story untooled native sandstone random rubble, essentially rectangular 86x124 ft with two 30x92 ft wings, central arched roof, lower flat-roof side sections, four garage doors, metal casement windows, parapets/pilasters/stepped corner stonework. Photos SE/front viewed.
MATCH: score90 point-in area1922m2 footprint 59x37.6 wider than nomination rectangle (wings); model footprint-rooted central+wing massing, footprint_problem complex/oversize flagged. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 55m at 180deg, v depth 34m, front facade at +v, centre offset (0,0)m from anchor.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="88001409"; NAME="Idabel Armory"; GERS="e33784c8-c4c5-4bfa-9819-dfe214569c46"
ANG=180; EAVE=5.2; TOTAL=8.0; W=55; D=34; OU=0; OV=0
WALL=[0.56, 0.45, 0.35, 1]; ROOF=[0.45, 0.43, 0.4, 1]; ACCENT=[0.88, 0.85, 0.8, 1]; TEXTURE="stone"
ANCHOR=(-94.82144301,33.8951992)
FOOTPRINTS=[{'gersId': 'e33784c8-c4c5-4bfa-9819-dfe214569c46', 'version': 4, 'outline': [[-94.8216071, 33.895366], [-94.8216055, 33.8953238], [-94.8217594, 33.8953198], [-94.8217498, 33.8950618], [-94.8215825, 33.8950661], [-94.821581, 33.8950261], [-94.821305, 33.8950332], [-94.8213066, 33.8950754], [-94.8211121, 33.8950805], [-94.8211216, 33.895334], [-94.8212919, 33.8953296], [-94.8212936, 33.8953741], [-94.8216071, 33.895366]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000d000000542af23595b457c0a5f9635a9bf24040ae2d3c2f95b457c04c2a64f899f240408f0bbdb497b457c00b3bd6d699f24040a71f798c97b457c00f73936291f24040d21dc4ce94b457c00fa1a58691f24040f58079c894b457c081481a3790f24040a4c2d84290b457c0c86aa97290f240404bbf8e4990b457c0213aa9d491f2404064f6c3198db457c0c76471ff91f2404082829c418db457c0997ff44d9af2404010bee60b90b457c004920b299af24040811a081390b457c0bc97569e9bf24040542af23595b457c0a5f9635a9bf24040",-94.82144301,33.8951992)
T,_th=uv_transform(ANG)
U0=OU-W/2; U1=OU+W/2; V0=OV-D/2; V1=OV+D/2
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(U0,U1,V0,V1,0,EAVE); s.box(U0,U1,V0,V1,EAVE,EAVE+0.35,mat='roof')
    s.walls(OU-13,OU+13,V0+3,V1-3,EAVE,6.4)
    for _i,_h in enumerate((6.55,7.25,7.75,7.95,7.75,7.25,6.55)): s.box(OU-13.3,OU+13.3,V0+3+_i*4.0,V0+7.05+_i*4.0,6.35,_h,mat='roof')
    # Stage 2: openings/features
    for t in (.6,.72,.84,.94): s.win(F,t,3.9,0.12,3.75,'door')
    s.win(F,.16,1.6,0.2,3.0,'door')
    for t in (.08,.28,.42,.56): s.win(F,t,1.1,1.6,4.2)
    for t in (.15,.35,.55,.75,.9): s.win(Bk,t,1.1,1.6,4.2); s.win(Lf,t,1.0,1.6,4.0); s.win(Rt,t,1.0,1.6,4.0)
    # Stage 3: materials/refinement
    for u in (U0+1,U0+14,OU-14,OU+14,U1-14,U1-1): s.box(u-0.75,u+0.75,V1-0.1,V1+0.65,0,6.15,mat='wall')
    s.band(U0,U1,V0,V1,4.9,5.25,mat='trim',off=0.1)
    # Stage 5 fix: segmented arched (barrel) central roof replacing gable
    # (above), four large garage doors, stronger pilasters, stepped corners.
    for u,v in ((U0+0.8,V1-0.8),(U1-0.8,V1-0.8),(U0+0.8,V0+0.8),(U1-0.8,V0+0.8)):
     s.box(u-0.95,u+0.95,v-0.95,v+0.95,0,5.55,mat='accent')
     s.box(u-0.7,u+0.7,v-0.7,v+0.7,5.55,6.25,mat='wall')
    s.band(U0,U1,V0,V1,5.35,5.75,mat='accent',off=0.16)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 5.2m/total 8.0m from nomination dimensions + photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
