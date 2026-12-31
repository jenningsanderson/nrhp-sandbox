#!/usr/bin/env python3
"""Treu, John, House (95001077), 205 W. Vista, Warren Townsite, Bisbee.
Evidence: 1919 John Treu House: 2-story brick/frame Arts & Crafts bungalow, modified rectangle 48ft deep x36ft wide +12ft south ell (48ft front), steep side-gable asphalt roof, brick 1st story, plaster/shingle 2nd, recessed front veranda 4 bays 5 massive brick piers, large shed dormer + balcony above veranda, rear shed dormer 8 windows, pergola porte cochere north brick piers, batten door diamond window (Section 7 + photo).
MATCH: point-in-footprint 210m2 score 90.0, fits documented plan+veranda. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 12.4m at 84.7deg, v depth 17.0m, front facade at +v (offset u 0.0m).
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="95001077"; NAME="Treu, John, House"; GERS="0002f583-b90a-474a-8662-c00c4636bfca"
ANG=84.66; EAVE=5.6; TOTAL=8.6; W=12.4; D=17.0; OX=0.0
WALL=[0.55, 0.32, 0.24, 1]; ROOF=[0.38, 0.34, 0.3, 1]; ACCENT=[0.35, 0.26, 0.18, 1]; TEXTURE="brick"
ANCHOR=(-109.87988595,31.41285562)
FOOTPRINTS=[
 {'gersId': '0002f583-b90a-474a-8662-c00c4636bfca', 'version': 1, 'outline': [[-109.8798029, 31.412793], [-109.8797908, 31.4129042], [-109.879969, 31.4129183], [-109.8799811, 31.412807], [-109.8798029, 31.412793]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000439bd2b04e785bc08a0453cdac693f409654127e4e785bc08c61f316b4693f409b1f7f6951785bc0806b8203b5693f4047663f9c51785bc0548f34b8ad693f40439bd2b04e785bc08a0453cdac693f40",-109.87988595,31.41285562)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
# modelled-wall segments (front +v); OX shifts block within merged footprint where noted
F=((-W2+OX,D2),(W2+OX,D2)); Bk=((W2+OX,-D2),(-W2+OX,-D2)); Lf=((-W2+OX,-D2),(-W2+OX,D2)); Rt=((W2+OX,D2),(W2+OX,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing (walls are the modelled rectangle; openings below sit on these walls)
    s.walls(-W2+OX,W2+OX,-D2,D2,0,EAVE)
    s.roof_gable(-W2+OX,W2+OX,-D2,D2,EAVE,TOTAL,axis='u',over=0.38)
    s.win(F,0.14,1.0,1.1,3.1)
    s.win(F,0.3,1.0,1.1,3.1)
    s.win(F,0.7,1.0,1.1,3.1)
    s.win(F,0.86,1.0,1.1,3.1)
    s.win(F,0.14,1.0,3.4,5.05)
    s.win(F,0.3,1.0,3.4,5.05)
    s.win(F,0.7,1.0,3.4,5.05)
    s.win(F,0.86,1.0,3.4,5.05)
    s.win(F,0.5,1.15,0.22,2.45,'door')
    s.win(Lf,0.25,0.95,1.1,3.1); s.win(Rt,0.25,0.95,1.1,3.1)
    s.win(Lf,0.5,0.95,1.1,3.1); s.win(Rt,0.5,0.95,1.1,3.1)
    s.win(Lf,0.75,0.95,1.1,3.1); s.win(Rt,0.75,0.95,1.1,3.1)
    s.win(Bk,0.32,0.95,1.1,3.1); s.win(Bk,0.68,0.95,1.1,3.1)
    s.win(Bk,0.5,1.05,0.22,2.35,'door')
    # material split: brick first storey (wall) under plaster/shingle second storey (pale band)
    s.band(-W2,W2,-D2,D2,3.18,EAVE,mat='trim',off=0.045)
    s.band(-W2,W2,-D2,D2,3.02,3.2,mat='accent',off=0.08)
    for t in (0.25,0.5,0.75):  # second-storey side windows on the plaster band
        s.win(Lf,t,0.9,3.55,5.0); s.win(Rt,t,0.9,3.55,5.0)
    # recessed front veranda: deck, five massive brick piers (four bays), roof slab, rails
    s.box(-W2+0.7,W2-0.7,D2,D2+2.2,0,0.45,mat='trim')
    for u in (-W2+1.1,-4.2,0,4.2,W2-1.1): s.box(u-0.42,u+0.42,D2+1.55,D2+2.15,0.45,3.35,mat='wall')
    s.box(-W2+0.6,W2-0.6,D2-0.1,D2+2.3,3.35,3.62,mat='roof')
    for a,b in ((-W2+1.55,-4.65),(-3.75,-0.45),(0.45,3.75),(4.65,W2-1.55)):
        s.rail(((a,D2+1.95),(b,D2+1.95)),0.45,1.25,n=7)
    # narrower front shed dormer set into the roof, doors on its own front wall to a balcony
    s.walls(-3.8,3.8,D2-2.6,D2+0.15,5.1,6.85)
    s.roof_shed_v(-4.05,4.05,D2-2.85,D2+0.45,7.35,6.9,over=0.1)
    DF=((-3.8,D2+0.15),(3.8,D2+0.15))
    for t in (0.22,0.5,0.78): s.win(DF,t,1.05,5.35,6.65,'door')
    s.box(-3.9,3.9,D2+0.15,D2+1.35,5.0,5.22,mat='trim')  # balcony slab
    s.rail(((-3.9,D2+1.3),(3.9,D2+1.3)),5.22,6.0,n=14)
    # rear shed dormer, windows on its own back wall
    s.walls(-3.8,3.8,-D2-0.15,-D2+2.4,5.1,6.8)
    s.roof_shed_v(-4.05,4.05,-D2-0.45,-D2+2.65,6.85,7.3,over=0.1)
    RB=((3.8,-D2-0.15),(-3.8,-D2-0.15))
    for t in (0.2,0.4,0.6,0.8): s.win(RB,t,0.85,5.45,6.6)
    for v in (-3.5,0,3.5): s.box(-W2-2.6,-W2-0.2,v-0.35,v+0.35,0,2.9,mat='wall')  # porte-cochere piers
    s.box(-W2-2.85,-W2+0.1,-4.4,4.4,2.9,3.18,mat='roof')  # porte-cochere roof over piers
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 5.6m/total 8.6m from nomination form + photo proportion; no Overture height used.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
