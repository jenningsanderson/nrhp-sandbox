#!/usr/bin/env python3
"""Church of the Sacred Heart (Catholic) (89000157), 9th St. and 4th Ave., Heron Lake, Minnesota.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF. 1920-21 Neo-Baroque basilica-plan church, textured reddish-brown brick with gray stone detailing, ceramic tile roof, twin square three-stage bell towers flanking curvilinear facade parapet, open belfries with urns/keystones, copper octagonal caps + tall crosses, paired Ionic-column portico with curvilinear pediment/urns/medallions, tile mosaic, oval stained-glass window + Christ niche, side elevations 3 tall round-arch stained windows front half + 2 sanctuary, short bowed transepts with large round window, pilasters, NE two-storey hipped extension, conical apse roof, corbeled chimney. Photo p.1 viewed. 1951 rectory noncontributing, not modelled.
MATCH: score 90.0 point-in-footprint, dist 0.0m, area 726.5m2, margin 74.1; footprint axis NE, facade SW short edge, transept widening and rounded apse NE match plan. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 40.5deg from east. No procedural generator; explicit dimensions from evidence."""
import math, sys
from pathlib import Path
REF="89000157"; NAME='Church of the Sacred Heart (Catholic)'; GERS="a21c0047-4923-4672-b58f-2677d04996b7"
ANG=40.5; EAVE=10.5; TOTAL=23.5
WALL=[0.55, 0.34, 0.26, 1]; ROOF=[0.42, 0.4, 0.38, 1]; ACCENT=[0.8, 0.76, 0.68, 1]; TEXTURE="brick"
ANCHOR=(-95.31711614,43.79486785)
FOOTPRINTS=[
 {'gersId': 'a21c0047-4923-4672-b58f-2677d04996b7', 'version': 2, 'outline': [[-95.3174823, 43.7947408], [-95.3173368, 43.7946225], [-95.3170926, 43.7947784], [-95.3170714, 43.794763], [-95.3169882, 43.7948205], [-95.3170307, 43.7948576], [-95.3169953, 43.794892], [-95.316994, 43.7949095], [-95.3170083, 43.7949323], [-95.3170149, 43.7949435], [-95.3170243, 43.7949498], [-95.3170525, 43.7949566], [-95.3170786, 43.7949564], [-95.3171105, 43.7949513], [-95.3171252, 43.7949394], [-95.3171484, 43.7949586], [-95.3174204, 43.7947812], [-95.3174823, 43.7947408]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000012000000c4e347a151d457c000660811bae545404f74023f4fd457c03815a930b6e545406eb3c23e4bd457c09ac8714cbbe54540ce5fd7e54ad457c0128942cbbae54540f20de08849d457c05ed89aadbce54540fe14223b4ad457c0107dd2e4bde54540169fa7a649d457c00fed6305bfe54540cec133a149d457c0cee33098bfe54540e0432edd49d457c05c847357c0e5454010f6dcf849d457c07a5567b5c0e5454063224a204ad457c01a7b40eac0e545405da791964ad457c0a35e4b23c1e54540bc500a044bd457c079df9d21c1e54540f7add6894bd457c0d3b4d5f6c0e5454033af7ec74bd457c0a3a60293c0e54540a37ecd284cd457c044561234c1e545405445a79d50d457c0e2bcee63bbe54540c4e347a151d457c000660811bae54540",-95.31711614,43.79486785)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)

    # Stage 1: nave along +u (NE), facade at -u, transept widening, apse, twin towers
    s.walls(-31.3,4.5,-8.7,8.6,0,EAVE)
    s.walls(-5.0,4.5,-11.0,9.3,0,EAVE)
    s.cyl(6.8,-0.4,6.4,0,8.6,mat='wall',seg=12)
    s.roof_gable(-31.3,4.5,-8.7,8.6,EAVE,14.6,axis='u',over=0.4)
    s.cone(6.8,-0.4,6.9,8.6,12.4,mat='roof',seg=12)
    for v in (-6.9,6.8):
        s.walls(-31.6,-26.6,v-2.5,v+2.5,0,17.6)
        s.cone(-29.1,v,3.7,17.6,21.0,mat='roof',seg=8)
    # STAGE2
    F=((-31.3,8.6),(-31.3,-8.7))
    S=((-31.3,-8.7),(4.5,-8.7)); N=((4.5,8.6),(-31.3,8.6))
    St=((-5.0,-11.0),(4.5,-11.0)); Nt=((4.5,9.3),(-5.0,9.3))
    s.win(F,0.5,2.2,0.2,4.2,'door')
    for t in (0.24,0.76): s.win(F,t,1.3,0.2,3.6,'door')
    s.win(F,0.5,1.9,6.2,9.4,'arch'); s.win(F,0.5,1.1,10.0,12.2,'arch')
    for seg in (S,N):
        for t in (0.18,0.34,0.50,0.82,0.94):
            s.win(seg,t,1.5,3.4,8.6,'arch'); s.win(seg,t,0.9,1.2,2.4)
    for seg in (St,Nt):
        s.win(seg,0.5,2.6,5.2,9.2,'disc')
        for t in (0.25,0.42,0.58,0.75): s.win(seg,t,0.85,2.6,4.4,'arch')
    for v in (-6.9,6.8):  # tower belfry openings, facade face
        s.win(((-31.6,v+1.6),(-31.6,v-1.6)),0.5,1.7,13.6,16.8,'arch')
        s.win(((-31.6,v+1.6),(-31.6,v-1.6)),0.5,0.8,7.5,11.5,'arch')
    # STAGE3
    s.band(-31.3,4.5,-8.7,8.6,2.65,2.95,mat='trim',off=0.09)  # stone beltcourse
    s.band(-31.3,4.5,-8.7,8.6,9.9,10.5,mat='trim',off=0.1)
    for v in (-6.9,6.8):
        s.band(-31.6,-26.6,v-2.5,v+2.5,12.9,13.4,mat='trim',off=0.1)
        s.band(-31.6,-26.6,v-2.5,v+2.5,17.1,17.6,mat='trim',off=0.1)
        s.column(-29.1,v,21.0,23.5,0.07,mat='trim')  # tower cross stem
        s.box(-29.55,-28.65,v-0.06,v+0.06,22.5,22.68,mat='trim')
    s.box(-32.15,-31.3,-3.4,3.4,10.5,13.2,mat='wall')  # curvilinear parapet mass (simplified)
    s.pyramid(-31.7,0,0.55,3.4,13.2,14.8,mat='trim')
    s.column(-31.7,0,14.8,16.3,0.07,mat='trim')
    for v in (-2.6,-1.3,1.3,2.6):  # Ionic portico columns
        s.column(-32.0,v,0.3,5.6,0.3,mat='trim')
    s.box(-32.35,-31.3,-3.6,3.6,5.6,6.15,mat='trim')
    s.chimney(5.2,4.8,8.0,13.0,0.8)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 10.5m/total 23.5m from nomination form, photo proportion and footprint scale.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
