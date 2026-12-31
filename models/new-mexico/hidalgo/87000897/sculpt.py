#!/usr/bin/env python3
"""Hidalgo County Courthouse (87000897), 300 S. Shakespeare St., Lordsburg.
Evidence read/viewed: 1926 two-story red brick Neo-Classical courthouse with basement, flat roof, protruding metal cornice + pressed-metal cresting, concrete bands/spandrels, metal windows in vertical two-story bands, pedimented entrance with pilasters/floral medallions/dentil cornice, 1978 non-contributing north addition, jail east (not modelled). Photo 1 viewed.
MATCH: Score 109.5 point-in-footprint, name-sim 0.78; footprint main block south + narrower north addition matches text. Anchor vertex-mean.
Frame: u axis -17.5 deg from east, v 90 deg CCW; coordinates in metres about anchor.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF='87000897'; NAME='Hidalgo County Courthouse'; GERS='875d6250-fbff-4c7c-9b3e-01a5624ea4bd'
ANG=-17.5; EAVE=7.8; TOTAL=8.4
WALL=[0.56, 0.3, 0.24, 1]; ROOF=[0.45, 0.45, 0.46, 1]; ACCENT=[0.07, 0.11, 0.15, 1]; TEXTURE='brick'
ANCHOR=(-108.70795518461539,32.348112376923076)
FOOTPRINTS=[{"gersId": '875d6250-fbff-4c7c-9b3e-01a5624ea4bd', "version": 3, "outline": [[-108.7078655, 32.3482293], [-108.7079675, 32.3482564], [-108.7079995, 32.3481702], [-108.7079808, 32.3481652], [-108.7079989, 32.3481167], [-108.7080327, 32.3481257], [-108.708104, 32.3479339], [-108.7079463, 32.347892], [-108.7078749, 32.3480837], [-108.7079273, 32.3480977], [-108.7079172, 32.3481248], [-108.7079055, 32.3481217], [-108.7078973, 32.3481436], [-108.7078655, 32.3482293]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('0103000000010000000e000000de1d19ab4d2d5bc0268117c7922c404060c8ea564f2d5bc0b44f6caa932c4040668522dd4f2d5bc08c3853d7902c40408a8cb38e4f2d5bc07acd61ad902c4040a8469eda4f2d5bc081d888168f2c4040e9bf6268502d5bc0d43208628f2c4040ad8a7093512d5bc0bad51819892c4040c074fffd4e2d5bc020459db9872c4040314a86d24d2d5bc0a5e2b5018e2c4040845c4eae4e2d5bc00aa826778e2c4040a891f1834e2d5bc099767b5a8f2c404025cade524e2d5bc093437a408f2c40404f1b7a304e2d5bc0e62730f88f2c4040de1d19ab4d2d5bc0268117c7922c4040',-108.70795518461539,32.348112376923076)
T,_th=uv_transform(ANG)
def S(u0,v0,u1,v1): return ((u0,v0),(u1,v1))
def flat(s,u0,u1,v0,v1,h): s.box(u0,u1,v0,v1,h,h+0.18,mat="roof")
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-7.4,8.2,-23,-0.8,0,7.8)
    flat(s,-7.4,8.2,-23,-0.8,7.8)
    s.walls(-5.9,4.2,-0.8,14.9,0,5.6)
    flat(s,-5.9,4.2,-0.8,14.9,5.6)
    # Stage 2: openings/features
    s.win(S(-7.4,-23,8.2,-23),.5,2.0,.2,3.4,'door')
    for t in (.14,.3,.7,.86): s.win(S(-7.4,-23,8.2,-23),t,1.2,1.2,3.6); s.win(S(-7.4,-23,8.2,-23),t,1.2,4.4,7.0)
    for t in (.12,.3,.48,.66,.84): s.win(S(8.2,-23,8.2,-0.8),t,1.3,1.2,7.0); s.win(S(-7.4,-0.8,-7.4,-23),t,1.3,1.2,7.0)
    for t in (.25,.55,.85): s.win(S(-5.9,14.9,4.2,14.9),t,1.2,1.4,4.2)
    # Stage 3: materials/refinement
    s.band(-7.4,8.2,-23,-0.8,7.45,7.9,mat='trim',off=.14)
    s.band(-7.4,8.2,-23,-0.8,3.9,4.15,mat='trim',off=.07)
    s.box(-3.2,4.0,-24.2,-23,4.2,4.5,mat='trim'); s.pyramid(.4,-23.6,3.9,.8,4.5,5.7,mat='trim')
    s.column(-2.7,-24.0,0,4.2,.18); s.column(3.5,-24.0,0,4.2,.18)
    s.steps(S(-7.4,-23,8.2,-23),.5,w=3.4,top=.45,n=3)
    # Stage 5 fix: pedimented entrance at full scale; protruding cornice + cresting; medallions
    s.column(-2.9,-24.6,0,4.6,.24); s.column(3.7,-24.6,0,4.6,.24)
    s.box(-3.5,-2.9,-23.3,-22.9,0,4.6,mat='trim'); s.box(3.7,4.3,-23.3,-22.9,0,4.6,mat='trim')
    s.box(-3.6,4.4,-25.0,-22.9,4.6,5.05,mat='trim')
    s.roof_gable(-3.6,4.4,-25.0,-22.9,5.05,6.3,axis='v',over=.15,mat='trim',gable='trim')
    for t in (.2,.5,.8): s.win(S(-3.6,-25.02,4.4,-25.02),t,.55,4.62,4.98,'disc',mat='wall')
    s.band(-7.4,8.2,-23,-0.8,7.7,8.15,mat='trim',off=.24)
    s.brackets(S(-7.4,-23,8.2,-23),7.7,n=14)
    for i in range(14): s.box(-7.2+i*1.18,-6.95+i*1.18,-23.15,-22.95,8.15,8.55,mat='accent')
    for i in range(18): s.box(8.05,8.25,-22.6+i*1.22,-22.35+i*1.22,8.15,8.55,mat='accent')
    for v in (-19,-15,-11,-7,-3.5): s.box(8.2,8.42,v-.18,v+.18,1.0,7.4,mat='trim'); s.box(-7.62,-7.4,v-.18,v+.18,1.0,7.4,mat='trim')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 7.8m/total 8.4m from nomination form, photo proportion and Overture height 6.8232269287109375; see README.',photo_credit="NRHP nomination Text/Photos PDF (cache-nm1)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
