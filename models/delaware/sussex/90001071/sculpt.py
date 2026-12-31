#!/usr/bin/env python3
"""St. John's Methodist Church (Springfield Crossroads, jct. of SR 30 and Co. Rd. 47, Georgetown).
Evidence: NPS Text Sec.7 pp.1-2 + Photos pp.1,3 viewed (interior p.5). 'single-story Gothic-Revival frame building built in 1907...long, narrow rectangle...east/west axis with the main entry in the west gable end...mill-sawn weatherboards...steeply pitched gable roof...asphalt shingles...overhanging eaves and exposed decorative rafter ends. An exterior brick chimney is centrally located on both north and south walls. A two-story belfry tower with a steeply pitched pyramidal roof is found at the southwest corner...Three open, square-headed windows form an arcade in the belfry. A pent roof at the base of the steeple...steeple roof...wooden square-cut shingles painted white...tall, stained glass lancet window pierces the south side of the tower. A double door entrance...on the (west) front...tower. A matching northern entrance...northwest corner...small gable-roofed, single-bay extension...entrances flank a large, arched, Gothic, stained-glass window consisting of three lancet windows...south nave wall exhibits three stained-glass lancet windows, and the north nave wall contains four matching windows...rear (east) gable end displays a shallow, gable-roofed projection...apse...north and south side of the apse have a single...lancet.' Church hall north (80x20 ft CCC barrack) and cemetery south are NOT modelled.
MATCH: Top candidate chosen: score 54.2, dist 6.3 m, area 190.1 m2, exact name 'Saint Johns United Methodist Church', 17.6x11.7 m outline with shallow east apse step. Northern candidate e630936d (253.1 m2, 18.1 m) rejected: that is the church hall north of the church per Sec.7. Identity confident.
Frame u at 26 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="90001071"; NAME="St. John's Methodist Church"; GERS="b89f3233-4863-457c-965c-b9fa70d6eaef"
ANG=26; EAVE=4.3; TOTAL=12.8
WALL=[0.92, 0.9, 0.86, 1]; ROOF=[0.22, 0.21, 0.2, 1]; ACCENT=[0.35, 0.42, 0.5, 1]; TEXTURE="clapboard"
ANCHOR=(-75.3074493125, 38.6819345125)
FOOTPRINTS=[
 {'gersId': 'b89f3233-4863-457c-965c-b9fa70d6eaef', 'version': 2, 'outline': [[-75.3075378, 38.6819551], [-75.3075723, 38.6819417], [-75.3075119, 38.6818469], [-75.3073469, 38.6819109], [-75.3073593, 38.6819304], [-75.3073441, 38.6819363], [-75.3073882, 38.6820057], [-75.307534, 38.6819491], [-75.3075378, 38.6819551]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("010300000001000000090000002a5206b3aed352c093eb014e4a574340f469ba43afd352c0aba399dd495743405f686446aed352c082305cc246574340ba015592abd352c099243bdb48574340c66757c6abd352c0f812cf7e4957434096879686abd352c0453a4db049574340498b8e3facd352c0c19778f64b5743401e1a16a3aed352c0b004ad1b4a5743402a5206b3aed352c093eb014e4a574340",-75.3074493125,38.6819345125)
T,_th=uv_transform(ANG)

def massing(s):
    s.prism([(-9.5,-6.5),(8.5,-6.5),(8.5,5.6),(-9.5,5.6)],0,0.35,mat='trim',cap='trim')  # raised brick foundation plinth
    s.walls(-5.9,6.9,-6.2,4.7,0,4.3)  # nave
    s.roof_gable(-5.9,6.9,-6.2,4.7,4.3,8.4,axis="u",over=0.45)
    s.walls(6.9,8.3,-3.8,4.7,0,3.9)  # shallow east apse projection
    s.roof_gable(6.9,8.3,-3.8,4.7,3.9,6.6,axis="u",over=0.35)
    s.walls(-9.3,-5.9,-6.3,-2.4,0,7.6)  # SW two-story belfry tower
    s.walls(-9.3,-5.9,1.6,5.4,0,3.9)  # NW entrance extension
    s.roof_gable(-9.3,-5.9,1.6,5.4,3.9,6.2,axis="u",over=0.35)
    s.walls(-9.3,-5.9,-2.4,1.6,0,4.3)  # west gable wall between entrances
    s.roof_gable(-9.3,-5.9,-2.4,1.6,4.3,8.4,axis="u",over=0.3)
def openings(s):
    W=((-9.3,-6.3),(-9.3,5.4))
    s.win(W,0.17,1.5,0.35,3.0,"door")  # tower double-door entrance, west front
    s.win(W,0.17,0.9,4.6,7.2,"gothic")  # tower west lancet above door, inferred from Photo p.1
    for t in (0.42,0.5,0.58): s.win(W,t,0.75,1.3,4.6,"gothic")  # large triple-lancet west window
    s.win(W,0.85,1.2,0.35,2.9,"door")  # northern entrance
    s.win(((-9.3,-6.3),(-5.9,-6.3)),0.5,0.85,1.6,5.2,"gothic")  # tall lancet, south side of tower
    for u in (-2.5,0.8,4.1): s.win(((u,-6.2),(u+1.6,-6.2)),0.5,0.85,1.5,3.9,"gothic")  # south nave three
    for u in (-4.2,-1.2,1.8,4.8): s.win(((u,4.7),(u+1.6,4.7)),0.5,0.85,1.5,3.9,"gothic")  # north nave four
    s.win(((6.9,-3.8),(8.3,-3.8)),0.5,0.8,1.4,3.5,"gothic"); s.win(((8.3,4.7),(6.9,4.7)),0.5,0.8,1.4,3.5,"gothic")  # apse sides
    s.win(((8.3,-3.8),(8.3,4.7)),0.25,0.8,1.4,3.5,"gothic")  # exposed southern bay of apse / east
    for seg in [((-9.3,-6.3),(-9.3,-2.4)),((-9.3,-2.4),(-5.9,-2.4)),((-5.9,-6.3),(-9.3,-6.3))]:
        s.win(seg,0.5,1.5,6.1,7.45)  # belfry arcade openings (three square-headed, simplified per face)
def refine(s):
    s.box(-9.55,-5.65,-6.55,-2.15,7.6,7.9,mat='trim')  # pent roof / cornice at steeple base
    s.pyramid(-7.6,-4.35,1.85,1.85,7.9,12.8,mat='trim')  # white shingled pyramidal spire (pale trim material)
    s.band(-5.9,6.9,-6.2,4.7,4.05,4.3,mat='trim',off=0.08)  # eave / exposed rafter line
    s.chimney(0.5,-6.45,0,6.4,0.85,mat='wall')  # exterior brick chimney, south wall centre
    s.chimney(0.5,4.95,0,6.4,0.85,mat='wall')  # exterior brick chimney, north wall centre
    s.steps(((-9.3,-6.3),(-9.3,5.4)),0.17,w=2.0,top=0.4,n=3)

def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Nave eave 4.3 m / ridge 8.4 m, tower 7.6 m + white pyramidal spire to 12.8 m, from Photos pp.1,3 proportions; Overture height 4.27 m approx eave.",photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
