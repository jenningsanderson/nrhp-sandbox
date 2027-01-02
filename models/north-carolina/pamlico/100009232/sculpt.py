#!/usr/bin/env python3
"""Holt's Chapel School (100009232), 136 Janiero Rd., Oriental.
Evidence: NPS cache-shared files are 2.0K PNG placeholders, not digitized PDFs. Substitute NC HPO nomination PM0460 Section 7 read in full via web (photos captioned facade facing west / rear, not viewed as images): 1922 one-story three-teacher Rosenwald school, weatherboard, main block three classrooms side-by-side under hipped roof, front-gabled industrial classroom projecting from center of east facade flanked by two smaller cloakroom projections, two inset front porches sheltered by hip overhang with wooden stairs to double-leaf paneled doors, brick-pier open foundation, three brick flues through new standing-seam metal roof, overhanging eaves with rafter tails, seventeen 2/2 double-hung sash spanning entire rear (west) elevation, facade 3 windows industrial + 1 per cloakroom, side elevations windowless. White paint from secondary account; footprint partitions main/projections approximated from outline steps.
MATCH: score 90.0 point-in-footprint, dist 0.0m, area 291.4m2, sole candidate (no margin rival). Identity strong, not identity_held. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 13.2m at 2.5deg, v depth 27.5m.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="100009232"; NAME="Holt's Chapel School"; GERS="7ea80d70-8dea-4a47-ac56-6acf853b6e0a"
ANG=2.5; EAVE=3.7; TOTAL=6.4; W=13.2; D=27.5
WALL=[0.92, 0.9, 0.84, 1]; ROOF=[0.55, 0.58, 0.6, 1]; ACCENT=[0.2, 0.24, 0.28, 1]; TEXTURE="wood"
ANCHOR=(-76.75276107500001,35.03676046666667)
FOOTPRINTS=[
 {'gersId': '7ea80d70-8dea-4a47-ac56-6acf853b6e0a', 'version': 1, 'outline': [[-76.7527728, 35.0368432], [-76.7527748, 35.0368795], [-76.7528602, 35.0368765], [-76.752847, 35.0366298], [-76.7527456, 35.0366334], [-76.7527481, 35.0366793], [-76.7527283, 35.03668], [-76.7527305, 35.0367216], [-76.7527157, 35.0367222], [-76.7527203, 35.0368084], [-76.7527438, 35.0368076], [-76.7527458, 35.0368441], [-76.7527728, 35.0368432]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000d0000006054f76d2d3053c03d8a2947b784414030d05a762d3053c04832ab77b8844140715d8cdc2e3053c0d7be805eb884414012f92ea52e3053c08e870849b08441404e8de1fb2c3053c07c783b67b084414013e85d062d3053c058f844e8b184414084d151b32c3053c0693524eeb1844140e90c8cbc2c3053c045871b4bb3844140e3ab787e2c3053c0c2042450b384414042e2c3912c3053c0ea1b3d23b684414013d154f42c3053c0441f871cb6844140e34cb8fc2c3053c07946b64eb78441406054f76d2d3053c03d8a2947b7844140",-76.75276107500001,35.03676046666667)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
def massing(s):
    # main block west, industrial projection east-center, cloakrooms east flanks (footprint steps)
    s.walls(-9.0,1.4,-13.8,13.0,0.55,EAVE)
    s.roof_hip(-9.0,1.4,-13.8,13.0,EAVE,TOTAL,6.0,over=0.55)
    s.walls(1.4,4.1,-4.3,5.3,0.55,EAVE); s.roof_gable(1.4,4.1,-4.3,5.3,EAVE,5.5,axis='u',over=0.35)
    s.walls(1.4,3.0,-9.0,-4.3,0.55,3.35); s.roof_shed_u(1.4,3.0,-9.0,-4.3,3.7,3.35,over=0.3)
    s.walls(1.4,3.0,5.3,9.2,0.55,3.35); s.roof_shed_u(1.4,3.0,5.3,9.2,3.7,3.35,over=0.3)
    s.box(1.4,3.4,-13.8,-9.0,3.3,3.55,mat='roof'); s.box(1.4,3.4,9.2,13.0,3.3,3.55,mat='roof')  # inset porch roofs under hip overhang
def openings(s):
    Ww=((-9.0,13.0),(-9.0,-13.8))
    for i in range(17):  # documented seventeen west sash
        s.win(Ww,(i+0.5)/17,0.95,1.05,3.25)
    Ef=((4.1,-4.3),(4.1,5.3))
    for i in range(3): s.win(Ef,(i+0.5)/3,1.05,1.05,3.25)
    s.win(((3.0,-9.0),(3.0,-4.3)),0.5,1.0,1.15,3.0)
    s.win(((3.0,5.3),(3.0,9.2)),0.5,1.0,1.15,3.0)
    # double-leaf porch doors on east wall of main block, flanking industrial room
    s.win(((1.4,-11.5),(1.4,-9.5)),0.5,1.7,0.55,2.85,'door')
    s.win(((1.4,9.7),(1.4,11.7)),0.5,1.7,0.55,2.85,'door')
def refine(s):
    for v in range(-13,14,4):  # open brick piers
        s.box(-8.9,-8.3,v-0.3,v+0.3,0,0.55,mat='trim'); s.box(0.7,1.3,v-0.3,v+0.3,0,0.55,mat='trim')
    for v in (-7.5,0.5,8.0): s.chimney(-3.8,v,5.2,7.0,0.75)  # three brick flues
    s.band(-9.0,1.4,-13.8,13.0,3.45,3.7,mat='trim',off=0.09)  # eave/rafter-tail band
    s.steps(((1.6,-11.5),(3.4,-11.5)),0.5,w=2.0,top=0.55,n=3)
    s.steps(((1.6,11.7),(3.4,11.7)),0.5,w=2.0,top=0.55,n=3)
def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 3.7m, hip ridge 6.4m inferred one-story + hipped roof on brick piers; no Overture height.',photo_credit="NRHP nomination substitute text (see README); NPS PDFs placeholder/not digitized except where noted")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
