#!/usr/bin/env python3
"""Telfair County Courthouse and Jail (95000720), Courthouse Sq., McRae.
Evidence: 1934 Colonial Revival two-story brick courthouse (1904 walls), I-shaped, front narrow side facing southwest, tile roof gable on central portion/flat rear, in-antis portico with three arched entrances, paired Corinthian pilasters, pedimented entrance, arched windows with keystones, stone beltcourse/panels, side/rear pedimented entrances. Photo 1 viewed. 1902 jail is separate building, NOT modelled.
MATCH: score71.3 dist4.9m name-sim0.85 'Telfair County Courthouse', margin68, area667.7m2; I-plan footprint matches. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 135deg, footprint u -17.3..16.7m v -20.1..21.3m.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="95000720"; NAME='Telfair County Courthouse and Jail'; GERS="e419f287-3e11-4175-950d-7309ef6c2470"
ANG=135; EAVE=8.2; TOTAL=11.2; W=34.1; D=41.3
U0=-17.32; U1=16.74; V0=-20.07; V1=21.25
WALL=[0.52, 0.3, 0.22, 1]; ROOF=[0.55, 0.32, 0.22, 1]; ACCENT=[0.88, 0.85, 0.78, 1]; TEXTURE="brick"
ANCHOR=(-82.89657518,32.06714383)
FOOTPRINTS=[
 {'gersId': 'e419f287-3e11-4175-950d-7309ef6c2470', 'version': 2, 'outline': [[-82.8964159, 32.0672647], [-82.8966145, 32.0673245], [-82.8966544, 32.0672293], [-82.896627, 32.0672211], [-82.8966745, 32.0671079], [-82.8967042, 32.0671169], [-82.8967459, 32.0670176], [-82.8965371, 32.0669547], [-82.8964971, 32.06705], [-82.8965205, 32.067057], [-82.8964633, 32.0671935], [-82.8964478, 32.0671888], [-82.8964159, 32.0672647]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000d0000005287cbe05eb954c06f5633219c084040a4a7c82162b954c01adcd6169e08404021f422c962b954c09f6a3ef89a0840407a6d365662b954c0f20c75b39a0840400f2a711d63b954c0d1e6ddfd96084040e54b039a63b954c024415d49970840409d54ea4864b954c0d220600894084040a50925dd60b954c02068bbf8910840405e5d5f3560b954c031992a189508404063ec849760b954c0e3fbe252950840401ce49aa75fb954c07c80eecb990840408ee497665fb954c0285481a4990840405287cbe05eb954c06f5633219c084040",-82.89657518,32.06714383)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: I-plan bars + stem, central gable, flat side roofs
    s.walls(-14,8,10,20,0,8.2); s.walls(-6,8,-8,10,0,8.2); s.walls(-6,15,-19,-8,0,8.2)
    s.roof_gable(-5,7,9,19.6,8.2,10.9,axis='v',over=0.35)
    s.box(-14,-6,10,20,8.2,8.55,mat='roof'); s.box(-6,15,-19,-8,8.2,8.55,mat='roof'); s.box(-6,8,-8,8,8.2,8.5,mat='roof')
    s.box(-6.5,8.5,19.6,20.7,7.7,8.25,mat='trim')
    # Stage 2: openings
    F=((-14,20),(8,20))
    for t in (0.36,0.5,0.64): s.win(F,t,1.7,0.5,3.9,'arch')
    for t in (0.36,0.5,0.64): s.win(F,t,1.5,4.7,7.5,'arch')
    for t in (0.1,0.9): s.win(F,t,1.1,1.2,3.6); s.win(F,t,1.1,4.9,7.3)
    for seg in (((-14,20),(-14,10)),((8,20),(8,-19)),((-6,-19),(-6,10)),((15,-8),(15,-19)),((-6,-19),(15,-19))):
        for t in (0.22,0.5,0.78): s.win(seg,t,1.1,1.2,3.7,'arch'); s.win(seg,t,1.1,4.9,7.3)
    # Stage 3: refinement
    s.band(-14,8,10,20,4.15,4.45,mat='trim',off=0.09); s.band(-6,15,-19,-8,4.15,4.45,mat='trim',off=0.09)
    for u in (-5.2,-1.8,1.8,5.2,7.6): s.box(u-0.28,u+0.28,19.95,20.35,4.4,7.7,mat='trim')
    s.box(-13, -9,19.95,20.25,3.9,4.6,mat='trim'); s.box(3,7,19.95,20.25,3.9,4.6,mat='trim')
    s.box(-5.5,7.5,19.95,20.3,7.75,8.15,mat='accent')
    s.chimney(2,-14,8.4,10.2,0.9)
    s.steps(F,0.5,w=4.2,top=0.55,n=3)
    # Stage 5 fix: in-antis portico, three arched entrances, paired pilasters, pediment
    for t in (0.36,0.5,0.64): s.win(F,t,2.05,0.25,4.35,'arch'); s.win(F,t,1.55,0.25,3.7,'door')
    for u in (-5.6,-4.75,-2.35,-1.5,3.5,4.35,6.9,7.65): s.box(u-0.24,u+0.24,19.95,20.42,0.3,7.75,mat='trim')  # paired Corinthian pilasters
    for u in (-5.15,-1.9,3.9,7.25): s.box(u-0.42,u+0.42,19.95,20.45,7.35,7.85,mat='accent')  # capitals
    for u in (-5.9,7.9): s.column(u,20.75,0.55,7.7,0.36)
    s.box(-6.6,8.6,19.7,21.15,7.7,8.25,mat='trim')  # portico entablature
    s.roof_gable(-6.6,8.6,19.7,21.15,8.25,9.9,axis='v',over=0.18,mat='roof',gable='trim')  # pediment triangle, front
    s.box(-6.6,8.6,19.7,21.15,0,0.55,mat='trim')  # portico podium
    for t in (0.36,0.5,0.64): s.win(F,t,1.7,4.6,7.6,'arch')
    s.band(-14,8,10,20,7.7,8.2,mat='trim',off=0.12)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 8.2m/total 11.2m from nomination form, photo proportion and footprint scale; Overture ML height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
