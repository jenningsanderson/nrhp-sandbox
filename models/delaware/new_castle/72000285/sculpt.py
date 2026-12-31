#!/usr/bin/env python3
"""New Castle County Court House (72000285).
Evidence: NPS Text Sec.7 + Photos south front p.1, west p.2. 2.5-storey Georgian brick, three sections: central five-bay block 1730-31 projecting, four-bay east wing 1765/1802, five-bay west wing 1845; deck-on-gable roof, eight-sided cupola with dome, open arcade, spire+weathervane, roof balustrade, Juliette balcony centre, corbeled belt course, Doric frontispieces. MATCH: top candidate New Castle Court House Museum, score 139, point-in-footprint, area 381.5m2. Footprint (u=NW, v=NE rear, front SW v=-8.1): main u-5.8..7.2,v-8.1..4.8; east wing u-17.9..-5.8,v-8.1..1.8; west wing u7.2..16.6,v-8.1..1.5. Anchor unverified.
Frame u at 134.2 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="72000285"; NAME="New Castle County Court House"; GERS="1c072e48-9dc2-43f4-a059-0b627a6b6062"
ANG=134.2; EAVE=8.2; TOTAL=15.8
WALL=[0.54, 0.32, 0.26, 1]; ROOF=[0.38, 0.34, 0.3, 1]; ACCENT=[0.16, 0.18, 0.2, 1]; TEXTURE="brick"
ANCHOR=(-75.563629375, 39.6598156625)
FOOTPRINTS=[{'gersId': '1c072e48-9dc2-43f4-a059-0b627a6b6062', 'version': 2, 'outline': [[-75.5636957, 39.6599738], [-75.5637764, 39.6599138], [-75.5636998, 39.6598527], [-75.563728, 39.6598318], [-75.5636225, 39.6597477], [-75.5635974, 39.6597664], [-75.5634995, 39.6596884], [-75.5634157, 39.6597507], [-75.5636957, 39.6599738]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb('010300000001000000090000005519219713e452c0c29b7f057ad443406c109ce914e452c0ec962e0e78d44340c07053a813e452c0b256a30d76d44340baf59a1e14e452c02fee505e75d443408b321b6412e452c03c8ed59c72d443401547d4fa11e452c0f57fb33973d44340fef3346010e452c079c663ab70d443406363b9000fe452c0ad0100b672d443405519219713e452c0c29b7f057ad44340',-75.563629375,39.6598156625)
T,_th=uv_transform(ANG)

def massing(s):
    s.box(-18.1,16.8,-9.6,-7.9,0,0.35,mat='trim'); s.box(-18.1,16.8,-8.3,2,0,0.3,mat='trim'); s.box(-6,7.4,1.6,5,0,0.3,mat='trim')  # terrace/plinth
    s.walls(-5.8,7.2,-8.1,4.8,0,8.2)  # central five-bay block
    s.roof_gable(-5.8,7.2,-8.1,4.8,8.2,11.1,axis='u',over=0.4)
    s.box(-4.2,5.6,-3.6,1.4,10.9,11.25,mat='roof')  # roof deck
    s.walls(-17.9,-5.8,-8.1,1.8,0,6.8)  # east wing, four bay
    s.roof_gable(-17.9,-5.8,-8.1,1.8,6.8,9.4,axis='u',over=0.4)
    s.walls(7.2,16.6,-8.1,1.5,0,6.6)  # west wing 1845, five bay, shallow gable
    s.roof_gable(7.2,16.6,-8.1,1.5,6.6,8.7,axis='u',over=0.4)

def openings(s):
    for u in (-4.2,-1.8,3.2,5.6): s.win(((u-1,-8.1),(u+1,-8.1)),0.5,1.05,1.0,3.9); s.win(((u-1,-8.1),(u+1,-8.1)),0.5,1.05,4.7,7.4)
    s.win(((-0.4,-8.1),(1.8,-8.1)),0.5,1.5,0.15,3.6,'door'); s.win(((-0.4,-8.1),(1.8,-8.1)),0.5,1.1,4.7,7.4,'door')  # centre + balcony door
    for u in (-16,-13.2,-10.4): s.win(((u-1,-8.1),(u+1,-8.1)),0.5,0.95,1.0,3.5); s.win(((u-1,-8.1),(u+1,-8.1)),0.5,0.95,4.2,6.3)
    s.win(((-8.6,-8.1),(-6.8,-8.1)),0.5,1.15,0.15,3.3,'door'); s.win(((-8.6,-8.1),(-6.8,-8.1)),0.5,0.95,4.2,6.3)
    for u in (8.6,10.6,13.4,15.4): s.win(((u-0.8,-8.1),(u+0.8,-8.1)),0.5,0.9,1.0,3.4); s.win(((u-0.8,-8.1),(u+0.8,-8.1)),0.5,0.9,4.1,6.1)
    s.win(((11.2,-8.1),(12.6,-8.1)),0.5,1.15,0.15,3.2,'arch'); s.win(((11.2,-8.1),(12.6,-8.1)),0.5,0.9,4.1,6.1)
    for u in (-14,-9,10,14): s.win(((u+1,1.8),(u-1,1.8)),0.5,0.9,4.2,6.2)
    s.win(((7.2,-4),(7.2,1)),0.5,0.9,1.2,3.6); s.win(((-5.8,1),(-5.8,-4)),0.5,0.9,1.2,3.6)

def refine(s):
    s.cyl(0.7,-1.1,1.65,11.25,13.1,mat='trim',seg=8)  # eight-sided cupola
    s.cone(0.7,-1.1,1.95,13.1,14.5,mat='roof',seg=8)
    s.cyl(0.7,-1.1,0.09,14.5,15.9,mat='accent',seg=6)  # spire/weathervane
    s.rail(((-4,-3.5),(5.4,-3.5)),11.25,12.05,n=13); s.rail(((-4,1.3),(5.4,1.3)),11.25,12.05,n=13)  # deck balustrade
    s.box(-0.6,2.0,-8.9,-8.05,4.55,4.75,mat='trim'); s.rail(((-0.5,-8.85),(1.9,-8.85)),4.75,5.5,n=7)  # Juliette balcony
    s.band(-5.8,7.2,-8.1,4.8,4.15,4.35,mat='trim',off=0.1); s.band(-5.8,7.2,-8.1,4.8,7.9,8.2,mat='trim',off=0.12)
    s.chimney(-17,-3.1,7.8,9.9,w=0.95); s.chimney(-6.6,-3.1,7.8,9.9,w=0.95); s.chimney(8,-3.3,7.2,9.2,w=0.9); s.chimney(15.8,-3.3,7.2,9.2,w=0.9)
    s.steps(((-0.4,-8.1),(1.8,-8.1)),0.5,w=2.2,top=0.45,n=3)


def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s

SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Main eave 8.2/deck 11.25m, cupola dome 14.5m, spire 15.9m from Sec.7 + Photo p.1 proportions; Overture height 7.20m below eave, not total.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
