#!/usr/bin/env python3
"""Mineral Bluff Depot (07000089), 150 Railroad Ave., Mineral Bluff.
Evidence: 1887 one-story rectangular brick passenger/freight depot, side-gable metal roof, wood knee braces, round-arched window/door openings, brick pilasters between bays and at corners; passenger entrance faces Railroad Ave (south), freight entrance/platform face rail line (north); original windows/doors lost. Photos 1-2 viewed (south/east, south facade with three large openings, gable end with two arched windows). Floor plan 55x25 ft in nomination; footprint 17.6x11.1 m is wider, likely including platform/canopy zone - flagged.
MATCH: score 36.6 (>=34), dist 3.4 m, margin 19.6 over church 277 m away; rectangular depot footprint at Railroad Ave. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 48deg. No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="07000089"; NAME='Mineral Bluff Depot'; GERS="99aca1cd-6ea3-430b-bf1c-b50bfd6353f6"
ANG=48; EAVE=3.6; TOTAL=6.2
WALL=[0.42, 0.2, 0.14, 1]; ROOF=[0.62, 0.64, 0.66, 1]; ACCENT=[0.25, 0.2, 0.16, 1]; TEXTURE="brick"
ANCHOR=(-84.27963465,34.91309385)
FOOTPRINTS=[
 {'gersId': '99aca1cd-6ea3-430b-bf1c-b50bfd6353f6', 'version': 4, 'outline': [[-84.279525, 34.9131199], [-84.2796157, 34.9131862], [-84.2797443, 34.9130678], [-84.2796536, 34.9130015], [-84.279525, 34.9131199]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000865ad3bce31155c0d4e9e51ce1744140aebc3f39e51155c04a141049e374414084efa254e71155c0ed03da67df7441405b8d36d8e51155c077d9af3bdd744140865ad3bce31155c0d4e9e51ce1744140",-84.27963465,34.91309385)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    # Stage 5 fix (j-ga10): nomination 55x25 ft (16.8x7.6 m) governs over wide ML footprint incl. platform zone
    s.walls(-8.4,8.4,-3.8,3.8,0,3.6); s.roof_gable(-8.4,8.4,-3.8,3.8,3.6,6.2,axis='u',over=0.7)
    # Openings/features: exactly three large south arches (Photo 2)
    F=((-8.4,-3.8),(8.4,-3.8)); Bk=((8.4,3.8),(-8.4,3.8)); Lf=((-8.4,3.8),(-8.4,-3.8)); Rt=((8.4,-3.8),(8.4,3.8))
    for t in (0.18,0.5,0.82): s.win(F,t,2.6,0.15,3.0,'arch')
    for t in (0.25,0.75): s.win(Bk,t,2.8,0.15,3.0,'arch')
    s.win(Bk,0.5,1.1,0.15,2.8,'arch')
    for seg in (Lf,Rt):
        for t in (0.32,0.68): s.win(seg,t,0.85,1.0,2.9,'arch')
    # Materials/refinement
    for u in (-8.4,-4.2,0,4.2,8.4):
        s.box(u-0.28,u+0.28,-4.05,-3.75,0,3.6,mat='wall'); s.box(u-0.28,u+0.28,3.75,4.05,0,3.6,mat='wall')
    s.brackets(F,3.55,n=9); s.brackets(Bk,3.55,n=9)
    s.box(-8.4,8.4,3.8,5.5,0,0.45,mat='trim')  # freight platform, north (outside depot walls)
    s.band(-8.4,8.4,-3.8,3.8,3.25,3.6,mat='trim',off=0.06)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.6m/total 6.2m from nomination form, photo proportion and footprint scale; Overture ML height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
