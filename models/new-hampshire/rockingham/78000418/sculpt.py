#!/usr/bin/env python3
"""Stone School (78000418), Granite St., Newmarket.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (text+photos, cache-rockingham-5).
1841 rectangular random-rubble stone school approx 35x70ft into Zion's Hill (rear three stories, sides/front two), granite quoins, granite belt course/lintels, double window front gable over entrance semi-circular relieving arch, 6/6 sash, two-stage corbelled cornice returns, rake extension, two chimneys, granite steps, small wooden front vestibule, south side door, north fire escape, asphalt roof. Photos: south long side 4 bays, NW/NE corners, white vestibule at gable front.
MATCH: confident reassignment: REJECTED top 3fe1fd7a 'Stone Church' 366.0m2 (Universalist meeting house, text distinguishes it); chosen ae38cb1f named 'Stone School Museum' 129.2m2 score47.4 dist12.0. Footprint 16.6x8.7m narrower/shorter than text 70x35ft - modelled to footprint, flagged.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at -26deg.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="78000418"; NAME="Stone School"; GERS="ae38cb1f-8166-44fc-b8ab-7dea7d8f4e95"
ANG=-26; EAVE=7.0; TOTAL=9.8
WALL=[0.55, 0.5, 0.44, 1]; ROOF=[0.3, 0.29, 0.28, 1]; ACCENT=[0.78, 0.75, 0.68, 1]; TEXTURE="stone"
ANCHOR=(-70.937843350,43.079082900)
FOOTPRINTS=[
 {'gersId': 'ae38cb1f-8166-44fc-b8ab-7dea7d8f4e95', 'version': 2, 'outline': [[-70.937939, 43.0791629], [-70.9379863, 43.0790928], [-70.9378416, 43.0790407], [-70.9378321, 43.0790549], [-70.937794, 43.0790411], [-70.9377701, 43.0790765], [-70.9377988, 43.0790868], [-70.9377849, 43.0791075], [-70.937939, 43.0791629]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000900000026a94c3107bc51c03c478902228a454026a6b0f707bc51c0aeac7eb61f8a45400335c69805bc51c0c7c672011e8a4540e5a8ed7005bc51c0560b91781e8a4540a41820d104bc51c01ac5cd041e8a4540aaaae16c04bc51c0eab0c22d1f8a4540980e42e504bc51c0ccc529841f8a4540b00bf5aa04bc51c025afce31208a454026a94c3107bc51c03c478902228a4540",-70.937843350,43.079082900)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 5: modelled at documented ~70x35ft (21.3x10.7m) rather
    # than the too-small footprint (13.1m main): main 18x10m + small
    # wooden vestibule = 20.2m overall; scale/footprint discrepancy
    # held, not hidden (see README). Hillside rear third story,
    # south door+hood, north fire escape, granite quoins as blocks.
    s.walls(-13.5,4.5,-5,5,0,7.0); s.roof_gable(-13.5,4.5,-5,5,7.0,9.8,axis='u',over=0.3)
    s.walls(4.5,6.7,-1.6,1.6,0,3.0,mat='trim'); s.roof_shed_u(4.5,6.7,-1.6,1.6,3.5,2.9,over=0.2)
    # exposed rear (north) lower story into Zion's Hill
    s.walls(-13.5,4.5,5,5.45,0,2.3)
    F=((-13.5,-5),(4.5,-5)); Bk=((4.5,5.45),(-13.5,5.45)); Lf=((-13.5,5),(-13.5,-5)); Rt=((4.5,-5),(4.5,5))
    for t in (0.12,0.32,0.68,0.88):
        s.win(F,t,0.95,1.0,3.0); s.win(F,t,0.95,4.1,6.2)
    s.win(F,0.5,1.05,0.5,2.9,'door'); s.win(F,0.5,0.95,4.1,6.2)  # south side door
    s.box(-5.35,-3.65,-5.85,-5,3.05,3.28,mat='trim')  # door hood
    s.column(-5.15,-5.65,0.5,3.05,0.08); s.column(-3.85,-5.65,0.5,3.05,0.08)
    for t in (0.14,0.38,0.62,0.86):
        s.win(Bk,t,0.9,0.45,1.95)  # third (hillside) story
        s.win(((4.5,5),(-13.5,5)),t,0.95,2.9,5.0); s.win(((4.5,5),(-13.5,5)),t,0.85,5.35,6.75)
    for t in (0.25,0.75): s.win(Lf,t,0.9,1.0,3.0); s.win(Lf,t,0.9,4.1,6.2)
    # double gable window under relieving arch, over vestibule entrance
    s.win(Rt,0.42,0.72,4.1,6.2,'arch'); s.win(Rt,0.58,0.72,4.1,6.2,'arch')
    s.win(((6.7,-1.6),(6.7,1.6)),0.5,1.1,0.4,2.7,'door')
    for t in (0.3,0.7): s.win(((4.5,1.6),(6.7,1.6)),t,0.6,1.0,2.4)
    s.band(-13.5,4.5,-5,5,6.6,7.0,mat='accent',off=0.12); s.band(-13.5,4.5,-5,5,2.9,3.2,mat='accent',off=0.08)
    # granite quoins: alternating corner blocks, not pale piers
    for cu,cv in ((-13.5,-5),(-13.5,5),(4.5,-5),(4.5,5)):
        for i in range(8):
            w=0.62 if i%2==0 else 0.42
            s.box(cu-w/2,cu+w/2,cv-w/2,cv+w/2,0.15+i*0.85,0.85+i*0.85,mat='accent')
    # north fire escape: two platforms, rails, stepped stair
    for h in (2.55,5.15):
        s.box(-3.2,0.2,5.45,6.35,h,h+0.14,mat='roof')
        s.rail(((-3.2,6.3),(0.2,6.3)),h+0.14,h+1.05,n=8)
    for i in range(6):
        s.box(-3.1+i*0.52,-2.62+i*0.52,5.6,6.2,2.75+i*0.42,2.9+i*0.42,mat='roof')
    s.chimney(-12.2,0,8.4,10.8,w=0.9,mat='wall'); s.chimney(3.2,0,8.4,10.8,w=0.9,mat='wall')
    s.steps(((6.7,-1.6),(6.7,1.6)),0.5,w=1.8,top=0.4,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.0m/total 9.8m from nomination form/storeys + photo proportion; no Overture height used.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
