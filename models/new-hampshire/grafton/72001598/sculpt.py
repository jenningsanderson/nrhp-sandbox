#!/usr/bin/env python3
"""Canaan Meetinghouse (72001598), Canaan St., Canaan.
Evidence: 1793-94 Federal meeting house 42x52 ft, posts 23 ft, originally porch each end 12 ft square, three entrances, 40-light windows; 1829 western porch stacked on eastern forming tower entrance with federal bell cupola, 1832 bell, 1894 clock. Photo viewed: white clapboard, 2 rows of tall multi-pane windows on long S side, square clock tower at E end with railed belfry and domed cupola, entrance porch below tower.
MATCH: Confident by name despite NRHP point offset: 301b989e score 48.8, 65.1 m, 282.3 m2, OSM name 'Canaan Meeting House' (name-sim 0.95); rejected 2a405321 'Canaan Historical Museum'. Point error, not wrong building.
Anchor = footprint ring vertex-mean (-72.04300573333333, 43.6653028), never NRHP point [-72.04306716699995, 43.664634611000054].
Frame: u at 18 deg from east. No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="72001598"; NAME="Canaan Meetinghouse"; GERS="301b989e-bc51-4f8e-8956-4397987490d1"
ANG=18; EAVE=7.0; TOTAL=17.0
WALL=[0.94, 0.93, 0.9, 1]; ROOF=[0.34, 0.33, 0.32, 1]; ACCENT=[0.2, 0.2, 0.2, 1]; TEXTURE="clapboard"
ANCHOR=(-72.04300573333333, 43.6653028)
FOOTPRINTS=[
 {'gersId': '301b989e-bc51-4f8e-8956-4397987490d1', 'version': 2, 'outline': [[-72.0429063, 43.665344], [-72.0429234, 43.6653829], [-72.0431338, 43.6653347], [-72.043124, 43.6653122], [-72.0431814, 43.665299], [-72.0431525, 43.6652331], [-72.0430969, 43.6652459], [-72.0430872, 43.6652237], [-72.0428691, 43.6652738], [-72.0428852, 43.6653107], [-72.0428469, 43.6653195], [-72.0428621, 43.6653541], [-72.0429063, 43.665344]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000d000000b6d210fabe0252c07f4b00fe29d54540eccec941bf0252c0a86851442bd545408b1645b4c20252c06eb2fcaf29d545400e6b2a8bc20252c09e503ef328d54540e932eb7bc30252c0df87838428d54540670fb402c30252c0bd5bb45b26d54540c6038019c20252c0282614c726d5454014b8d0f0c10252c01603da0c26d5454093a0095ebe0252c05df11eb127d54540e0de90a1be0252c0e516a9e628d545400a8fec00be0252c00ff27a3029d54540396fad40be0252c038e1b9522ad54540b6d210fabe0252c07f4b00fe29d54540",-72.04300573333333,43.6653028)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-8.9,9.5,-6.4,6.5,0,7.0)  # main block, tower east +u, long S side -v
    s.roof_gable(-8.9,9.5,-6.4,6.5,7.0,10.8,axis='u',over=0.4)
    s.walls(-13.6,-8.9,-3.7,4.0,0,4.2)  # west porch (in outline)
    s.roof_gable(-13.6,-8.9,-3.7,4.0,4.2,6.2,axis='u',over=0.3)
    s.walls(8.6,12.8,-2.3,2.3,0,13.0)  # square clock tower, east end
    s.box(8.35,13.05,-2.55,2.55,13.0,13.35,mat='trim')  # belfry deck
    for du in (-1.7,1.7):
        for dv in (-1.7,1.7): s.column(10.7+du,dv,13.35,15.2,0.14)
    s.cone(10.7,0,2.55,15.2,17.0,seg=10)  # domed cupola (faceted)
    s.box(10.62,10.78,-0.08,0.08,17.0,17.7,mat='accent')

    S=((-8.9,-6.4),(9.5,-6.4)); N=((9.5,6.5),(-8.9,6.5)); W=((-8.9,6.5),(-8.9,-6.4))
    for u in (-7.0,-4.2,-1.4,1.4,4.2,7.0):
        s.win(S,(u+8.9)/18.4,1.25,1.1,3.5); s.win(S,(u+8.9)/18.4,1.25,4.3,6.6)
        s.win(N,(9.5-u)/18.4,1.25,1.1,3.5); s.win(N,(9.5-u)/18.4,1.25,4.3,6.6)
    s.win(S,0.5,1.4,0.2,3.0,'door')  # south entrance
    for t in (0.3,0.7): s.win(W,t,1.2,1.2,3.6); s.win(W,t,1.2,4.4,6.6)
    s.win(((8.6,-2.3),(12.8,-2.3)),0.5,1.5,0.2,3.2,'door')  # tower entrance
    s.win(((8.6,-2.3),(12.8,-2.3)),0.5,1.0,4.6,7.4); s.win(((12.8,-2.3),(12.8,2.3)),0.5,1.0,4.6,7.4)
    s.win(((8.6,-2.3),(12.8,-2.3)),0.5,1.9,10.6,12.5,'disc')  # clock, S
    s.win(((12.8,-2.3),(12.8,2.3)),0.5,1.9,10.6,12.5,'disc')  # clock, E
    s.win(((8.6,2.3),(12.8,2.3)),0.5,1.9,10.6,12.5,'disc')

    s.band(-8.9,9.5,-6.4,6.5,6.6,7.0,mat='trim',off=0.12)
    s.band(-8.9,9.5,-6.4,6.5,0,0.55,mat='accent',off=0.07)  # stone steps/foundation
    s.band(8.6,12.8,-2.3,2.3,9.9,10.25,mat='trim',off=0.1)
    s.rail(((8.45,-2.45),(12.95,-2.45)),13.35,14.15,n=9); s.rail(((12.95,-2.45),(12.95,2.45)),13.35,14.15,n=9)
    s.rail(((12.95,2.45),(8.45,2.45)),13.35,14.15,n=9)
    s.steps(((-8.9,-6.4),(9.5,-6.4)),0.5,w=2.2,top=0.45,n=3)
    s.steps(((8.6,-2.3),(12.8,-2.3)),0.5,w=2.4,top=0.45,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.0m/total 17.0m from nomination form/photo proportion; no Overture height used.",photo_credit="NRHP nomination (see README evidence)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
