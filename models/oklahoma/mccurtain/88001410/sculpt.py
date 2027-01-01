#!/usr/bin/env python3
"""Valliant School Gymnasium--Auditorium (88001410), Wilbor and Lucas Sts., Valliant.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF in cache-ok4-1. 1936-37 Valliant gym/auditorium 160x76 ft single-story high-ceiling undressed uncoursed multicolor native stone, flat-to-arched roof with parapets, pilasters, friezes of different stone, continuous concrete lintels, metal casements, three double recessed frontal doors, art-deco roof extensions/porch covers. Photos viewed.
MATCH: score90 point-in area1192m2 49.5x24.1 fits 160x76ft; margin large. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 48.8m at 0deg, v depth 23.2m, front facade at +v, centre offset (0,0)m from anchor.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="88001410"; NAME="Valliant School Gymnasium--Auditorium"; GERS="cebb4f79-b935-48ce-838a-b44c06afd0b5"
ANG=0; EAVE=6.4; TOTAL=8.6; W=48.8; D=23.2; OU=0; OV=0
WALL=[0.7, 0.6, 0.49, 1]; ROOF=[0.46, 0.44, 0.41, 1]; ACCENT=[0.88, 0.85, 0.8, 1]; TEXTURE="stone"
ANCHOR=(-95.08776217,34.004382)
FOOTPRINTS=[{'gersId': 'cebb4f79-b935-48ce-838a-b44c06afd0b5', 'version': 4, 'outline': [[-95.0880295, 34.0044924], [-95.0880313, 34.0042745], [-95.0874948, 34.0042716], [-95.0874931, 34.0044895], [-95.0880295, 34.0044924]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000500000054e57b46a2c557c04f8afb34930041408fa1084ea2c557c077da1a118c0041407c24ca8399c557c09b26c7f88b0041400bc8a87c99c557c073d6a71c9300414054e57b46a2c557c04f8afb3493004140",-95.08776217,34.004382)
T,_th=uv_transform(ANG)
U0=OU-W/2; U1=OU+W/2; V0=OV-D/2; V1=OV+D/2
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(U0,U1,V0,V1,0,EAVE); s.box(U0,U1,V0,V1,EAVE,EAVE+0.4,mat='roof')
    s.walls(U1-11,U1,V0,V1,EAVE,7.6)
    for _i,_h in enumerate((6.85,7.7,8.25,8.6,8.25,7.7,6.85)): s.box(U0+0.5,U1-8.5,V0+2+_i*2.75,V0+4.8+_i*2.75,6.35,_h,mat='roof')
    # Stage 2: openings/features
    for t in (.42,.5,.58): s.win(F,t,2.7,0.15,3.75,'door')
    for t in (.08,.18,.28,.72,.82,.92): s.win(F,t,1.7,2.6,5.4)
    for t in (.1,.25,.4,.55,.7,.85): s.win(Bk,t,1.6,2.6,5.4)
    for t in (.3,.6): s.win(Rt,t,1.4,2.8,5.2)
    # Stage 3: materials/refinement
    for i in range(9):
     u=U0+2+i*(W-4)/8; s.box(u-0.65,u+0.65,V1-0.08,V1+0.62,0,7.2,mat='wall')
    s.band(U0,U1,V0,V1,5.75,6.1,mat='trim',off=0.1)
    s.box(OU-7,OU+7,V1,V1+1.5,3.65,3.95,mat='trim')
    # Stage 5 fix: segmented flat-to-arched roof replacing pitched slab
    # (above), recessed frontal door frames, individual art-deco porch
    # covers, stone frieze band.
    for t in (.42,.5,.58):
     u=U0+t*W; s.box(u-1.75,u+1.75,V1-0.05,V1+0.5,3.8,4.25,mat='accent')
     s.box(u-1.95,u+1.95,V1,V1+1.55,3.95,4.22,mat='trim')
    s.band(U0,U1,V0,V1,5.95,6.45,mat='accent',off=0.18)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.4m/total 8.6m from nomination dimensions + photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
