#!/usr/bin/env python3
"""Eldredge, Dean, Museum (94000396), 3404 E. US 66, Flagstaff.
Evidence (text+photos): Section 7 + photos viewed: Dean Eldredge Museum / Museum Club, 72x42 ft 2-story Midland Revival log house, ponderosa logs 12-16in, medium-pitch roof ridge rock chimney, full-width 1-story Tidewater porch south (enclosed c.1946, split-timber facade, triangular pediment), forked ponderosa entrance arch, orange sign THE MUSEUM CLUB above 2nd-story windows, four 4/1 casements 2nd front, two 3/1 each side, garage east rear c.1946.
MATCH: Point-in-footprint score 90, name 'Museum Club', area 518.2 m2 vs 72x42 ft (281 m2): footprint includes porch+garage/additions, modelled main+porch within it. GERS 50f73e08-c951-42d8-a08f-218e4a2a7c07 v3 score 90.0 dist 0.0m area 518.2m2.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at -57.46deg (footprint longest edge),
u -10.3..16.5m, v -11.6..8.6m; openings on modelled walls, not bbox.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="94000396"; NAME="Eldredge, Dean, Museum"; GERS="50f73e08-c951-42d8-a08f-218e4a2a7c07"
ANG=-57.46; EAVE=6.2; TOTAL=8.8
WALL=[0.42, 0.3, 0.2, 1]; ROOF=[0.3, 0.27, 0.24, 1]; ACCENT=[0.85, 0.42, 0.12, 1]; TEXTURE="clapboard"
ANCHOR=(-111.59962411,35.21416065)
FOOTPRINTS=[
 {'gersId': '50f73e08-c951-42d8-a08f-218e4a2a7c07', 'version': 3, 'outline': [[-111.5995348, 35.2141716], [-111.5996066, 35.2142642], [-111.5996303, 35.2142519], [-111.5996388, 35.2142629], [-111.5997688, 35.2141956], [-111.5997601, 35.2141844], [-111.5997845, 35.2141717], [-111.5996354, 35.2139794], [-111.599535, 35.2140314], [-111.5994467, 35.2140771], [-111.5995242, 35.214177], [-111.5995348, 35.2141716]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000c00000017b435c75ee65bc0b2dd98f9699b4140cf5d5cf45fe65bc010da61026d9b4140340cc45760e65bc08dcd339b6c9b414069da6a7b60e65bc0811f7af76c9b4140514aad9c62e65bc03a79ecc26a9b414086bc2f7862e65bc01da8f8646a9b4140740987de62e65bc0479d6ffa699b41408721286d60e65bc044824ead639b4140ac730cc85ee65bc097a88361659b41407d0cb1555de65bc048a9dfe0669b4140470ac09a5ee65bc01747e5266a9b414017b435c75ee65bc0b2dd98f9699b4140",-111.59962411,35.21416065)
T,_th=uv_transform(ANG)

def stage1():
    s=UVSculptor(PTS,T,_th)
    s.walls(-6.0,16.0,-6.0,7.0,0,6.2)           # 72x42ft log main block
    s.roof_gable(-6.0,16.0,-6.0,7.0,6.2,8.8,axis='u',over=0.6)
    s.walls(-6.0,16.0,-11.6,-6.0,0,3.4)         # enclosed Tidewater porch
    s.roof_shed_v(-6.0,16.0,-11.6,-6.0,3.4,5.6,over=0.4)  # porch roof to pediment
    return s
def stage2(s):
    F=((-6.0,-6.0),(16.0,-6.0))
    for t in (0.18,0.40,0.62,0.84): s.win(F,t,1.15,4.1,5.7)  # four 4/1 casements, 2nd front
    PF=((-6.0,-11.6),(16.0,-11.6))
    s.win(PF,0.5,1.6,0.15,2.7,'door')
    for t in (0.14,0.30,0.70,0.86): s.win(PF,t,1.3,1.0,2.6)
    for seg in (((16.0,-6.0),(16.0,7.0)),((-6.0,7.0),(-6.0,-6.0))):
        s.win(seg,0.35,1.05,4.1,5.6); s.win(seg,0.65,1.05,4.1,5.6)  # two 3/1 each side
    Bk=((16.0,7.0),(-6.0,7.0))
    for t in (0.25,0.55,0.85): s.win(Bk,t,1.1,1.2,2.8); s.win(Bk,t,1.05,4.1,5.6)
def stage3(s):
    s.box(-1.5,11.5,-6.35,-5.95,5.85,6.85,mat='accent')  # orange Museum Club sign band (lettering not modelled)
    for u in (4.1,5.9): s.column(u,-12.15,0,3.1,0.22,mat='wall')  # forked pine entrance arch legs
    s.box(3.8,6.2,-12.4,-11.9,3.1,3.55,mat='wall')       # arch lintel/fork
    s.chimney(5.0,0.5,7.6,9.7,1.05,mat='accent')         # ridge rock chimney (accent read)
    s.steps(((-6.0,-11.6),(16.0,-11.6)),0.5,w=2.6,top=0.4,n=2)

def build():
    s=stage1(); stage2(s); stage3(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.2/total 8.8 m two-story log house + photo; Overture 4.62 m rejected.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
