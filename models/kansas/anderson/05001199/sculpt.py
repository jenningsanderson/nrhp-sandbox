#!/usr/bin/env python3
"""Kirk, Sennett and Bertha, House (05001199), 145 W. Fourth Ave., Garnett.
Evidence: NPS nomination Section 7 + Photos PDF viewed. 1913 two-and-a-half-story
Colonial Revival, wood frame/weatherboard on rock-faced limestone foundation,
main block 52x42 ft side-gabled (medium pitch, red corrugated metal roof),
rear north wing 36x14 ft hipped, central front gable dormer with Palladian
window, full-length front (south) porch on square stone posts/piers with
balustrade, central entry with sidelights, second-floor front central bank of
three flanked by small+larger windows, east yellow-brick end chimney and
central red-brick chimney, enclosed east side porch/sunroom.
MATCH: NRHP point falls in the 1060.5 m2 Garnett Public Library footprint
immediately east (nomination: library adjacent east) - explicitly rejected.
Chosen named candidate 'Sennett and Bertha Kirk House' a10e1ff7 v3, score 20.7,
dist 50.3 m, area 330.2 m2, span 19.2x21.3 m; name+size+corner-lot convergence.
Identity held for judge (point offset). Anchor = footprint ring vertex-mean.
Frame: u east, v north, front facade south (-v). No procedural generator."""
import sys
from pathlib import Path
REF="05001199"; NAME="Kirk, Sennett and Bertha, House"; GERS="a10e1ff7-45e1-451b-9743-7d248e5e7c96"
ANG=0.0; EAVE=7.0; TOTAL=9.4; W=15.8; D=12.8
WALL=[0.92,0.89,0.82,1]; ROOF=[0.58,0.24,0.18,1]; ACCENT=[0.18,0.20,0.22,1]; TEXTURE="clapboard"
ANCHOR=(-95.24378667,38.28131692)
FOOTPRINTS=[{'gersId':'a10e1ff7-45e1-451b-9743-7d248e5e7c96','version':3,'outline':[[-95.2437307,38.2813183],[-95.2437301,38.2813622],[-95.243767,38.2813625],[-95.2437665,38.2814019],[-95.2438689,38.2814027],[-95.2438694,38.2813632],[-95.2439132,38.2813635],[-95.2439151,38.2812124],[-95.2437434,38.2812111],[-95.2437429,38.2812438],[-95.2436969,38.2812435],[-95.2436959,38.281318],[-95.2437307,38.2813183]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000d000000ff61a64899cf57c01722f13c022443404023224699cf57c051aa33ad032443400536e7e099cf57c010e9b7af032443401157cede99cf57c021c43afa04244340bc804d8c9bcf57c0c8c0f00005244340b05f668e9bcf57c0222697b50324434003441c469ccf57c0e0641bb8032443400960144e9ccf57c0669d96c4fe2343406ae7ea7d99cf57c0d7e2aeb9fe2343407608d27b99cf57c0f499fdcbff234340bee8e1ba98cf57c0365b79c9ff234340d62ab0b698cf57c058e36c3a02244340ff61a64899cf57c01722f13c02244340",*ANCHOR)
T,_th=uv_transform(ANG)
# main block u -7.9..7.9, v -8.5..4.3; rear wing u -5.5..5.5, v 4.3..8.6
F=((-7.9,-8.5),(7.9,-8.5)); Bk=((5.5,8.6),(-5.5,8.6))
Lf=((-7.9,4.3),(-7.9,-8.5)); Rt=((7.9,-8.5),(7.9,4.3))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: massing
    s.walls(-7.9,7.9,-8.5,4.3,0,EAVE)
    s.roof_gable(-7.9,7.9,-8.5,4.3,EAVE,TOTAL,axis='u',over=0.45)
    s.walls(-5.5,5.5,4.3,8.6,0,6.2)
    s.roof_hip(-5.5,5.5,4.3,8.6,6.2,8.0,inset=2.6,over=0.35)
    s.box(7.9,9.3,-7.5,-2.5,0,3.1,mat='wall')  # enclosed east side porch/sunroom
    s.roof_shed_u(7.9,9.3,-7.5,-2.5,3.5,3.15,over=0.2)
    # STAGE2 openings
    s.win(F,0.5,1.7,0.9,3.2,'door')
    for t in (0.18,0.82): s.win(F,t,2.0,1.5,3.4)  # large tripartite first-floor windows
    for t in (0.42,0.5,0.58): s.win(F,t,0.92,4.35,6.5)  # central bank of three (stage5: enlarged)
    for t in (0.14,0.27,0.73,0.86): s.win(F,t,1.0,4.35,6.5)
    s.box(-2.7,2.7,-8.64,-8.5,4.18,4.34,mat='trim')  # bank sill course, reads above porch roof
    s.box(-2.7,2.7,-8.64,-8.5,6.5,6.64,mat='trim')   # bank header course
    for seg in (Lf,Rt):
        for t in (0.22,0.5,0.78):
            s.win(seg,t,0.95,1.5,3.4); s.win(seg,t,0.95,4.4,6.3)
    for t in (0.25,0.5,0.75): s.win(Bk,t,0.95,1.5,3.4); s.win(Bk,t,0.95,4.2,5.9)
    # Stage5 Palladian front dormer: flush with facade (was recessed/buried in roof slope),
    # enlarged, central arched light flanked by shorter sidelights
    s.walls(-1.6,1.6,-9.05,-6.2,6.9,8.9,sides="EWS")  # front proud of eave, breaks roof slope
    s.roof_gable(-1.6,1.6,-9.05,-6.2,8.9,9.8,axis='v',over=0.15)
    DF=((-1.6,-9.05),(1.6,-9.05))
    s.win(DF,0.5,1.05,7.2,8.75,'arch')   # central Palladian arch
    s.win(DF,0.16,0.55,7.2,8.3); s.win(DF,0.84,0.55,7.2,8.3)  # sidelights
    s.box(-1.75,1.75,-9.22,-9.05,6.9,7.07,mat='trim')  # dormer sill band
    s.dormer(0,7.6,'N',5.9,w=1.4,h=1.4,depth=1.6)   # rear wing wall dormer
    # STAGE3 refinement
    s.band(-7.9,7.9,-8.5,4.3,0,0.9,mat='trim',off=0.09)  # limestone foundation/water table
    s.band(-7.9,7.9,-8.5,4.3,6.65,EAVE,mat='trim',off=0.08)  # frieze
    # full-length front porch: deck, stone posts, low roof, balustrade
    s.box(-7.9,7.9,-10.8,-8.5,0,0.85,mat='trim')
    for u in (-7.4,-4.9,-2.45,2.45,4.9,7.4):
        s.box(u-0.32,u+0.32,-10.75,-10.1,0.85,3.7,mat='trim')
    for u in (-1.2,1.2): s.column(u,-10.45,0.85,3.7,0.14)
    s.box(-8.1,8.1,-11.0,-8.4,3.7,3.95,mat='roof')
    s.rail(((-7.9,-10.75),(-1.6,-10.75)),0.95,1.85,n=16)
    s.rail(((1.6,-10.75),(7.9,-10.75)),0.95,1.85,n=16)
    s.rail(((-7.9,-10.8),(7.9,-10.8)),3.95,4.75,n=24)  # porch-roof balustrade
    s.steps(((-7.9,-10.8),(7.9,-10.8)),0.5,w=3.0,top=0.85,n=4)
    s.chimney(7.9,-2.1,5.5,9.6,0.85)   # east end chimney
    s.chimney(0,-1.0,7.8,10.0,0.85)     # central chimney
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.0m/total 9.4m (stage5: medium-pitch roof lowered from 10.2m, eave-breaking Palladian dormer to 9.8m) from 2.5-story form + photo proportion; documented 52x42ft main + 36x14ft wing.",photo_credit="NRHP nomination Photos PDF")
def main(): print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__": main()
