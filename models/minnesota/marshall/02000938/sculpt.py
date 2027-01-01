#!/usr/bin/env python3
"""Taralseth, K.J., Company (02000938), 427 N. Main St., Warren.
Evidence: 1911 two-story Tudor Revival department store, 75x140 ft, flat asphalt roof concealed by parapet of varying height/ornament, Twin City variegated brick north/east facades, light common brick south/west, molded belt courses below parapet and under second-floor windows with limestone sills; east facade symmetrical three bays (center glass storefront four large windows+transoms, three second-floor windows; outer bays double doorway with triangular pediment flanked by large windows/pilasters, three second-floor windows under continuous limestone lintel, limestone pediment with stepped gable+tracery at center peak); north facade seven bays at cornice with similar storefronts/doors/pediments; west facade six second-floor windows in three pairs, fire-escape door, small first-floor windows, brick chimney at westernmost corner rising ~4 ft above parapet, granite bumpers at south/west corners. Streets rotated ~30 deg. Photo 1 viewed (NE corner).
MATCH: REJECTED nearest candidate 0 (score 39.1, dist 0.9 m, area 252.5 m2, 30.3x8.3 m): too small/narrow for documented 75x140 ft store - a neighbouring building. Chosen candidate 1: score 34.3, dist 5.7 m, area 996.9 m2, 42.7 m (140 ft) long x ~22.5 m (74 ft) east facade, named Rokke, Aandal & Associates (law firm occupying part per nomination rehabilitation) - size/address/name convergence decisive. SW notch in footprint (loading-dock side) preserved.
Anchor = footprint ring vertex-mean (-96.77343795, 48.19638620), never NRHP point [-96.77318434199998, 48.19633828800005].
Frame angle 23 deg. No procedural generator; explicit dimensions from evidence."""
import math, sys
from pathlib import Path
REF="02000938"; NAME="Taralseth, K.J., Company"; GERS="260777f8-e84a-4945-a1c4-d5e29566e647"
ANG=23; EAVE=8.4; TOTAL=9.8
WALL=[0.48, 0.24, 0.18, 1]; ROOF=[0.3, 0.28, 0.26, 1]; ACCENT=[0.85, 0.82, 0.72, 1]; TEXTURE="brick"
ANCHOR=(-96.77343795,48.19638620)
FOOTPRINTS=[
 {'gersId': '260777f8-e84a-4945-a1c4-d5e29566e647', 'version': 3, 'outline': [[-96.7730896, 48.1964211], [-96.7732095, 48.1966081], [-96.7737391, 48.1964572], [-96.773604, 48.1962464], [-96.7734851, 48.1962803], [-96.7735004, 48.1963041], [-96.7730896, 48.1964211]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000070000002d38cd4c7a3158c0475f9c532419484037ddb2437c3158c079d047742a194840bc8800f1843158c0288870822519484082035aba823158c097fa1e9a1e1948405f1ca6c7803158c0aeac7eb61f194840595cd207813158c00dc9247e201948402d38cd4c7a3158c0475f9c5324194840",-96.77343795,48.19638620)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)

    s.walls(-17.5,25.3,-6.5,16.0,0,8.4)  # main 140x75 ft block (u along north facade, 23 deg)
    s.walls(-7.8,25.3,-9.4,-6.5,0,8.4)  # south strip east of SW notch
    s.box(-17.7,25.5,-6.7,16.2,8.4,8.65,mat='roof')  # flat roof behind parapet, main block
    s.box(-8.0,25.5,-9.6,-6.5,8.4,8.65,mat='roof')  # roof over south strip (SW notch left open)
    # Stage 2 openings

    N=((-17.5,16.0),(25.3,16.0)); E=((25.3,-6.5),(25.3,16.0))
    for t in (0.08,0.20,0.32,0.44,0.56,0.68,0.80,0.92):
        s.win(N,t,1.25,5.0,7.4)
    for t in (0.14,0.38,0.62,0.86):
        s.win(N,t,4.6,0.5,4.1)  # north storefront glass+transoms
    s.win(N,0.26,1.8,0.15,3.2,'door'); s.win(N,0.74,1.8,0.15,3.2,'door')
    for t in (0.12,0.30,0.50,0.70,0.88):
        s.win(E,t,1.25,5.0,7.4)
    for t in (0.28,0.72):
        s.win(E,t,4.2,0.5,4.1)
    s.win(E,0.5,1.8,0.15,3.2,'door')
    W=((-17.5,16.0),(-17.5,-6.5))
    for t in (0.18,0.32,0.50,0.64,0.82,0.92):
        s.win(W,t,1.1,5.0,7.2)  # west second-floor pairs
    for t in (0.25,0.55,0.85):
        s.win(W,t,0.95,2.2,3.6)  # small high first-floor windows
    S=((25.3,-9.4),(-7.8,-9.4))
    for t in (0.2,0.45,0.7,0.9):
        s.win(S,t,1.2,5.0,7.2); s.win(S,t,1.6,1.2,3.4)
    # Stage 3 refinement

    s.band(-17.5,25.3,-9.4,16.0,8.05,8.4,mat='trim',off=0.08)  # belt course below parapet
    s.band(-17.5,25.3,-9.4,16.0,4.55,4.85,mat='trim',off=0.07)  # belt under 2nd-floor windows
    for u in (-13.5,3.9,21.0):  # north stepped limestone pediments (outer/center peaks)
        s.box(u-1.7,u+1.7,15.7,16.25,8.4,9.15,mat='trim'); s.box(u-1.0,u+1.0,15.7,16.25,9.15,9.8,mat='trim')
    for v in (-3.2,12.5):  # east pediments
        s.box(25.0,25.55,v-1.7,v+1.7,8.4,9.15,mat='trim'); s.box(25.0,25.55,v-1.0,v+1.0,9.15,9.8,mat='trim')
    for u in (-6.4,14.2):  # triangular door pediments, north
        s.box(u-1.3,u+1.3,16.0,16.45,3.25,3.6,mat='trim')
    s.box(25.3,25.75,3.5,6.1,3.25,3.6,mat='trim')  # east door pediment
    s.chimney(-16.6,-5.6,8.4,9.7,0.9)  # western-corner brick chimney ~4 ft above parapet
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 8.4m/total 9.8m from nomination form, documented dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF" if "02000938"!="100012386" else "MN SHPO nomination (NPS PDFs not digitized)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
