#!/usr/bin/env python3
"""Lea Theater (06001251), 106 E. Central St., Lovington.
Evidence read/viewed: 1948 Art Deco/Modernistic two-story brick/tile theater, shed roof masked by stepped parapet with brick coping, blonde-brick upper facade, vertical molding + blue terracotta stars, vertical neon sign dividing grouped 3-light projection-room windows, triangular marquee over recessed tiled entry, rounded ticket booth, paired doors, poster cases/glass block, 50x100ft auditorium. Photos 1-2 viewed.
MATCH: Score 90 point-in-footprint; footprint 22.4x15.6m is wider/shallower than 50x100ft auditorium: merged with neighbours and truncated rear; modelled 15.2m-wide theater block centred in footprint. Anchor vertex-mean.
Frame: u axis 0.0 deg from east, v 90 deg CCW; coordinates in metres about anchor.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF='06001251'; NAME='Lea Theater'; GERS='4e9b0ade-e581-41fd-a5e9-aabf596fd8c1'
ANG=0; EAVE=7.4; TOTAL=9.2
WALL=[0.72, 0.58, 0.42, 1]; ROOF=[0.45, 0.42, 0.4, 1]; ACCENT=[0.04, 0.22, 0.42, 1]; TEXTURE='brick'
ANCHOR=(-103.3488755,32.9497477875)
FOOTPRINTS=[{"gersId": '4e9b0ade-e581-41fd-a5e9-aabf596fd8c1', "version": 1, "outline": [[-103.3487611, 32.9497466], [-103.3487605, 32.9498165], [-103.3489196, 32.9498175], [-103.3489987, 32.9498186], [-103.3490007, 32.9496795], [-103.3489094, 32.9496786], [-103.3488275, 32.9496777], [-103.3488265, 32.9497473], [-103.3487611, 32.9497466]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('010300000001000000090000007da7131a52d659c05c3eed4b91794040be688f1752d659c0c0594a9693794040bdbbdfb254d659c091d5ad9e937940402db6a4fe55d659c0f610e8a793794040fe31080756d659c040170d198f7940401691178854d659c0045b80118f794040821c943053d659c0c99ef3098f7940409a5e622c53d659c06e7bcc51917940407da7131a52d659c05c3eed4b91794040',-103.3488755,32.9497477875)
T,_th=uv_transform(ANG)
def S(u0,v0,u1,v1): return ((u0,v0),(u1,v1))
def flat(s,u0,u1,v0,v1,h): s.box(u0,u1,v0,v1,h,h+0.18,mat="roof")
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-7.6,7.6,-7.6,7.7,0,7.4)
    s.roof_shed_v(-7.6,7.6,-7.6,7.7,7.9,7.3,over=.25)
    # Stage 2: openings/features
    s.win(S(-7.6,7.7,7.6,7.7),.32,1.5,.1,2.9,'door'); s.win(S(-7.6,7.7,7.6,7.7),.68,1.5,.1,2.9,'door')
    s.win(S(-7.6,7.7,7.6,7.7),.5,1.4,.4,2.6)
    for t in (.12,.88): s.win(S(-7.6,7.7,7.6,7.7),t,1.8,1.0,3.0)
    for t in (.36,.64): s.win(S(-7.6,7.7,7.6,7.7),t,1.9,5.0,6.7)
    for t in (.25,.5,.75): s.win(S(7.6,7.7,7.6,-7.6),t,1.0,4.6,6.2)
    # Stage 3: materials/refinement
    s.box(-7.6,7.6,7.7,8.0,7.4,8.3,mat='wall'); s.box(-4.5,4.5,7.7,8.05,8.3,9.0,mat='wall'); s.box(-1.6,1.6,7.7,8.1,9.0,9.2,mat='accent')
    s.cyl(0,8.6,.85,0,2.7,mat='trim',seg=10)
    # Stage 5 fix: triangular marquee + blade sign (was flat slab + blue cross); recessed entry
    s.prism([(-5.4,7.6),(5.4,7.6),(0,11.2)],2.75,3.3,mat='trim',cap='accent')
    s.prism([(-5.4,7.6),(5.4,7.6),(0,11.2)],3.3,3.55,mat='accent',cap='accent')
    s.box(-0.16,0.16,7.85,9.0,5.6,11.0,mat='accent'); s.box(-0.24,0.24,7.8,7.95,5.6,11.0,mat='trim')
    for u in (-4.6,4.6): s.box(u-.9,u+.9,7.65,7.95,0.7,2.9,mat='trim'); s.win(S(u-.9,7.96,u+.9,7.96),.5,1.3,1.0,2.6)
    s.win(S(-7.6,7.7,7.6,7.7),.5,2.6,4.9,6.8)
    for t in (.18,.82): s.win(S(-7.6,7.7,7.6,7.7),t,.75,7.55,8.3,'disc')
    s.box(-7.6,7.6,7.65,8.0,6.85,7.08,mat='trim')
    s.band(-7.6,7.6,-7.6,7.7,7.4,7.75,mat='wall',off=.1)
    # Stage 6 fix: auditorium depth read within footprint: stepped side/rear parapets, side/rear openings
    for u in (-7.6,7.6):
        s.box(u-.28,u+.28,-7.6,7.7,7.4,8.15,mat='wall'); s.box(u-.36,u+.36,-7.6,7.7,8.15,8.32,mat='trim')
        s.box(u-.28,u+.28,-7.6,-1.0,8.32,8.85,mat='wall')
    s.box(-7.6,7.6,-7.9,-7.35,7.4,8.5,mat='wall'); s.box(-4.0,4.0,-7.95,-7.3,8.5,9.1,mat='wall')
    s.box(-7.7,7.7,-7.95,-7.3,8.5,8.67,mat='trim')
    for t in (.16,.34,.52,.7,.88):
        s.win(S(7.88,7.7,7.88,-7.6),t,1.05,4.7,6.5); s.win(S(-7.88,-7.6,-7.88,7.7),t,1.05,4.7,6.5)
    for t in (.22,.5,.78): s.win(S(7.6,-7.92,-7.6,-7.92),t,1.3,1.0,3.2)
    s.win(S(7.88,7.7,7.88,-7.6),.93,1.4,0.1,2.9,'door'); s.win(S(-7.88,-7.6,-7.88,7.7),.07,1.4,0.1,2.9,'door')
    for u in (-6.4,-3.2,3.2,6.4): s.box(u-.16,u+.16,7.68,7.94,3.6,7.4,mat='trim')
    for u in (-4.8,4.8): s.win(S(u-.5,7.96,u+.5,7.96),.5,.62,7.62,8.24,'disc')
    s.cyl(0,-4.5,0.55,7.6,8.7,mat='trim',seg=10)
 
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 7.4m/total 9.2m from nomination form, photo proportion and Overture height None; see README.',photo_credit="NRHP nomination Text/Photos PDF (cache-nm1)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=6,texture_from_stage=6,wall_color_from_stage=6))
if __name__=="__main__":
    main()
