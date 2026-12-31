#!/usr/bin/env python3
"""Woodsville Opera Building (80000288), 67 Central St., Woodsville.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (see README).
1890 3-story red water-struck brick English-bond Romanesque Revival/Panel Brick opera block, trapezoidal, 4 bays E 3 bays N, 2-story NE-corner oriel brackets/pilasters paired 1/1 sash, clock tower ogival cap+belfry sheet-metal gray/black, panelled brick parapet stepped N granite 1890 date block, 3rd-story single/triple/paired 1/1 transoms granite lintels, 2nd Romanesque arch transoms, principal N entrance large 2-story Romanesque arch terra-cotta pateras granite imposts 'Opera Block' sign, storefronts plate glass tinted transoms, 1-story bank addition N/W red brick stepped parapet sheet-metal cornice 3 plate windows. Photos PDF not digitized - text only.
MATCH: Chosen top candidate exact name point-in-footprint score 115, 819m2 outline = main block + NW 1-story addition notch.
Frame: u at -8deg from east; explicit dimensions in build(); no generator.
Anchor = footprint ring vertex-mean, never NRHP point."""
import math, sys
from pathlib import Path
REF="80000288"; NAME='Woodsville Opera Building'; GERS="aa5bcec9-a088-4e0a-876b-58674afaccda"
ANG=-8; EAVE=11.0; TOTAL=19.1
WALL=[0.56, 0.27, 0.21, 1]; ROOF=[0.3, 0.29, 0.28, 1]; ACCENT=[0.14, 0.14, 0.14, 1]; TEXTURE="brick"
ANCHOR=(-72.0376200,44.1523412)
FOOTPRINTS=[
 {'gersId': 'aa5bcec9-a088-4e0a-876b-58674afaccda', 'version': 2, 'outline': [[-72.0378016, 44.1522186], [-72.0374393, 44.1521821], [-72.0373859, 44.1524548], [-72.0376351, 44.1525412], [-72.0376784, 44.1523201], [-72.0377797, 44.1523303], [-72.0378016, 44.1522186]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000700000022ef66576b0252c0e46b2ae67b1346407345ce67650252c0af44fbb37a1346403875d487640252c0220f8ea383134640a1eb0c9d680252c074a554788613464000f1a952690252c000039c397f134640f9fc8bfb6a0252c04e582c8f7f13464022ef66576b0252c0e46b2ae67b134640",-72.0376200,44.1523412)
T,_th=uv_transform(ANG)
N=((-4.3,-15.4),(16.8,-15.4)); E=((16.8,-15.4),(16.8,15.0)); S=((16.8,15.0),(-4.3,15.0)); W=((-4.3,15.0),(-4.3,-3.0))
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-4.3,16.8,-15.4,15.0,0.0,11.0)  # stage5: full 3-story block, no stepped half-block
    s.box(-4.3,16.8,-15.4,15.0,10.95,11.15,mat='roof')  # flat roof behind parapet
    s.band(-4.3,16.8,-15.4,15.0,11.0,12.05,mat='wall',off=0.12)  # panelled brick parapet
    s.band(-4.3,16.8,-15.4,15.0,12.05,12.3,mat='trim',off=0.2)  # granite coping
    for u in range(-2,17,3):  # parapet panel divisions, N/E faces, regular
        s.box(u-0.14,u+0.14,-15.68,-15.4,11.1,11.95,mat='trim')
    for v in range(-13,15,3):
        s.box(16.8,17.08,v-0.14,v+0.14,11.1,11.95,mat='trim')
    s.box(5.4,7.1,-15.75,-15.5,11.15,11.95,mat='trim')  # 1890 date block
    s.walls(-12.5,-4.3,-15.4,-3.0,0.0,4.4)
    s.box(-12.8,-4.0,-15.7,-2.7,4.4,5.1,mat='wall')
    s.walls(12.9,16.9,-15.5,-11.5,0.0,11.8)  # stage5: brick oriel/tower base, not trim-white
    for t in (0.16,0.84):  # stage5: 3 bays N (entrance centre + flanking)
        s.win(N,t,2.6,0.4,3.6)
        s.win(N,t,1.35,4.6,7.2,'arch'); s.win(N,t,1.35,8.2,10.6)
    s.win(N,0.5,2.4,0.05,7.4,'arch')  # 2-story Romanesque entrance arch
    s.win(N,0.5,1.5,8.2,10.6)
    for t in (0.22,0.45,0.68,0.9):  # stage5: 4 bays E, not five
        s.win(E,t,2.4,0.4,3.6)
        s.win(E,t,1.1,4.6,7.2,'arch'); s.win(E,t,1.1,8.2,10.6)
    for t in (0.2,0.45,0.7,0.9):
        s.win(S,t,1.0,4.6,7.2,'arch'); s.win(S,t,1.0,8.2,10.6)
        s.win(W,t,1.0,4.6,7.2,'arch'); s.win(W,t,1.0,8.2,10.6)
    for t in (0.2,0.5,0.8): s.win(((-12.5,-15.4),(-4.3,-15.4)),t,1.9,0.5,3.7,'arch')
    for h0,h1 in ((4.6,7.2),(8.2,10.6)):
        s.win(((12.9,-15.5),(16.9,-15.5)),0.5,1.7,h0,h1)
        s.win(((16.9,-15.5),(16.9,-11.5)),0.5,1.5,h0,h1)
    s.walls(13.1,16.7,-15.3,-11.7,11.8,15.2,mat='accent')  # sheet-metal belfry
    for u in (13.3,16.5):
        s.win(((u,-15.3),(u,-11.7)),0.5,1.5,12.6,14.6,'disc')
    s.win(((13.1,-15.3),(16.7,-15.3)),0.5,1.6,12.6,14.6,'disc')
    # Stage 5: ogival cap = stacked tapering cones, no cone+pyramid finial
    s.cone(14.9,-13.5,2.3,15.2,16.7,mat='accent',seg=8)
    s.cone(14.9,-13.5,1.55,16.55,17.9,mat='accent',seg=8)
    s.cone(14.9,-13.5,0.8,17.75,19.0,mat='accent',seg=8)
    s.column(14.9,-13.5,18.9,19.35,0.07,mat='accent')
    s.band(-4.3,16.8,-15.4,15.0,7.55,7.85,mat='trim',off=0.09)
    s.band(-4.3,16.8,-15.4,15.0,10.65,11.0,mat='trim',off=0.09)
    s.box(2.2,5.4,-15.75,-15.55,7.7,8.35,mat='trim')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 11.0m/total 19.1m from nomination form, photo proportion and Overture height where present.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
