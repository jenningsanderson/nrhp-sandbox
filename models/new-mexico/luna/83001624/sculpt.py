#!/usr/bin/env python3
"""Deming Armory (83001624), 301 S. Silver Ave., Deming.
Evidence read/viewed: 1915-16 Trost & Trost two-story brick armory 132x50ft on poured concrete foundation/full basement, main arched entrance/lobby at head of concrete steps with brick guards, decorative concrete stepped parapet + coats of arms, belt courses/niches, pitched single-ridge asphalt-shingle roof draining inside parapets, two window rows main/balcony levels, west-end doors. Photo 1 viewed (Deming Armory/Luna Mimbres Museum facade).
MATCH: Score 50.4 dist 2.4m named Deming-Luna-Mimbres Museum (armory reuse); footprint L 39.8x41.5m merges 40x15.2m armory strip north + museum addition southeast; modelled armory strip, addition lower. Anchor vertex-mean.
Frame: u axis 8.0 deg from east, v 90 deg CCW; coordinates in metres about anchor.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF='83001624'; NAME='Deming Armory'; GERS='5e82a21e-8baf-4fc6-97ba-2b7126e10f3f'
ANG=8; EAVE=8.8; TOTAL=11.2
WALL=[0.56, 0.34, 0.28, 1]; ROOF=[0.36, 0.34, 0.34, 1]; ACCENT=[0.07, 0.11, 0.15, 1]; TEXTURE='brick'
ANCHOR=(-107.75665138571428,32.26655758571429)
FOOTPRINTS=[{"gersId": '5e82a21e-8baf-4fc6-97ba-2b7126e10f3f', "version": 2, "outline": [[-107.7565145, 32.2667761], [-107.7569322, 32.2667258], [-107.7569093, 32.2665901], [-107.7566365, 32.266623], [-107.7565968, 32.2663871], [-107.7565185, 32.2663965], [-107.7564519, 32.2664045], [-107.7565145, 32.2667761]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('01030000000100000008000000c91ccbbb6af05ac05e6d20b8252240408412c19371f05ac0eeff2d12242240407362b43371f05ac0fc77d89f1f2240406f9d7fbb6cf05ac043aed4b3202240408710fc146cf05ac0c449f5f8182240406a1492cc6af05ac06aa2cf4719224040d0df3ab569f05ac0ed80eb8a19224040c91ccbbb6af05ac05e6d20b825224040',-107.75665138571428,32.26655758571429)
T,_th=uv_transform(ANG)
def S(u0,v0,u1,v1): return ((u0,v0),(u1,v1))
def flat(s,u0,u1,v0,v1,h): s.box(u0,u1,v0,v1,h,h+0.18,mat="roof")
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-23.6,16.2,7,22.1,0,8.8)
    s.roof_gable(-23.6,16.2,7,22.1,8.8,10.5,axis='u',over=.12)
    s.walls(2.5,16.2,-19.4,7,0,5.2)
    flat(s,2.5,16.2,-19.4,7,5.2)
    # Stage 2: openings/features
    s.win(S(16.2,22.1,16.2,7),.5,4.2,.8,6.4,'arch')
    for t in (.14,.86): s.win(S(16.2,22.1,16.2,7),t,1.1,2.2,5.2)
    s.win(S(16.2,22.1,16.2,7),.5,3.4,6.9,8.3)
    for t in (.08,.2,.32,.44,.56,.68,.8,.92): s.win(S(-23.6,22.1,16.2,22.1),t,1.5,2.0,4.4); s.win(S(-23.6,22.1,16.2,22.1),t,1.5,5.4,7.8); s.win(S(16.2,7,-23.6,7),t,1.5,5.4,7.8)
    s.win(S(-23.6,7,-23.6,22.1),.5,1.4,.2,3.0,'door')
    # Stage 3: materials/refinement
    s.box(16.2,16.7,7,22.1,8.8,9.9,mat='wall'); s.box(16.2,16.75,11,18.1,9.9,10.9,mat='wall'); s.box(16.2,16.8,13.4,15.7,10.9,11.9,mat='trim')
    s.band(-23.6,16.2,7,22.1,4.85,5.15,mat='trim',off=.07)
    s.band(-23.6,16.2,7,22.1,8.45,8.85,mat='trim',off=.09)
    s.steps(S(16.2,22.1,16.2,7),.5,w=5,top=.9,n=5)
    # Stage 5 fix: main arched entrance at full scale with stepped parapet/coats (was token arch)
    s.box(16.2,17.5,10.3,18.8,0,7.8,mat='wall')
    s.win(S(17.5,18.8,17.5,10.3),.5,5.4,0.9,7.2,'arch')
    for v in (10.3,18.8): s.box(16.1,17.65,v-.4,v+.4,0,8.6,mat='trim')
    s.box(16.1,17.65,9.6,19.5,7.8,8.7,mat='wall'); s.box(16.1,17.7,11.4,17.7,8.7,9.8,mat='wall')
    s.box(16.1,17.75,13.2,15.9,9.8,11.0,mat='trim')
    for t in (.25,.75): s.win(S(17.72,19.5,17.72,9.6),t,.9,8.85,9.65,'disc',mat='trim')
    s.band(-23.6,16.2,7,22.1,8.8,9.35,mat='wall',off=.13)
    s.steps(S(17.5,18.8,17.5,10.3),.5,w=6.5,top=.9,n=6)
    s.box(17.5,19.6,10.0,10.9,0,0.9,mat='wall'); s.box(17.5,19.6,18.2,19.1,0,0.9,mat='wall')
    for t in (.25,.55,.85): s.win(S(16.2,-19.4,2.5,-19.4),t,1.5,1.6,4.4); s.win(S(2.5,7,2.5,-19.4),t,1.5,1.6,4.4)
    s.band(2.5,16.2,-19.4,7,5.2,5.6,mat='wall',off=.11)
    # Stage 6 fix: castellated parapet + coats of arms at scale; niches flanking the arch
    for i in range(9):
        v=10.0+i*1.15; s.box(16.1,17.8,v,v+0.62,11.0,11.75,mat='wall')
    for i in range(14):
        u=-23.0+i*2.9; s.box(u,u+1.5,21.75,22.35,9.35,10.05,mat='wall'); s.box(u,u+1.5,6.75,7.35,9.35,10.05,mat='wall')
    for t in (.18,.82):
        s.win(S(17.78,19.5,17.78,9.6),t,1.35,8.55,9.9,'disc',mat='accent')
        s.win(S(17.86,19.5,17.86,9.6),t,.85,8.8,9.65,'disc',mat='trim')
    for v in (11.2,17.9): s.win(S(17.55,v+1.0,17.55,v-1.0),.5,1.15,2.0,5.6,'arch')
    s.band(-23.6,16.2,7,22.1,4.85,5.2,mat='trim',off=.12)
    for t in (.14,.3,.46,.62,.78,.92): s.win(S(-23.6,22.25,16.2,22.25),t,.75,5.9,6.9,'arch')
 
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 8.8m/total 11.2m from nomination form, photo proportion and Overture height 6.171226501464844; see README.',photo_credit="NRHP nomination Text/Photos PDF (cache-nm1)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=6,texture_from_stage=6,wall_color_from_stage=6))
if __name__=="__main__":
    main()
