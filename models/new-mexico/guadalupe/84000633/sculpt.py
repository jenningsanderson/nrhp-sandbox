#!/usr/bin/env python3
"""Moise, Julius J., House (84000633), 400 Capitan, Santa Rosa.
Evidence read/viewed: 1904 Colonial Revival story-and-half house 27x42ft, rusticated sandstone foundation, brick-veneer first floor, clapboard/shingle gambrel ends and dormers, gambrel roof, eave/frieze dividing floors, segmental-arch 1/1 windows, porch on sandstone foundation with Doric columns, oval-window entry door, rear utility room; contributing adobe garage/store 13x30ft south not modelled separately. Photos 2-3 viewed.
MATCH: Score 35.1 dist 4.9m; footprint 23.6x15.1m/304m2 merges house+porch+rear+garage vs 27x42ft=105m2 house; modelled house block centred in footprint. Anchor vertex-mean.
Frame: u axis 37.0 deg from east, v 90 deg CCW; coordinates in metres about anchor.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF='84000633'; NAME='Moise, Julius J., House'; GERS='de897b1c-4c5f-443f-bb90-321befd60fc8'
ANG=37; EAVE=3.6; TOTAL=7.4
WALL=[0.58, 0.34, 0.28, 1]; ROOF=[0.42, 0.4, 0.38, 1]; ACCENT=[0.07, 0.11, 0.15, 1]; TEXTURE='brick'
ANCHOR=(-104.68384466666667,34.938783666666666)
FOOTPRINTS=[{"gersId": 'de897b1c-4c5f-443f-bb90-321befd60fc8', "version": 2, "outline": [[-104.683817, 34.938903], [-104.684021, 34.938775], [-104.683942, 34.938689], [-104.683796, 34.938781], [-104.683776, 34.938758], [-104.683716, 34.938796], [-104.683817, 34.938903]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('01030000000100000007000000badc60a8c32b5ac0e38e37f92d784140be310400c72b5ac0b5a679c7297841401897aab4c52b5ac0b60e0ef626784140ae484c50c32b5ac0978dcef9297841408a7269fcc22b5ac0df6dde382978414020f0c000c22b5ac0cdcea2772a784140badc60a8c32b5ac0e38e37f92d784140',-104.68384466666667,34.938783666666666)
T,_th=uv_transform(ANG)
def S(u0,v0,u1,v1): return ((u0,v0),(u1,v1))
def flat(s,u0,u1,v0,v1,h): s.box(u0,u1,v0,v1,h,h+0.18,mat="roof")
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-7.4,5.4,-1.1,7.1,0,3.6)
    s.roof_gable(-7.4,5.4,0.4,5.6,5.5,6.7,axis='u',over=.35,gable='trim')
    s.roof_shed_v(-7.4,5.4,5.4,7.2,5.5,3.7,over=.3)
    s.roof_shed_v(-7.4,5.4,-1.2,0.6,3.7,5.5,over=.3)
    # Stage 2: openings/features
    s.win(S(-7.4,7.1,5.4,7.1),.5,1.25,.15,2.8,'door')
    for t in (.16,.84): s.win(S(-7.4,7.1,5.4,7.1),t,1.5,1.1,3.1,'arch')
    for t in (.22,.5,.78): s.win(S(5.4,-1.1,-7.4,-1.1),t,1.1,1.1,3.0); s.win(S(5.4,7.1,5.4,-1.1),t,1.1,4.8,6.4)
    s.win(S(-7.4,-1.1,-7.4,7.1),.5,1.1,4.8,6.4)
    # Stage 3: materials/refinement
    s.dormer(-3.5,5.2,'N',4.7,w=1.9,h=1.8,depth=1.9); s.dormer(1.5,5.2,'N',4.7,w=1.9,h=1.8,depth=1.9)
    s.band(-7.4,5.4,-1.1,7.1,3.45,3.7,mat='trim',off=.08)
    s.chimney(3.5,1.5,6.4,8.1,.65)
    # Stage 5 fix: true gambrel profile (steep lower + shallow upper slopes); Doric porch; oval door
    s.box(-7.4,5.4,7.1,9.5,3.15,3.45,mat='trim')
    for u in (-6.8,-2.3,2.2,4.8): s.column(u,9.15,0.45,3.15,.2); s.box(u-.32,u+.32,8.83,9.47,2.85,3.15,mat='trim')
    s.box(-7.4,5.4,7.1,9.5,0,0.45,mat='trim')
    s.win(S(-7.4,7.12,5.4,7.12),.5,.62,1.75,2.45,'disc')
    s.band(-7.4,5.4,-1.1,7.1,0,0.7,mat='trim',off=.1)
    for t in (.3,.7): s.win(S(5.4,7.1,5.4,-1.1),t,1.2,1.1,3.0)
    # Stage 6 fix: clapboard/shingle gambrel ends vs brick first floor; separate adobe garage/store
    for u in (-7.52,5.52):
        s.box(u-.14,u+.14,-0.6,6.6,3.6,5.5,mat='trim')
        for h in (3.95,4.45,4.95): s.box(u-.2,u+.2,-0.4,6.4,h,h+0.14,mat='accent')
    for u in (-3.5,1.5):
        s.box(u-1.05,u+1.05,6.95,7.2,4.55,6.35,mat='trim')
    s.walls(-6.2,2.8,-8.6,-4.6,0,2.7,mat='trim'); s.roof_shed_v(-6.2,2.8,-8.6,-4.6,3.15,2.7,over=.25)
    s.win(S(-6.2,-4.6,2.8,-4.6),.35,2.6,0.05,2.3,mat='accent'); s.win(S(-6.2,-4.6,2.8,-4.6),.8,1.1,0.1,2.3,'door')
    s.band(-7.4,5.4,-1.1,7.1,0,0.7,mat='trim',off=.14)
 
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 3.6m/total 7.4m from nomination form, photo proportion and Overture height 3.781688690185547; see README.',photo_credit="NRHP nomination Text/Photos PDF (cache-nm1)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=6,texture_from_stage=6,wall_color_from_stage=6))
if __name__=="__main__":
    main()
