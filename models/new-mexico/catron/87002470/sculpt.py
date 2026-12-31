#!/usr/bin/env python3
"""Mogollon Baldy Lookout Cabin (87002470), Gila National Forest, Mogollon Baldy Peak.
Evidence read/viewed: Lookout cabin beside steel fire tower: log cabin with steep gable roof, small window in gable end, chimney; tower is separate alt footprint and not modelled under cabin ref. Text PDF not digitized (placeholder); Photos PDF viewed (tower + cabin). Form details beyond photo are inferred, flagged.
MATCH: Score 58.4 dist 2.5m name Mogollon Baldy Cabin; tower alt 55.5 rejected as separate structure. Footprint 9.1x7.3m may include porch. Anchor vertex-mean.
Frame: u axis -47.2 deg from east, v 90 deg CCW; coordinates in metres about anchor.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF='87002470'; NAME='Mogollon Baldy Lookout Cabin'; GERS='e1850317-b0bb-481d-8299-96dc0331f506'
ANG=-47.2; EAVE=3.1; TOTAL=5.2
WALL=[0.4, 0.29, 0.19, 1]; ROOF=[0.62, 0.64, 0.66, 1]; ACCENT=[0.07, 0.11, 0.15, 1]; TEXTURE='clapboard'
ANCHOR=(-108.59435655,33.27164945)
FOOTPRINTS=[{"gersId": 'e1850317-b0bb-481d-8299-96dc0331f506', "version": 2, "outline": [[-108.5942945, 33.2716417], [-108.5943605, 33.2717018], [-108.5944186, 33.2716572], [-108.5943526, 33.2715971], [-108.5942945, 33.2716417]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('01030000000100000005000000556ccceb08265bc06cddbc27c5a2404030629f000a265bc0d6a1e41fc7a2404095c84ff40a265bc089dcc2a9c5a24040b9d27cdf09265bc01f189bb1c3a24040556ccceb08265bc06cddbc27c5a24040',-108.59435655,33.27164945)
T,_th=uv_transform(ANG)
def S(u0,v0,u1,v1): return ((u0,v0),(u1,v1))
def flat(s,u0,u1,v0,v1,h): s.box(u0,u1,v0,v1,h,h+0.18,mat="roof")
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-4.5,4.5,-3.6,3.6,0,3.1)
    s.roof_gable(-4.5,4.5,-3.6,3.6,3.1,4.5,axis='u',over=.25)
    # Stage 2: openings/features
    s.win(S(-4.5,3.6,4.5,3.6),.62,1.1,.1,2.4,'door')
    for t in (.2,.85): s.win(S(-4.5,3.6,4.5,3.6),t,0.9,1.25,2.35); s.win(S(4.5,-3.6,-4.5,-3.6),t,0.9,1.25,2.35)
    s.win(S(4.5,3.6,4.5,-3.6),.5,1.0,3.6,4.6); s.win(S(-4.5,-3.6,-4.5,3.6),.5,1.0,1.2,2.4)
    # Stage 3: materials/refinement
    s.band(-4.5,4.5,-3.6,3.6,.0,.5,mat='trim',off=.1)
    s.chimney(2.8,0,4.4,5.9,.6)
    # Stage 5 fix: moderate-pitch light metal roof (was oversized dark slab); log courses; stone base
    for h in (0.72,1.18,1.66,2.12,2.6): s.band(-4.5,4.5,-3.6,3.6,h,h+0.07,mat='accent',off=.04)
    s.roof_shed_v(-1.2,4.7,3.5,5.4,2.95,2.6,over=.15)
    # Stage 6 fix: log ends at corners, porch posts/deck, window trim (stripes now thin dark chinking)
    for u,v in ((-4.5,-3.6),(-4.5,3.6),(4.5,-3.6),(4.5,3.6)):
        for h in (0.55,1.45,2.35): s.box(u-.22,u+.22,v-.22,v+.22,h,h+0.34,mat='wall')
    s.box(-1.2,4.7,3.6,5.4,0,0.28,mat='trim')
    for u in (-0.9,1.7,4.4): s.column(u,5.15,0.28,2.62,.13,mat='wall')
    s.box(-4.62,4.62,3.55,3.78,2.95,3.14,mat='trim')
    s.win(S(-4.5,3.68,4.5,3.68),.2,1.05,1.18,2.42,mat='trim'); s.win(S(-4.5,3.68,4.5,3.68),.85,1.05,1.18,2.42,mat='trim')
 
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 3.1m/total 5.2m from nomination form, photo proportion and Overture height None; see README.',photo_credit="NRHP nomination Text/Photos PDF (cache-nm1)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=6,texture_from_stage=6,wall_color_from_stage=6))
if __name__=="__main__":
    main()
