#!/usr/bin/env python3
"""Naaman's Creek School. Evidence: NPS Text Sec.7 + Photos ph01,03,05,07,09,11 viewed (facade ph03, side ph01/09, rear ph11). Two-room stone schoolhouse c.1805 + 1905: pair of one-story gable-front buildings joined at sidewalls under common roof double-gabled at front, pyramidal at rear; dark grey Brandywine granite uncoursed; facades identical proportion/fenestration (center door, two-over-two sash either side), newer (SW) facade recessed about eight feet, its gable extends forward creating open porch on three square wood posts, shingled porch gable with 1905 plaque; older NE gable circular marble datestone. Side walls eight 1/1 sash each (connected rows); rear shed-roofed frame additions German siding; asphalt roof, overhanging verge, exposed rafter ends side/rear; exterior chimney NE roof edge stone below cornice/brick above. MATCH: top candidate name Claymont Stone School score 48.2 dist 4.9m area 278.9; footprint u(33deg) facade -7.8..8.9, front v-12.7, rear main v2.0, rear additions v2..5. Anchor unverified.
Frame u at 33 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="90001715"; NAME="Naaman's Creek School"; GERS="fabe2192-4c9a-49b7-a7be-ce3349decd32"
ANG=33; EAVE=4.3; TOTAL=9.5
WALL=[0.38, 0.37, 0.36, 1]; ROOF=[0.25, 0.25, 0.27, 1]; ACCENT=[0.14, 0.15, 0.16, 1]; TEXTURE="stone"
ANCHOR=(-75.45472942, 39.804793870000005)
FOOTPRINTS=[
 {'gersId': 'fabe2192-4c9a-49b7-a7be-ce3349decd32', 'version': 2, 'outline': [[-75.4548017, 39.8047777], [-75.4548191, 39.8047705], [-75.4547207, 39.8046627], [-75.4545625, 39.804741], [-75.4546555, 39.8048529], [-75.4546698, 39.8048461], [-75.4546885, 39.8048688], [-75.4547856, 39.8048199], [-75.4547784, 39.804808], [-75.4548124, 39.8047911], [-75.4548017, 39.8047777]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000000b00000093ea96781bdd52c06a06a7f402e74340270692c11bdd52c08d2441b802e743401cd4d9241add52c0d167f62fffe643403bdf4f8d17dd52c00b60cac001e7434094dc611319dd52c09ecb796b05e74340a65e5c4f19dd52c015e86e3205e743408257cb9d19dd52c00fc9daf005e7434045ac0f351bdd52c0c2d5a65604e7434057bbdc161bdd52c093c7d3f203e743402df477a51bdd52c0524e0f6503e7434093ea96781bdd52c06a06a7f402e74340",-75.45472942,39.804793870000005)
T,_th=uv_transform(ANG)

def massing(s):
    s.box(-7.8,9.0,-12.9,5.2,0,0.35,mat='trim')
    s.walls(0.0,8.8,-12.7,2.0,0,4.3)  # older NE wing, facade SE v=-12.7
    s.walls(-7.6,0.0,-10.3,2.0,0,4.3)  # 1905 SW wing, facade recessed 2.4m (8 ft)
    s.roof_gable(0.0,8.8,-12.7,2.0,4.3,7.1,axis="v",over=0.45)  # front gable, older
    s.roof_gable(-7.6,0.0,-12.7,2.0,4.3,7.1,axis="v",over=0.45)  # front gable over porch, newer
    s.pyramid(0.6,0.8,8.4,1.7,4.4,7.05,mat='roof')  # pyramidal rear roof merging gables
    s.walls(-2.5,7.4,2.0,5.0,0,3.0,mat='trim')  # rear shed additions, German siding (pale)
    s.roof_shed_v(-2.5,7.4,2.0,5.0,3.6,3.0,over=0.25)
    s.box(-7.6,0.0,-12.7,-10.3,0,0.4,mat='trim')  # porch floor on stone foundation
def openings(s):
    for cx in (4.4,-3.8):  # each facade: center door + window either side
        v=-12.7 if cx>0 else -10.3
        s.win(((cx-0.6,v),(cx+0.6,v)),0.5,1.05,0.35,2.7,"door")
        for u in (cx-2.7,cx+2.7): s.win(((u-0.55,v),(u+0.55,v)),0.5,0.9,1.2,3.1)
        s.win(((cx-0.55,-12.75),(cx+0.55,-12.75)),0.5,1.0,5.0,6.0,"disc")  # datestone / 1905 plaque in gable
    for u0 in (8.8,-7.6):  # side walls: eight 1/1 sash, connected rows
        for i in range(8):
            v=-10.8+i*1.65; s.win(((u0,v-0.5),(u0,v+0.5)),0.5,0.85,1.3,3.4)
    for u in (-0.5,2.5,5.5): s.win(((u-0.5,5.0),(u+0.5,5.0)),0.5,0.8,1.2,2.6)  # rear additions
def refine(s):
    for u in (-7.1,-3.8,-0.5): s.column(u,-12.35,0.4,4.15,0.11)  # three square porch posts
    s.band(0.0,8.8,-12.7,2.0,4.05,4.35,mat='trim',off=0.09); s.band(-7.6,0.0,-10.3,2.0,4.05,4.35,mat='trim',off=0.09)
    s.chimney(8.55,-1.5,3.5,9.5,0.85,mat='wall')  # exterior NE chimney, stone/brick
    s.steps(((3.8,-12.7),(5.0,-12.7)),0.5,w=1.8,top=0.35,n=2)

def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.3/ridge 7.1m one-story high-ceiling school from ph03; NE chimney 9.5 total. Overture height 5.18m between eave/ridge, not used as total.",photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
