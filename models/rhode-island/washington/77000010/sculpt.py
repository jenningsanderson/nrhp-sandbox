#!/usr/bin/env python3
"""Narragansett Baptist Church (77000010), Narragansett, Washington County, RI.
Evidence: 1850-51 Thomas A. Tefft Lombard Romanesque: one-storey gable-roofed frame church approx. 24x44 ft, projecting central steeple at front (south) end approx. 70 ft tall, whitewashed fieldstone foundation.
Evidence: Hexagonal-patterned wood shingles painted white; openings covered by dark-green flush-board panels (c.1938). Four tall arched windows each side, two shorter arched windows on front flanking steeple.
Evidence: Steeple: small arched window each side + arched single-leaf door at first level, paired arched windows front/sides at second, smaller belfry with paired arched openings on four sides over a sloping pent transition, broach spire with four arched dormers. Corbelled sills, eaves brackets, corbel-table gable cornices, chamfered front tower corners (photo 1, facing northwest).
Match: Chosen candidate 0 (0375a530) score 37.8 dist 2.2m area 117.4m2, Overture name 'South Ferry Church': named identity, plan 8.0x13.7m main + 3.3x3.1m south tower matches documented 24x44ft + projecting steeple. Rejected NOAA centre 163m and smaller neighbours.
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 0 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials/refinement (candidate)."""
import sys
from pathlib import Path
REF="77000010"; NAME="Narragansett Baptist Church"; GERS="0375a530-5322-4789-9010-6ce6c68e096c"
ANG=0; EAVE=4.2; TOTAL=21.3
WALL=[0.94, 0.93, 0.9]; ROOF=[0.35, 0.34, 0.33]; ACCENT=[0.13, 0.25, 0.2]; TEXTURE="shingle"
ANCHOR=(-71.4255085125, 41.49265895)
FOOTPRINTS=[
 {'gersId': '0375a530-5322-4789-9010-6ce6c68e096c', 'version': 4, 'outline': [[-71.4254887, 41.4926349], [-71.4254614, 41.4926347], [-71.4254597, 41.4927582], [-71.4255551, 41.4927589], [-71.4255568, 41.4926354], [-71.4255285, 41.4926352], [-71.4255289, 41.4926073], [-71.425489, 41.492607], [-71.4254887, 41.4926349]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000000900000053d4f4343bdb51c0222f10a90ebf444077ad73c23adb51c0f9af62a70ebf4440065152bb3adb51c0fcea60b312bf44405849754b3cdb51c00e2840b912bf4440c9a596523cdb51c00aed41ad0ebf444005c1e3db3bdb51c0e16d94ab0ebf44402f4091dd3bdb51c0aca289c10dbf4440b2f336363bdb51c0ed6305bf0dbf444053d4f4343bdb51c0222f10a90ebf4440",-71.4255085125,41.49265895)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # stage-1 footprint lock + massing
    s.walls(-4.0,4.05,-2.65,11.0,0,4.2); s.roof_gable(-4.0,4.05,-2.65,11.0,4.2,7.4,axis="v")
    s.walls(-1.7,1.65,-5.7,-2.65,0,11.0)
    s.box(-1.9,1.85,-5.9,-2.45,10.65,11.05,mat="roof")
    s.walls(-1.35,1.3,-5.35,-3.0,11.05,14.6)
    s.pyramid(-0.02,-4.18,1.6,1.4,14.6,21.3)
    # stage-2 identity/openings
    for y in (0.0,3.0,6.0,9.0):
        s.win(((4.05,y-1),(4.05,y+1)),0.5,0.95,1.2,3.7,"arch")
        s.win(((-4.0,y+1),(-4.0,y-1)),0.5,0.95,1.2,3.7,"arch")
    for x in (-2.85,2.9): s.win(((x-0.7,-2.65),(x+0.7,-2.65)),0.5,0.75,1.5,3.6,"arch")
    s.win(((-0.7,-5.7),(0.7,-5.7)),0.5,1.05,0.15,2.9,"door")
    for x in (-1.7,1.65): s.win(((x,-5.0),(x,-3.4)),0.5,0.6,2.2,3.8,"arch")
    for x in (-0.55,0.5): s.win(((x-0.45,-5.7),(x+0.45,-5.7)),0.5,0.55,7.6,10.2,"arch")
    for x in (-1.7,1.65):
        for y in (-4.75,-3.65): s.win(((x,y-0.45),(x,y+0.45)),0.5,0.55,7.6,10.2,"arch")
    for x in (-0.55,0.5):
        s.win(((x-0.4,-5.35),(x+0.4,-5.35)),0.5,0.5,11.7,14.0,"arch")
        s.win(((x-0.4,-3.0),(x+0.4,-3.0)),0.5,0.5,11.7,14.0,"arch")
    for x in (-1.35,1.3):
        for y in (-4.7,-3.7): s.win(((x,y-0.4),(x,y+0.4)),0.5,0.5,11.7,14.0,"arch")
    # stage-3 materials/refinement
    s.band(-4.0,4.05,-2.65,11.0,0,0.6,mat="roof",off=0.09); s.band(-1.7,1.65,-5.7,-2.65,0,0.6,mat="roof",off=0.09)
    s.band(-1.7,1.65,-5.7,-2.65,6.7,7.05,mat="trim",off=0.1); s.band(-1.35,1.3,-5.35,-3.0,14.15,14.55,mat="trim",off=0.1)
    s.brackets(((4.05,-2.4),(4.05,10.8)),4.2,n=12); s.brackets(((-4.0,10.8),(-4.0,-2.4)),4.2,n=12)
    for x in (-1.78,1.62): s.box(x,x+0.28,-5.78,-5.5,0,6.7,mat="trim")
    s.box(-0.42,0.38,-5.75,-5.25,15.4,16.7,mat="wall"); s.win(((-0.4,-5.75),(0.4,-5.75)),0.5,0.45,15.7,16.55,"arch")
    s.box(-0.42,0.38,-3.1,-2.6,15.4,16.7,mat="wall"); s.win(((-0.4,-2.6),(0.4,-2.6)),0.5,0.45,15.7,16.55,"arch")
    s.steps(((-0.7,-5.7),(0.7,-5.7)),0.5,w=1.7,top=0.45,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 4.2m/total 21.3m from documented storeys/form and nomination photos; Overture height 2.646019220352173.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
