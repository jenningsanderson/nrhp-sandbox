#!/usr/bin/env python3
"""Postles House (1007 N. Broom St., Wilmington).
Evidence: "three-story ... Tudor Gothic elements"; "facade and main block are of random-coursed ashler with granite trim"; "Two-story polygonal bays emerge on either side of the entrance" topped with battlements, "steep parapeted gables rise above them"; Tudor-arched double doorway, flattened-arch window above and in third-story dormer; "Double chimneys are symmetrically placed at either end of the front section"; "roof is of slate"; rear wing pebble stucco/wood, 12-over-12. Photos 1-3,5-6 viewed: symmetrical stone facade, twin steep gables, arched entry. Adjacent carriage house (2nd contributing building) NOT in matched footprint, not modelled.
MATCH: Top candidate accepted: exact name, score 52.3, dist 12.7 m; nearer unnamed candidate (4.8 m, score 35.2) rejected on exact-name evidence. T-plan footprint (front block + rear wing) matches text.
Form: T-plan: stone front block with polygonal battlemented bays, steep front gables, central Tudor entry/dormer, slate roofs, stucco rear wing, paired end chimneys. Uncertainties: Rear-wing openings irregular per text, approximated; bay polygon simplified; carriage house excluded.
Frame u at 62.3 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="82001028"; NAME='Postles House'; GERS="4f22f829-49fa-4ccd-bf43-717ca1101b81"
ANG=62.3; EAVE=9.5; TOTAL=13.2
WALL=[0.52, 0.47, 0.42, 1]; ROOF=[0.3, 0.32, 0.36, 1]; ACCENT=[0.2, 0.23, 0.28, 1]; TEXTURE="ashlar"
ANCHOR=(-75.56207344166667, 39.75236854166666)
FOOTPRINTS=[
 {'gersId': '4f22f829-49fa-4ccd-bf43-717ca1101b81', 'version': 2, 'outline': [[-75.5620037, 39.7522862], [-75.5619338, 39.7523894], [-75.56204, 39.7524336], [-75.5620547, 39.7524161], [-75.5620856, 39.7524295], [-75.5620987, 39.752412], [-75.5621859, 39.752443], [-75.5622234, 39.7523821], [-75.5621001, 39.7523368], [-75.5621108, 39.7523192], [-75.562025, 39.7522832], [-75.5620196, 39.7522914], [-75.5620037, 39.7522862]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000000d000000c9ee5ddef7e352c0b61d09ea4ae0434017612fb9f6e352c0b46dbd4b4ee04340cec29e76f8e352c0ae3484be4fe043400ac446b4f8e352c0ef3db72b4fe043405d63e135f9e352c0d7851f9c4fe04340f267d36cf9e352c0198f52094fe043406eb191dafae352c0548d5e0d50e04340f002db77fbe352c043cc800e4ee0434003a5b272f9e352c0e5c97f924ce043409eae939ff9e352c09213dcfe4be0434034a2b437f8e352c045aaded04ae04340816d0e21f8e352c0f107a8154be04340c9ee5ddef7e352c0b61d09ea4ae04340",-75.56207344166667,39.75236854166666)
T,_th=uv_transform(ANG)
def bx(s,u0,u1,v0,v1,h0,h1,mat='trim'):
    s.prism([(u0,v0),(u1,v0),(u1,v1),(u0,v1)],h0,h1,mat=mat,cap=mat)

def massing(s):
    s.walls(-6.4,7.7,-9.5,0.8,0,9.5)  # stone main/front block
    s.roof_gable(-6.4,7.7,-9.5,0.8,9.5,12.6,axis="u",over=0.3)
    s.walls(-4.6,2.8,0.4,12.3,0,8.0,mat='trim')  # pebble-stucco rear wing (pale)
    s.roof_gable(-4.6,2.8,0.4,12.3,8.0,10.8,axis="v",over=0.3)
    for cu in (-4.3,5.4):  # two-story polygonal bays flanking entry
        s.prism([(cu-1.9,-9.5),(cu-1.4,-10.9),(cu+1.4,-10.9),(cu+1.9,-9.5)],0,7.0,mat='wall')
        bx(s,cu-2.0,cu+2.0,-11.0,-9.4,7.0,7.45,mat='trim')  # battlement cap slab
def openings(s):
    front=((-6.4,-9.5),(7.7,-9.5))
    s.win(((-0.9,-9.5),(2.2,-9.5)),0.5,2.1,0.15,3.2,"arch")  # Tudor double doorway
    s.win(front,0.5,1.4,4.2,6.4,"arch")
    for cu in (-4.3,5.4):
        for z in (1.2,4.4):
            s.win(((cu-1.4,-10.9),(cu+1.4,-10.9)),0.5,1.9,z,z+2.0)
            s.win(((cu-1.9,-9.5),(cu-1.4,-10.9)),0.5,0.8,z,z+2.0)
            s.win(((cu+1.4,-10.9),(cu+1.9,-9.5)),0.5,0.8,z,z+2.0)
        s.win(((cu-1.2,-9.5),(cu+1.2,-9.5)),0.5,1.3,7.8,9.8)  # attic window in gable
    for u in (-5.5,0.6,6.6):
        s.win(((u-1.0,0.8),(u+1.0,0.8)),0.5,1.1,1.4,3.6); s.win(((u-1.0,0.8),(u+1.0,0.8)),0.5,1.1,4.6,6.8)
    for v in (3.5,7.0,10.5):  # rear wing 12-over-12, irregular
        s.win(((-4.6,v-1),(-4.6,v+1)),0.5,1.1,1.3,3.4); s.win(((2.8,v-1),(2.8,v+1)),0.5,1.1,4.4,6.5)
    s.win(((-4.6,12.3),(2.8,12.3)),0.5,1.2,1.3,3.4); s.win(((-4.6,12.3),(2.8,12.3)),0.72,1.1,0.15,2.5,"door")
def refine(s):
    for cu in (-4.3,5.4):  # steep parapeted front gables above bays + merlons
        s.dormer(cu,-9.6,'S',7.4,w=3.0,h=3.4,depth=2.6)
        for du in (-1.6,-0.55,0.55,1.6): bx(s,cu+du-0.32,cu+du+0.32,-11.05,-10.75,7.45,7.95,mat='trim')
    s.dormer(0.65,-9.6,'S',9.3,w=2.6,h=2.2,depth=2.2)  # central third-story dormer
    for u in (-6.0,7.3):  # double chimneys at either end of front section
        s.chimney(u,-6.2,9.0,13.2,w=0.95); s.chimney(u,-2.6,9.0,13.2,w=0.95)
    s.chimney(-0.9,9.0,8.0,11.6,w=0.9)
    s.band(-6.4,7.7,-9.5,0.8,6.9,7.2,mat='trim',off=0.09)
    s.steps(((-0.9,-9.5),(2.2,-9.5)),0.5,w=2.6,top=0.6,n=3)

def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Three stories: main eave 9.5 m, steep gable/dormer tops 13.2 m; Overture height 6.27 m below eave, not used.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
