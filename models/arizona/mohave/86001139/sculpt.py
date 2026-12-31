#!/usr/bin/env python3
"""Elliott, S. T., House (86001139), 537 Spring St., Kingman.
Evidence: 1917 Craftsman bungalow 35x55ft, wood/stucco, first story stone raised basement, gable asphalt shingles slotted exposed eaves cut/curved ends, 6/1 discrete + 4/1-6/1-4/1 triplet + 8-lite windows, central entry original wood framing, stone-column porch 3/4 around house cut-wood rails, octagonal turret SE corner 8/1 windows with roof, vent slots under gables, uncoursed rock front wall. Form+photo read/viewed.
MATCH: Nearest 230.9m2 dist14.4m score25.6 assumptive <=25m identity_held; area incl. wraparound porch vs 35x55ft. Bonelli/Kayser name candidates rejected (other houses). Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 15.7m at 74.9deg, v depth 18.5m, front facade at +v unless noted in stage-3 comments.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="86001139"; NAME="Elliott, S. T., House"; GERS="8c8efb83-94f5-4dc5-953a-b5abba7f1c8e"
ANG=74.9; EAVE=5.4; TOTAL=8.0; W=15.7; D=18.5
WALL=[0.8, 0.74, 0.64, 1]; ROOF=[0.46, 0.43, 0.4, 1]; ACCENT=[0.34, 0.29, 0.24, 1]; TEXTURE="stucco"
ANCHOR=(-114.04939496,35.19150637)
FOOTPRINTS=[
 {'gersId': '8c8efb83-94f5-4dc5-953a-b5abba7f1c8e', 'version': 2, 'outline': [[-114.0493446, 35.1915222], [-114.0493311, 35.1915193], [-114.0493172, 35.1915617], [-114.0493814, 35.1915757], [-114.0493862, 35.191561], [-114.0495186, 35.19159], [-114.0495584, 35.1914683], [-114.0494431, 35.1914431], [-114.0494339, 35.191471], [-114.0493935, 35.1914628], [-114.0493901, 35.1914727], [-114.0493707, 35.1914694], [-114.0493552, 35.1914776], [-114.0493499, 35.1914941], [-114.0493505, 35.1915067], [-114.0493446, 35.1915222]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000010000000fdce407628835cc09fbaa8cc839841403f4ba13d28835cc0c30655b4839841405748540328835cc04555021885984140f7819a1029835cc0aa1a738d85984140eb77bc2429835cc03318231285984140cce20f502b835cc0cd1e6805869841407ecffef62b835cc0405c830882984140d36064132a835cc0bec51e358198414014f4cdec29835cc0f390291f82984140a3c85a4329835cc0463360da81984140c10f183529835cc0d5496c2d829841405c78b9e328835cc0a697bd1182984140cd78b6a228835cc052f5865682984140e5a37b8c28835cc04070f0e082984140a4e2ff8e28835cc081bba24a83984140fdce407628835cc09fbaa8cc83984140",-114.04939496,35.19150637)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_gable(-W2,W2,-D2,D2,EAVE,TOTAL,axis='u',over=0.4)
    # Stage 2: openings/features (on modelled walls)
    s.win(F,0.18,1.15,1.7,3.6,'rect')
    s.win(F,0.82,1.15,1.7,3.6,'rect')
    s.win(F,0.5,1.15,0.25,2.45,'door')
    s.win(Lf,0.25,1.15,1.7,3.6,'rect')
    s.win(Lf,0.5,1.15,1.7,3.6,'rect')
    s.win(Lf,0.75,1.15,1.7,3.6,'rect')
    s.win(Rt,0.25,1.15,1.7,3.6,'rect')
    s.win(Rt,0.5,1.15,1.7,3.6,'rect')
    s.win(Rt,0.75,1.15,1.7,3.6,'rect')
    s.win(Bk,0.33,1.15,1.7,3.6,'rect')
    s.win(Bk,0.67,1.15,1.7,3.6,'rect')
    # Stage 3: materials/refinement + documented features
    s.band(-W2,W2,-D2,D2,0,1.55,mat='accent',off=0.08)  # stone raised basement
    s.box(-W2,W2,D2,D2+2.0,0.55,0.8,mat='trim'); s.roof_shed_v(-W2,W2,D2-0.2,D2+2.2,4.15,3.55,over=0.2)  # front porch
    for i in range(7): s.column(-W2+0.5+i*(W-1)/6,D2+1.9,0.8,3.65,0.17,mat='accent')  # stone porch columns
    s.rail(((-W2+0.3,D2+2.0),(-1.1,D2+2.0)),0.8,1.6,n=9); s.rail(((1.1,D2+2.0),(W2-0.3,D2+2.0)),0.8,1.6,n=9)
    s.cyl(W2-0.4,D2-0.4,1.55,1.55,5.6,mat='wall',seg=8); s.cone(W2-0.4,D2-0.4,1.85,5.6,7.6,mat='roof',seg=8)  # octagonal SE turret
    s.win(F,0.94,0.95,2.2,4.6)
    s.steps(F,0.5,w=2.2,top=0.8,n=4)
    # Stage 5 fix: stone-column porch wraps 3/4 around house
    for sx in (-1,1):
        s.box(min(sx*W2,sx*(W2+2.0)),max(sx*W2,sx*(W2+2.0)),-D2+2.5,D2+2.0,0.55,0.8,mat='trim')
        s.roof_shed_u(min(sx*W2,sx*(W2+2.2)),max(sx*W2,sx*(W2+2.2)),-D2+2.3,D2+2.2,3.55 if sx>0 else 4.15,4.15 if sx>0 else 3.55,over=0.15)
        for i in range(5):
            v=-D2+3.2+i*(D-1.2)/4; s.column(sx*(W2+1.8),v,0.8,3.6,0.2,mat='accent')  # stone columns
        s.rail(((sx*(W2+1.95),-D2+2.8),(sx*(W2+1.95),D2+1.9)),0.8,1.65,n=11)  # cut-wood rails
    for t in (0.22,0.5,0.78): s.win(F,t,1.35,1.9,3.6)  # triplet/6/1 rhythm
    for sx in (-1,1): s.box(sx*2.2-0.55,sx*2.2+0.55,D2,D2+0.16,4.55,4.85,mat='accent')  # vent slots under gable
    s.band(-W2,W2,-D2,D2,0,1.55,mat='accent',off=0.14)  # uncoursed rock basement, stronger
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 5.4m/total 8.0m from nomination form stories + photo proportion; Overture height 4.687564373016357 not relied on.",photo_credit="NRHP nomination Photos PDF / inventory form")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
