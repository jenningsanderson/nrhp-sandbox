#!/usr/bin/env python3
"""Windsor. Evidence: NPS Text Sec.7 + Photo ph01 viewed (front, looking SW). c.1760 five-bay two-story brick dwelling 45x19 ft center-passage, interior brick chimneys at each gable end, gable roof composition shingle, front (east) symmetrically fenestrated central door, Flemish bond with two-course belt course and water table, hipped-roof frame porch late-19th c. shelters front entry and two windows, secondary facades English/common bond. Two-story gable-roofed frame wing abuts rear. MATCH: top candidate exact name Windsor score 58.7 dist 6.3m area 220.4; footprint u(52deg) main+porch v-9.8..-2.5, rear excess north/west merged - wing fitted inside, excess unmodelled. Anchor unverified.
Frame u at 52 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="92001131"; NAME="Windsor"; GERS="183e33aa-a4a3-4372-b6be-ec902ded187b"
ANG=52; EAVE=6.3; TOTAL=9.3
WALL=[0.55, 0.33, 0.26, 1]; ROOF=[0.42, 0.4, 0.38, 1]; ACCENT=[0.14, 0.15, 0.14, 1]; TEXTURE="brick"
ANCHOR=(-75.61421924, 39.54670967)
FOOTPRINTS=[
 {'gersId': '183e33aa-a4a3-4372-b6be-ec902ded187b', 'version': 2, 'outline': [[-75.6141679, 39.5467243], [-75.6142725, 39.5467843], [-75.614302, 39.5467636], [-75.6142774, 39.5467445], [-75.6143395, 39.5466933], [-75.6142452, 39.5466348], [-75.6142242, 39.546654], [-75.6141652, 39.5466209], [-75.6140659, 39.5467181], [-75.6141326, 39.5467589], [-75.6141679, 39.5467243]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000000b0000003130e1864ee752c0d936d60ffbc5434042959a3d50e752c0ae3b2707fdc5434083f755b950e752c055528259fcc5434001eb275250e752c04a6249b9fbc5434006499f5651e752c09e38ca0bfac54340666e19cb4fe752c0816d0e21f8c543405ada04734fe752c0211d1ec2f8c54340d8158e7b4ee752c0b16774acf7c54340af850fdb4ce752c0cdd0d3dbfac54340141ad2f24de752c002261532fcc543403130e1864ee752c0d936d60ffbc54340",-75.61421924,39.54670967)
T,_th=uv_transform(ANG)

def massing(s):
    s.box(-5.1,9.0,-10.0,-2.3,0,0.4,mat='trim'); s.box(-1.0,3.9,-2.7,4.7,0,0.35,mat='trim')  # stage5 slab under shrunk wing
    s.walls(-4.9,8.8,-8.3,-2.5,0,6.3)  # main block 13.7x5.8m = 45x19 ft, facade SE v=-8.3
    s.roof_gable(-4.9,8.8,-8.3,-2.5,6.3,8.8,axis="u",over=0.4)
    s.walls(-0.8,3.7,-2.5,4.5,0,5.4,mat='trim')  # stage5: rear frame wing shrunk from oversize 8x9m near-square to 4.5x7.0m, east wall on footprint step u=3.7, lower than main; W/N merged excess (barn/sheds) left unmodelled
    s.roof_gable(-0.8,3.7,-2.5,4.5,5.4,6.9,axis="v",over=0.35)
    s.box(-0.9,4.8,-9.8,-8.3,0,0.35,mat='trim')  # porch deck, footprint front strip
def openings(s):
    for u in (-3.45,-0.75,4.65,7.35):  # facade windows, both floors, shutters in photo
        s.win(((u-0.55,-8.3),(u+0.55,-8.3)),0.5,0.9,1.1,3.0); s.win(((u-0.55,-8.3),(u+0.55,-8.3)),0.5,0.9,4.0,5.8)
    s.win(((1.35,-8.3),(2.55,-8.3)),0.5,1.1,0.35,2.7,"door"); s.win(((1.4,-8.3),(2.5,-8.3)),0.5,0.9,4.0,5.8)
    for u0 in (-4.9,8.8):  # gable ends: one window/floor + garret (ph01 SE end)
        s.win(((u0,-6.0),(u0,-4.8)),0.5,0.85,1.1,2.9); s.win(((u0,-6.0),(u0,-4.8)),0.5,0.85,4.0,5.7); s.win(((u0,-5.8),(u0,-5.0)),0.5,0.6,6.7,7.6)
    for v in (0.5,3.0):  # rear wing sides (stage5 shrunk wing)
        for u0 in (-0.8,3.7):
            s.win(((u0,v-0.55),(u0,v+0.55)),0.5,0.85,1.1,2.8); s.win(((u0,v-0.55),(u0,v+0.55)),0.5,0.85,3.8,5.3)
    s.win(((0.9,4.5),(2.0,4.5)),0.5,0.9,0.35,2.5,"door")  # stage5 rear door centred on shrunk wing
def refine(s):
    s.roof_hip(-0.9,4.8,-9.8,-8.3,3.3,4.0,inset=0.9,over=0.2)  # hipped porch roof
    for u in (-0.6,1.1,2.8,4.5): s.column(u,-9.5,0.35,3.3,0.09)  # stage5 four porch posts (ph01 arcade)
    s.box(-0.9,4.8,-9.68,-9.32,2.92,3.28,mat='trim')  # stage5 porch arcade beam/spandrel band
    for u in (-0.6,1.1,2.8,4.5):
        for du in (-0.55,0.35): s.box(u+du,u+du+0.2,-9.62,-9.38,2.45,2.95,mat='trim')  # arch brackets at posts
    for u in (-3.45,-0.75,4.65,7.35):  # stage5 facade shutters (ph01)
        for du in (-0.95,0.58): s.box(u+du,u+du+0.4,-8.42,-8.3,1.1,3.0,mat='accent'); s.box(u+du,u+du+0.4,-8.42,-8.3,4.0,5.8,mat='accent')
    s.band(-4.9,8.8,-8.3,-2.5,3.35,3.6,mat='trim',off=0.08)  # two-course belt course
    s.band(-4.9,8.8,-8.3,-2.5,0.35,0.65,mat='trim',off=0.1)  # water table
    s.chimney(-4.4,-5.4,6.3,9.3,1.0,mat='wall'); s.chimney(8.3,-5.4,6.3,9.3,1.0,mat='wall')
    for u in (-4.4,8.3): s.box(u-0.58,u+0.58,-5.98,-4.82,8.82,9.02,mat='wall')  # stage5 chimney corbel below cap (was flattened)
    s.steps(((1.35,-9.8),(2.55,-9.8)),0.5,w=1.8,top=0.35,n=2)

def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.3/ridge 8.8m two-story brick from ph01, chimneys 9.3. Overture height 4.85m below eave, not used.",photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
