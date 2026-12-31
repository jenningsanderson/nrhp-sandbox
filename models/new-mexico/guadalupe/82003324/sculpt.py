#!/usr/bin/env python3
"""Casaus, Jesus M., House (82003324), 628 3rd St., Santa Rosa.
Evidence read/viewed: 1917-19 two-story Craftsman/Bungalow, stuccoed native stone walls/water table, stone foundation, low-pitched multiple gable metal-shingle roofs, main ridge paralleling street, west entry porch on battered piers with shingled gable, south open porch/pergola on battered piers, triple casements flanking entry and pergola, hip-roof east extension, shed dormer east, narrow stucco chimneys NW/east, ridge finials. Photo 1 front porch viewed.
MATCH: Nearest 19.7m score 20.3; rotated rectangle 19.7x12.8m on diagonal Santa Rosa grid, size fits two-story house; next candidate 20.5m smaller rejected. Assumptive road identity (628 3rd St), flagged.
Frame: u axis 43.5 deg from east, v 90 deg CCW; coordinates in metres about anchor.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF='82003324'; NAME='Casaus, Jesus M., House'; GERS='4a6b0121-af06-48b9-b8c6-64b1ffa4c88e'
ANG=43.5; EAVE=5.6; TOTAL=8.0
WALL=[0.88, 0.82, 0.7, 1]; ROOF=[0.48, 0.5, 0.52, 1]; ACCENT=[0.14, 0.11, 0.09, 1]; TEXTURE='stucco'
ANCHOR=(-104.6811965,34.93601475)
FOOTPRINTS=[{"gersId": '4a6b0121-af06-48b9-b8c6-64b1ffa4c88e', "version": 2, "outline": [[-104.681167, 34.936118], [-104.681323, 34.935995], [-104.681226, 34.935912], [-104.68107, 34.936034], [-104.681167, 34.936118]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('010300000001000000050000005307793d982b5ac03599f1b6d2774140cfc0c8cb9a2b5ac0191c25afce774140d5cbef34992b5ac08cf7e3f6cb7741405a12a0a6962b5ac0d7f84cf6cf7741405307793d982b5ac03599f1b6d2774140',-104.6811965,34.93601475)
T,_th=uv_transform(ANG)
def S(u0,v0,u1,v1): return ((u0,v0),(u1,v1))
def flat(s,u0,u1,v0,v1,h): s.box(u0,u1,v0,v1,h,h+0.18,mat="roof")
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-9.8,9.8,-6.4,6.4,0,5.6)
    s.roof_gable(-9.8,9.8,-6.4,6.4,5.6,6.5,axis='u',over=.35)
    # Stage 2: openings/features
    s.win(S(-9.8,6.4,9.8,6.4),.5,1.5,.15,3.0,'door')
    for t in (.16,.3,.7,.84): s.win(S(-9.8,6.4,9.8,6.4),t,1.5,1.2,3.4); s.win(S(-9.8,6.4,9.8,6.4),t,1.2,4.0,5.4)
    for t in (.2,.42,.62,.84): s.win(S(9.8,-6.4,-9.8,-6.4),t,1.4,1.2,3.4)
    for t in (.3,.7): s.win(S(9.8,6.4,9.8,-6.4),t,1.2,1.2,3.4); s.win(S(-9.8,-6.4,-9.8,6.4),t,1.2,4.0,5.4)
    # Stage 3: materials/refinement
    s.column(-3.0,8.9,0,3.5,.26,mat='wall'); s.column(3.0,8.9,0,3.5,.26,mat='wall')
    for v in (-5,-2.5,0,2.2): s.column(-12.1,v,0,3.3,.2,mat='wall')
    s.chimney(-7.5,3.5,6.6,8.7,.65); s.chimney(7.5,-2,6.6,8.7,.65)
    s.dormer(4,-3.8,'S',5.9,w=2.2,h=1.5,depth=1.7)
    # Stage 5 fix: low-pitched roof (ridge 8.0->6.9); entry porch gable on battered piers; pergola beams
    for u in (-3.0,3.0):
        s.box(u-.5,u+.5,8.4,9.4,0,1.7,mat='wall'); s.box(u-.36,u+.36,8.54,9.26,1.7,3.5,mat='wall')
    s.roof_gable(-3.9,3.9,6.1,9.7,3.6,5.3,axis='v',over=.35)
    s.box(-3.9,3.9,6.4,9.6,0,0.45,mat='trim'); s.steps(S(-3.9,9.6,3.9,9.6),.5,w=3.4,top=.45,n=3)
    for t in (.27,.33,.39,.61,.67,.73): s.win(S(-9.8,6.4,9.8,6.4),t,.85,1.2,3.4)
    for v in (-5.2,-2.6,0.0,2.4): s.box(-12.5,-9.7,v-.11,v+.11,3.3,3.52,mat='roof')
    for u in (-12.2,-11.0): s.box(u-.11,u+.11,-5.5,2.5,3.42,3.6,mat='roof')
    s.box(9.8,12.2,-3.2,3.2,0,3.4,mat='wall'); s.roof_hip(9.8,12.2,-3.2,3.2,3.4,4.7,.9,over=.3)
    for t in (.3,.7): s.win(S(12.2,3.2,12.2,-3.2),t,1.1,1.2,3.0)
    s.cone(-9.8,0,0.16,6.5,7.3,mat='accent',seg=8); s.cone(9.8,0,0.16,6.5,7.3,mat='accent',seg=8)
    s.band(-9.8,9.8,-6.4,6.4,0,0.6,mat='trim',off=.09)
    # Stage 6 fix: intersecting cross-gables break the main slab; pergola is open beams on battered piers
    s.roof_gable(4.6,9.8,-6.4,6.4,5.6,6.75,axis='v',over=.25)
    s.roof_gable(-9.8,-4.6,-6.4,6.4,5.6,6.75,axis='v',over=.25)
    s.win(S(4.6,6.4,9.8,6.4),.5,1.1,4.35,5.5); s.win(S(-9.8,6.4,-4.6,6.4),.5,1.1,4.35,5.5)
    for v in (-5.0,-2.5,0.0,2.2):
        s.box(-12.45,-11.75,v-.42,v+.42,0,1.6,mat='wall'); s.box(-12.32,-11.88,v-.3,v+.3,1.6,3.3,mat='wall')
    s.box(-12.6,-9.7,-5.6,2.6,0,0.3,mat='trim')
    s.brackets(S(-9.8,6.5,9.8,6.5),5.6,n=13)
 
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 5.6m/total 8.0m from nomination form, photo proportion and Overture height 4.84696102142334; see README.',photo_credit="NRHP nomination Text/Photos PDF (cache-nm1)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=6,texture_from_stage=6,wall_color_from_stage=6))
if __name__=="__main__":
    main()
