#!/usr/bin/env python3
"""Midway Service Station (04001479), 38797 US 70, Kenna.
Evidence read/viewed: 1938-54 Mission/Spanish Colonial Revival service station, buff brick with red-brick accent bands, stepped parapets on three elevations with concrete capstones/shield panels, red metal tile pent roofs, 33ft canopy on riveted girders/posts over pump islands, display windows + sales entry behind canopy, east drugstore entry with glass-block surround/transom, west restroom volume; separate freestanding garage west (alt footprint, not modelled). Photos 2-3 viewed.
MATCH: Nearest 8.8m score 31.2; 19.3x24.3m footprint includes main building + canopy; 61m2 west alt is separate garage, rejected for main ref. Assumptive US 70 road identity, flagged.
Frame: u axis 0.0 deg from east, v 90 deg CCW; coordinates in metres about anchor.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF='04001479'; NAME='Midway Service Station'; GERS='a543cd25-51b9-4859-9319-d66af4ea17c5'
ANG=0; EAVE=4.4; TOTAL=5.6
WALL=[0.8, 0.68, 0.5, 1]; ROOF=[0.62, 0.28, 0.2, 1]; ACCENT=[0.3, 0.1, 0.08, 1]; TEXTURE='brick'
ANCHOR=(-103.772254475,33.841997625000005)
FOOTPRINTS=[{"gersId": 'a543cd25-51b9-4859-9319-d66af4ea17c5', "version": 2, "outline": [[-103.7721536, 33.8421074], [-103.7723591, 33.8421049], [-103.7723553, 33.8418879], [-103.7721499, 33.8418903], [-103.7721536, 33.8421074]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('0103000000010000000500000046dfeef66af159c01c5cdf2ccaeb404027d1dc546ef159c093a6e617caeb40401b99ec446ef159c0f6b292fbc2eb404005076ae76af159c0eaa8b40fc3eb404046dfeef66af159c01c5cdf2ccaeb4040',-103.772254475,33.841997625000005)
T,_th=uv_transform(ANG)
def S(u0,v0,u1,v1): return ((u0,v0),(u1,v1))
def flat(s,u0,u1,v0,v1,h): s.box(u0,u1,v0,v1,h,h+0.18,mat="roof")
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-9.5,9.5,-12,1.5,0,4.4)
    s.box(-9.5,9.5,-12,1.5,4.4,4.58,mat='trim')  # flat roof deck, not red tile
    # Stage 2: openings/features
    s.win(S(-9.5,1.5,9.5,1.5),.42,1.4,.1,2.9,'door')
    for t in (.12,.26,.6,.78,.9): s.win(S(-9.5,1.5,9.5,1.5),t,2.3,0.8,3.3)
    s.win(S(9.5,1.5,9.5,-12),.3,1.3,.1,2.9,'door')
    for t in (.55,.82): s.win(S(9.5,1.5,9.5,-12),t,1.6,1.2,3.1); s.win(S(-9.5,-12,-9.5,1.5),t,1.6,1.2,3.1)
    # Stage 3: materials/refinement
    s.box(-9.5,9.5,1.35,1.65,4.4,5.5,mat='wall'); s.box(-3.5,3.5,1.3,1.7,5.5,6.1,mat='wall')
    s.band(-9.5,9.5,-12,1.5,3.75,4.05,mat='accent',off=.07)
    # Stage 5 fix: canopy at 33ft scale (was building-wide slab); stepped parapets + shields; display glass
    s.box(-5.2,5.2,1.5,8.6,4.2,4.45,mat='trim'); s.box(-5.2,5.2,8.35,8.65,3.75,4.45,mat='trim')
    s.box(-5.2,-4.95,1.5,8.6,3.85,4.2,mat='accent'); s.box(4.95,5.2,1.5,8.6,3.85,4.2,mat='accent')
    for u in (-4.6,4.6): s.column(u,8.0,0,4.2,.22,mat='wall'); s.box(u-.5,u+.5,7.5,8.5,0,0.35,mat='trim')
    s.box(-9.5,9.5,1.3,1.7,4.4,5.3,mat='wall'); s.box(-4.5,4.5,1.25,1.75,5.3,5.95,mat='wall'); s.box(-1.4,1.4,1.2,1.8,5.95,6.45,mat='trim')
    for t in (.22,.5,.78): s.win(S(-9.5,1.72,9.5,1.72),t,.8,4.55,5.2,'disc',mat='trim')
    s.roof_shed_v(-9.7,9.7,1.05,1.85,4.6,4.1,over=.08,mat='roof')
    s.roof_shed_u(9.5,10.3,-11.5,1.0,4.1,4.6,over=.08,mat='roof'); s.roof_shed_u(-10.3,-9.5,-11.5,1.0,4.6,4.1,over=.08,mat='roof')
    s.win(S(9.5,1.5,9.5,-12),.3,2.0,0.4,3.4,mat='trim')
    for h in (1.1,1.8,2.5): s.box(9.45,9.72,-4.6,-2.6,h,h+0.09,mat='accent')
    s.band(-9.5,9.5,-12,1.5,4.4,4.75,mat='wall',off=.12)
    # Stage 6 fix: parapets thickened with capstones + stepped side parapets (were fins)
    s.box(-9.6,9.6,1.15,1.85,5.3,5.48,mat='trim'); s.box(-4.6,4.6,1.1,1.9,5.95,6.13,mat='trim')
    for u in (-9.5,9.5):
        s.box(u-.3,u+.3,-12,1.5,4.4,5.05,mat='wall'); s.box(u-.38,u+.38,-12,1.5,5.05,5.22,mat='trim')
        s.box(u-.3,u+.3,-3.5,1.5,5.22,5.7,mat='wall'); s.box(u-.38,u+.38,-3.5,1.5,5.7,5.86,mat='trim')
    for t in (.22,.5,.78): s.win(S(-9.5,1.88,9.5,1.88),t,.55,4.68,5.12,'disc',mat='accent')
    s.band(-9.5,9.5,-12,1.5,3.75,4.05,mat='accent',off=.1)
 
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 4.4m/total 5.6m from nomination form, photo proportion and Overture height 2.8130860328674316; see README.',photo_credit="NRHP nomination Text/Photos PDF (cache-nm1)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=6,texture_from_stage=6,wall_color_from_stage=6))
if __name__=="__main__":
    main()
