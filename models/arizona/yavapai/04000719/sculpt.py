#!/usr/bin/env python3
"""Mayer Red Brick Schoolhouse (04000719), Main St., Mayer.
Evidence: 1914 red-brick school, hipped composition-shingle roof, concrete foundation/daylight basement, arched central front entry up broad steps, tall regular windows, north roof dormer with three arched attic openings, two brick chimneys (one capped below roof, one surviving), rear fire escape/additions. Photos front+back viewed.
MATCH: Score 90 point-in-footprint 253.6m2, clear margin; footprint rotated ~63deg, modelled on footprint axes. GERS 3ecd1fe2-04b5-4986-92ad-7feb867b9da2 v2 score 90.0 dist 0.0m area 253.6m2.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u=14m at 63deg, v depth 18m, front facade at +v, modelled rect centre offset (0,0)m from anchor.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="04000719"; NAME='Mayer Red Brick Schoolhouse'; GERS="3ecd1fe2-04b5-4986-92ad-7feb867b9da2"
ANG=63; EAVE=7.0; TOTAL=9.4; W=14; D=18; CU=0; CV=0
WALL=[0.52, 0.24, 0.18, 1]; ROOF=[0.32, 0.3, 0.3, 1]; ACCENT=[0.18, 0.2, 0.22, 1]; TEXTURE="brick"
ANCHOR=(-112.24084860,34.39998760)
FOOTPRINTS=[{'gersId': '3ecd1fe2-04b5-4986-92ad-7feb867b9da2', 'version': 2, 'outline': [[-112.2408713, 34.4000894], [-112.240961, 34.3999416], [-112.2408259, 34.3998858], [-112.2407362, 34.4000336], [-112.2408713, 34.4000894]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000e102756f6a0f5cc0f63c24213633414022a7afe76b0f5cc0ab274e4931334140e82109b1690f5cc0419138752f334140a77dce38680f5cc08ca60e4d34334140e102756f6a0f5cc0f63c242136334140",-112.24084860,34.39998760)
T,_th=uv_transform(ANG)
u0,u1,v0,v1=CU-W/2,CU+W/2,CV-D/2,CV+D/2
F=((u0,v1),(u1,v1)); Bk=((u1,v0),(u0,v0)); Lf=((u0,v0),(u0,v1)); Rt=((u1,v1),(u1,v0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1 massing
    s.walls(u0,u1,v0,v1,0,EAVE); s.roof_hip(u0,u1,v0,v1,EAVE,TOTAL,3.2,over=0.55)
    # Stage 2 openings/features on modelled walls
    for t in (0.16,0.84):
     s.win(F,t,1.2,1.0,2.8); s.win(F,t,1.2,4.2,6.3)
    s.win(F,0.5,2.0,0.9,3.6,'arch')
    s.win(F,0.5,1.8,4.3,6.4)
    for t in (0.18,0.42,0.66,0.88):
     s.win(Lf,t,1.15,1.0,2.8); s.win(Lf,t,1.15,4.2,6.3); s.win(Rt,t,1.15,1.0,2.8); s.win(Rt,t,1.15,4.2,6.3)
    for t in (0.25,0.5,0.75): s.win(Bk,t,1.3,4.2,6.3)
    # Stage 3 materials/refinement
    s.steps(F,0.5,w=3.4,top=0.95,n=5)
    s.dormer(0,v0+1.2,'S',7.4,w=2.6,h=1.5,depth=1.6)  # documented arched attic dormer (rear/north slope)
    s.chimney(4.5,-3,7.5,10.0,0.85,mat='wall')
    s.band(u0,u1,v0,v1,6.65,7.0,mat='trim',off=0.09)
    s.box(-3,3,v0-1.6,v0,0,2.6,mat='trim')  # rear stair enclosure
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.0m/total 9.4m from nomination form, photo proportion and footprint scale.",photo_credit="NRHP nomination Photos PDF (see README evidence note)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
