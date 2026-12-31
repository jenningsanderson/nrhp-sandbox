#!/usr/bin/env python3
"""Bank of Portales (84000635), 123 Main, Portales.
Evidence read/viewed: 1902-03 two-story flat-roofed brick commercial bank 30x60ft, common-bond brick, brick-veneer front, projecting/corbeled brick cornice + string course with short piers/sandstone coping, 1/1 second-floor windows with rusticated sandstone sills/lintels front+east, large fixed ground window + double doors with transoms/sandstone lintels, 12ft pressed-metal ceiling inside. Photos 2-3 viewed (Citizens National Bank facade, parapet).
MATCH: Nearest 42.9x12.7m merged commercial strip (score 30.9) rejected by size; reassigned to named 'Bank of Portales Historic Site' footprint 15.4x7.7m (ratio 2.0 = 30x60ft) 94.6m south, NRHP point offset flagged. Anchor vertex-mean of chosen footprint.
Frame: u axis -48.5 deg from east, v 90 deg CCW; coordinates in metres about anchor.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF='84000635'; NAME='Bank of Portales'; GERS='a63d045e-58ca-4f0c-8e9a-70c534c679c8'
ANG=-48.5; EAVE=7.6; TOTAL=8.6
WALL=[0.56, 0.32, 0.26, 1]; ROOF=[0.45, 0.43, 0.41, 1]; ACCENT=[0.07, 0.11, 0.15, 1]; TEXTURE='brick'
ANCHOR=(-103.337351275,34.18701075)
FOOTPRINTS=[{"gersId": 'a63d045e-58ca-4f0c-8e9a-70c534c679c8', "version": 2, "outline": [[-103.3374416, 34.1869901], [-103.3373848, 34.1869397], [-103.3372616, 34.1870309], [-103.3373171, 34.1870823], [-103.3374416, 34.1869901]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('01030000000100000005000000d613a7a498d559c08016a64aef174140b88a6ab697d559c07be9dca3ed174140968cadb195d559c0b56be7a0f01741406c38769a96d559c08a141450f2174140d613a7a498d559c08016a64aef174140',-103.337351275,34.18701075)
T,_th=uv_transform(ANG)
def S(u0,v0,u1,v1): return ((u0,v0),(u1,v1))
def flat(s,u0,u1,v0,v1,h): s.box(u0,u1,v0,v1,h,h+0.18,mat="roof")
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-3.8,3.8,-7.7,7.7,0,7.6)
    flat(s,-3.8,3.8,-7.7,7.7,7.6)
    # Stage 2: openings/features
    for t in (.22,.5,.78): s.win(S(-3.8,7.7,3.8,7.7),t,1.25,4.6,6.9)
    s.win(S(-3.8,7.7,3.8,7.7),.3,3.1,0.65,3.05); s.win(S(-3.8,7.7,3.8,7.7),.74,2.0,.05,3.05,'door')
    for t in (.2,.45,.7,.9): s.win(S(3.8,7.7,3.8,-7.7),t,1.1,4.6,6.9); s.win(S(3.8,7.7,3.8,-7.7),t,1.1,1.2,3.4)
    # Stage 3: materials/refinement
    s.band(-3.8,3.8,-7.7,7.7,7.15,7.65,mat='wall',off=.13)
    s.band(-3.8,3.8,-7.7,7.7,3.95,4.25,mat='trim',off=.08)
    s.box(-3.8,3.8,7.7,8.0,7.6,8.35,mat='wall'); s.box(-1.5,1.5,7.7,8.05,8.35,8.85,mat='wall')
    for u in (-3.55,3.55): s.box(u-.28,u+.28,7.7,8.05,7.6,8.9,mat='wall')
    s.box(-3.6,3.6,7.7,9.1,3.55,3.72,mat='roof')
    # Stage 5 fix: corbeled cornice + string course with piers/coping at readable scale; east windows dark
    s.brackets(S(-3.8,7.85,3.8,7.85),7.15,n=11); s.brackets(S(3.95,7.7,3.95,-7.7),7.15,n=16)
    s.band(-3.8,3.8,-7.7,7.7,7.35,7.8,mat='wall',off=.2)
    s.band(-3.8,3.8,-7.7,7.7,3.9,4.3,mat='trim',off=.14)
    s.box(-3.95,3.95,7.65,8.1,8.3,8.62,mat='trim')
    for u in (-1.9,0.0,1.9): s.box(u-.3,u+.3,7.7,8.05,7.6,8.55,mat='wall')
    for t in (.22,.5,.78):
        u=-3.8+7.6*t; s.box(u-.85,u+.85,7.68,7.92,6.95,7.2,mat='trim'); s.box(u-.85,u+.85,7.68,7.92,4.3,4.55,mat='trim')
    for t in (.25,.55,.85): s.win(S(-3.8,-7.7,3.8,-7.7),t,1.2,4.6,6.9); s.win(S(-3.8,7.7,-3.8,-7.7),t,1.2,4.6,6.9)
    for u in (-3.2,3.2): s.column(u,8.9,0,3.55,.07,mat='accent')
    # Stage 6 fix: ground-floor storefront: large fixed window + double doors, transoms, sandstone lintels
    s.win(S(-3.8,7.78,3.8,7.78),.3,3.1,3.12,3.62); s.win(S(-3.8,7.78,3.8,7.78),.74,2.0,3.12,3.62)
    for u in (-2.55,-1.52,-0.5): s.box(u-.06,u+.06,7.72,7.88,0.65,3.62,mat='trim')
    s.box(-3.15,0.05,7.7,7.9,0,0.65,mat='trim'); s.box(-3.25,0.15,7.68,7.94,3.62,3.92,mat='trim')
    s.box(0.85,3.35,7.68,7.94,3.62,3.92,mat='trim')
    s.box(-3.6,3.6,9.02,9.18,3.38,3.72,mat='accent')
    for t in (.2,.45,.7,.9): s.win(S(-3.8,7.7,-3.8,-7.7),t,1.1,1.2,3.4)
    s.win(S(3.8,7.7,3.8,-7.7),.08,1.1,1.2,3.4)
 
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 7.6m/total 8.6m from nomination form, photo proportion and Overture height None; see README.',photo_credit="NRHP nomination Text/Photos PDF (cache-nm1)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=6,texture_from_stage=6,wall_color_from_stage=6))
if __name__=="__main__":
    main()
