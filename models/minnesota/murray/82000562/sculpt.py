#!/usr/bin/env python3
"""Dinehart-Holt House (82000562), 2812 Linden Ave., Slayton.
Evidence: Dinehart-Holt House: 2.5-story clapboard on limestone foundation, irregular plan, complex gable roofline, Stick/Queen Anne elements; pedimented full front porch with turned posts and scroll-sawn brackets, stickwork panels, semicircular gable windows, angled-corner window bays with pendants, oculi, fluted chimneys. Section 7 read; Photos PDF viewed (front gable, porch, side bay).
MATCH: Score 43.5 with exact Overture name 'Dinehart-Holt House', dist 21.5 m, area 223.9 m2, margin 24.7; irregular 22x12 m outline fits irregular plan (may include museum-era additions).
Frame: u width 21.9 m at 180 deg, v depth 12.3 m, front facade at +v; bounds U0..U1/V0..V1 are projected footprint extents about the anchor.
Anchor = footprint ring vertex-mean, never NRHP point. No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="82000562"; NAME="Dinehart-Holt House"; GERS="909bfd59-407f-41e2-a8ff-ffd0c3536c73"
ANG=180; EAVE=6.0; TOTAL=9.6
U0=-8.3; U1=13.6; V0=-5.9; V1=6.4; CU=(U0+U1)/2; CV=(V0+V1)/2
WALL=[0.9, 0.87, 0.8, 1]; ROOF=[0.3, 0.29, 0.28, 1]; ACCENT=[0.55, 0.45, 0.35, 1]; TEXTURE="wood"
ANCHOR=(-95.75526379, 43.9849872)
FOOTPRINTS=[
 {'gersId': '909bfd59-407f-41e2-a8ff-ffd0c3536c73', 'version': 4, 'outline': [[-95.7553251, 43.9850297], [-95.7554326, 43.9850304], [-95.7554338, 43.9849302], [-95.7552787, 43.9849292], [-95.7552786, 43.9849403], [-95.7551926, 43.9849397], [-95.7551925, 43.9849507], [-95.7551607, 43.9849505], [-95.7551602, 43.984991], [-95.7551921, 43.9849912], [-95.7551916, 43.9850287], [-95.7552648, 43.9850291], [-95.7552647, 43.9850399], [-95.755325, 43.9850402], [-95.7553251, 43.9850297]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000f0000004496163f57f057c05a8b057415fe454044d5f90159f057c06cc8e47915fe4540c152020759f057c0dfeb5a3112fe454063f7787c56f057c00f70f72812fe454098970d7c56f057c09781148612fe454099cb571355f057c01a040c8112fe4540cf6bec1255f057c00e5652dd12fe45405e6e8b8d54f057c0e4d6a4db12fe45406a8f728b54f057c05bed612f14fe4540a5ec3e1155f057c0856c0f3114fe4540b10d260f55f057c08a0fa26b15fe45407bf42b4256f057c0dd0dfd6e15fe4540b094c04156f057c0a7e095c915fe45407a36ab3e57f057c0661f1acc15fe45404496163f57f057c05a8b057415fe4540",-95.75526379,43.9849872)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(CU-1,U1,V0,V1,0,EAVE)  # main block (west; u increases westward)
    s.roof_gable(CU-1,U1,V0,V1,EAVE,TOTAL,axis='v',over=0.35)
    s.walls(U0,CU-1,V0+1.2,V1-0.6,0,5.2)  # east wing
    s.roof_gable(U0,CU-1,V0+1.2,V1-0.6,5.2,8.2,axis='u',over=0.35)
 
    # Stage 2: openings/features
    for t in (0.58,0.74,0.9):
        s.win(F,t,0.95,1.2,3.2); s.win(F,t,0.95,3.9,5.7)
    for t in (0.12,0.3):
        s.win(F,t,0.95,1.2,3.1); s.win(F,t,0.95,3.7,5.0)
    s.win(F,0.66,1.2,0.25,2.9,'door')
    for seg in (Lf,Rt):
        for t in (0.3,0.65):
            s.win(seg,t,0.9,1.3,3.2); s.win(seg,t,0.9,4.0,5.6)
    s.win(F,0.74,0.8,7.2,8.4,'disc')  # semicircular gable window
    s.win(Bk,0.5,0.9,1.3,3.2); s.win(Bk,0.75,0.9,4.0,5.6)
 
    # Stage 3: materials/refinement
    s.box(CU-0.5,U1-0.4,V1,V1+2.0,0.35,0.6,mat='trim')  # full front porch deck
    for u in (CU+0.2,CU+3.2,CU+6.2,U1-0.9):
        s.column(u,V1+1.8,0.6,3.5,0.09)
    s.roof_shed_v(CU-0.5,U1-0.4,V1,V1+2.1,4.1,3.5)
    s.pyramid((CU+U1)/2-0.2,V1+1.0,2.0,1.0,4.05,4.9,mat='roof')  # porch pediment
    s.box(U0+1.0,U0+3.4,V1-0.6,V1+0.7,0.4,5.0,mat='wall')  # angled-corner bay (simplified)
    s.win(((U0+1.0,V1+0.7),(U0+3.4,V1+0.7)),0.5,1.4,1.2,3.2)
    s.chimney(CU+2.5,CV,8.0,10.2,0.65); s.chimney(U0+4.5,CV,7.0,8.9,0.6)
    s.band(CU-1,U1,V0,V1,3.45,3.7,mat='accent',off=0.06)  # stickwork band
 
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.0 m / total 9.6 m from 2.5 stories and photo proportion.",photo_credit="NRHP nomination Photos PDF / Section 7 (see README evidence note)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
