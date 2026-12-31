#!/usr/bin/env python3
"""Fort Sumner Community House (03000798), Jct. of US 84 and Baker Ave., Fort Sumner.
Evidence read/viewed: 1940 one-story adobe/stucco Community House facing US 84 north; moderate side-gable roof, exposed rafters/brackets, steeper front-entry gable, heavy porch supports with side arches, 1942 pitched-roof south addition (Woman's Club) + rear storage. Photos 1 viewed (facing southeast).
MATCH: Nearest 12.3m, score 27.7, no other candidate within 280m; footprint plan (north hall + wider south addition) matches nomination additions; assumptive road/junction identity (US 84/Baker Ave), flagged.
Frame: u axis 0.0 deg from east, v 90 deg CCW; coordinates in metres about anchor.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF='03000798'; NAME='Fort Sumner Community House'; GERS='b1a0cc5e-ddd5-4184-90a7-5878ffa74fac'
ANG=0; EAVE=3.8; TOTAL=6.2
WALL=[0.8, 0.68, 0.52, 1]; ROOF=[0.42, 0.36, 0.3, 1]; ACCENT=[0.07, 0.11, 0.15, 1]; TEXTURE='stucco'
ANCHOR=(-104.2449322,34.47857435)
FOOTPRINTS=[{"gersId": 'b1a0cc5e-ddd5-4184-90a7-5878ffa74fac', "version": 4, "outline": [[-104.2448077, 34.478596], [-104.2448426, 34.4785957], [-104.2448439, 34.4787394], [-104.2449887, 34.4787385], [-104.2449877, 34.478628], [-104.2450172, 34.4786278], [-104.2450169, 34.4785924], [-104.24499, 34.4785926], [-104.244989, 34.4784832], [-104.2449488, 34.4784835], [-104.244948, 34.4784071], [-104.2448059, 34.478408], [-104.2448077, 34.478596]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('0103000000010000000d000000c653eaedaa0f5ac08bff3ba2423d4140baea4b80ab0f5ac0ccc0b79f423d414002c8bf85ab0f5ac041272955473d4140ee9815e5ad0f5ac0056b9c4d473d414006dbe3e0ad0f5ac09679abae433d4140483d9f5cae0f5ac06cfafdac433d4140e81d5d5bae0f5ac09c0e0984423d4140367689eaad0f5ac0c68db685423d41404eb857e6ad0f5ac0bcd7ffef3e3d4140724cbb3dad0f5ac07b1684f23e3d41401e4e603aad0f5ac04c56a0713c3d41408b975de6aa0f5ac088122d793c3d4140c653eaedaa0f5ac08bff3ba2423d4140',-104.2449322,34.47857435)
T,_th=uv_transform(ANG)
def S(u0,v0,u1,v1): return ((u0,v0),(u1,v1))
def flat(s,u0,u1,v0,v1,h): s.box(u0,u1,v0,v1,h,h+0.18,mat="roof")
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-5.2,8.1,1.5,18.1,0,3.8)
    s.roof_gable(-5.2,8.1,1.5,18.1,3.8,4.8,axis='u',over=.35)
    s.walls(-5.2,11.5,-18.4,1.5,0,3.4)
    s.roof_gable(-5.2,11.5,-18.4,1.5,3.4,4.4,axis='u',over=.35)
    # Stage 2: openings/features
    s.win(S(-5.2,18.1,8.1,18.1),.5,1.6,.15,2.8,'door')
    for t in (.15,.32,.68,.85): s.win(S(-5.2,18.1,8.1,18.1),t,1.5,1.0,2.8)
    for t in (.15,.35,.55,.75,.9): s.win(S(8.1,18.1,8.1,1.5),t,1.4,1.1,2.7); s.win(S(-5.2,1.5,-5.2,18.1),t,1.4,1.1,2.7)
    for t in (.2,.45,.7,.88): s.win(S(11.5,1.5,11.5,-18.4),t,1.4,1.0,2.5)
    s.win(S(-5.2,-18.4,11.5,-18.4),.7,1.2,.1,2.5,'door')
    # Stage 3: materials/refinement
    s.brackets(S(-5.2,18.1,8.1,18.1),3.75,n=7); s.brackets(S(8.1,18.1,8.1,1.5),3.75,n=8)
    s.chimney(6.5,8,4.5,6.1,.7)
    # Stage 5 fix: central front-entry gable + heavy arched porch supports (was tiny canopy); roofs lowered
    s.box(-1.7,-0.8,19.5,20.5,0,3.3,mat='wall'); s.box(3.7,4.6,19.5,20.5,0,3.3,mat='wall')
    s.win(S(-0.8,20.55,3.7,20.55),.5,4.0,1.6,3.45,'arch')
    s.win(S(-0.8,18.1,-0.8,20.5),.5,2.0,1.6,3.3,'arch'); s.win(S(3.7,20.5,3.7,18.1),.5,2.0,1.6,3.3,'arch')
    s.roof_gable(-2.1,5.0,17.8,20.8,3.3,5.5,axis='v',over=.35,gable='trim')
    s.brackets(S(-5.2,18.1,8.1,18.1),3.8,n=9); s.brackets(S(8.1,18.1,8.1,1.5),3.8,n=10); s.brackets(S(-5.2,1.5,-5.2,18.1),3.8,n=10)
    # Stage 6 fix: entry gable widened/raised to read against lowered main roofs; old canopy deleted
    s.box(-2.1,5.0,20.35,20.65,3.3,3.62,mat='trim')
    s.brackets(S(-2.0,20.6,4.9,20.6),3.3,n=7)
    s.box(-5.35,8.25,18.0,18.3,3.62,3.86,mat='trim'); s.box(-5.35,11.65,-18.55,-18.25,3.22,3.46,mat='trim')
    for u in (-4.2,7.2): s.box(u-.35,u+.35,17.95,18.35,0,3.8,mat='wall')
 
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 3.8m/total 6.2m from nomination form, photo proportion and Overture height 3.9707229137420654; see README.',photo_credit="NRHP nomination Text/Photos PDF (cache-nm1)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=6,texture_from_stage=6,wall_color_from_stage=6))
if __name__=="__main__":
    main()
