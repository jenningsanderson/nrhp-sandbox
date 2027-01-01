#!/usr/bin/env python3
"""Cunningham-Coleman House (84001119), SE of Wadley, Wadley.
Evidence: NPS nomination Section 7 read, Photos 1-4 viewed. Raised white weatherboard Sand Hills cottage on 4ft brick piers, recessed full-front hexastyle Doric verandah, wide stair, boxed cornice, trabeated centre entrance, 6/6 windows, dark louvered shutters, paired interior chimneys, faces south (-v). MATCH: score 37.4 dist 2.6m sole candidate. Frame u at 5deg, front -v.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="84001119"; NAME="Cunningham-Coleman House"; GERS="fd838b79-9282-4cb9-8f78-a0092b656d48"
ANG=5; EAVE=6.4; TOTAL=9.6
WALL=[0.93, 0.92, 0.88, 1]; ROOF=[0.3, 0.3, 0.32, 1]; ACCENT=[0.12, 0.14, 0.13, 1]; TEXTURE="wood"
ANCHOR=(-82.34544790,32.84583055)
FOOTPRINTS=[
 {'gersId': 'fd838b79-9282-4cb9-8f78-a0092b656d48', 'version': 4, 'outline': [[-82.3455434, 32.8458886], [-82.3455294, 32.845759], [-82.3453524, 32.8457725], [-82.3453664, 32.8459021], [-82.3455434, 32.8458886]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000509610621d9654c09587e013466c40409e3358271d9654c01aa6b6d4416c404016e6f3401a9654c097adf545426c4040c948ac7b1a9654c0128f1f85466c4040509610621d9654c09587e013466c4040",-82.34544790,32.84583055)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: raised massing -- piers, house block behind recessed verandah, gable roof
    for u in (-7.6,-3.8,0,3.8,7.6):
        for v in (-6.8,-3.2,1.5,6.8):
            s.box(u-0.30,u+0.30,v-0.30,v+0.30,0,1.25,mat='trim')  # stuccoed brick piers, light + slimmer (stage-5)
    s.box(-8.3,8.3,-7.2,7.2,1.15,1.4,mat='trim')  # raised floor / verandah deck
    s.walls(-8.3,8.3,-3.2,7.2,1.4,EAVE)
    s.roof_gable(-8.3,8.3,-3.2,7.2,EAVE,TOTAL,axis='u',over=0.45)
    s.box(-8.3,8.3,-7.2,-3.2,5.9,6.15,mat='roof')  # verandah shed roof under main eave
    # Stage 2: openings -- centre trabeated door, 6/6 windows, dark shutters
    F=((-8.3,-3.2),(8.3,-3.2)); Bk=((8.3,7.2),(-8.3,7.2))
    Lf=((-8.3,7.2),(-8.3,-3.2)); Rt=((8.3,-3.2),(8.3,7.2))
    s.win(F,0.5,1.5,1.4,4.3,'door')
    for t in (0.14,0.32,0.68,0.86):
        s.win(F,t,1.05,2.0,4.6)
        u=-8.3+16.6*t
        s.box(u-0.95,u-0.6,-3.38,-3.24,2.0,4.6,mat='accent')
        s.box(u+0.6,u+0.95,-3.38,-3.24,2.0,4.6,mat='accent')
    for seg in (Lf,Rt):
        for t in (0.25,0.55,0.85):
            s.win(seg,t,1.0,2.0,4.6)
    s.win(Bk,0.5,1.3,1.4,4.1,'door')
    for t in (0.2,0.8):
        s.win(Bk,t,1.0,2.0,4.6)
    for t in (0.3,0.7):  # small upper gable-end windows
        s.win(Lf,t,0.8,5.0,6.1); s.win(Rt,t,0.8,5.0,6.1)
    # Stage 3: hexastyle Doric verandah, railing, wide stair, cornice/frieze, chimneys
    for u in (-7.7,-4.65,-1.55,1.55,4.65,7.7):
        s.column(u,-6.9,1.4,5.9,0.17)
    s.box(-8.3,8.3,-7.25,-6.55,5.55,5.95,mat='trim')  # verandah entablature
    s.rail(((-8.1,-6.9),(-1.7,-6.9)),1.45,2.35,n=13)
    s.rail(((1.7,-6.9),(8.1,-6.9)),1.45,2.35,n=13)
    s.steps(((-8.3,-7.2),(8.3,-7.2)),0.5,w=3.2,top=1.4,n=6)  # wide front stair
    s.band(-8.3,8.3,-3.2,7.2,5.95,6.4,mat='trim',off=0.08)  # boxed cornice + blind frieze
    s.box(-1.25,1.25,-3.42,-3.2,4.3,4.75,mat='trim')  # entrance entablature
    for u in (-3.6,3.6):
        s.chimney(u,2.0,8.2,10.1,0.85,mat='accent')  # symmetrical interior chimneys
    # Stage 5 fix: screened rear porch (Photo 3; 1982 rear porch in text)
    s.box(-3.2,3.2,7.2,9.6,1.15,1.4,mat='trim')  # rear porch deck
    for u in (-3.0,0,3.0): s.column(u,9.4,1.4,4.35,0.11)
    s.box(-3.2,3.2,9.32,9.48,1.9,4.35,mat='accent')  # rear screen panel
    s.box(-3.28,-3.12,7.2,9.48,1.9,4.35,mat='accent'); s.box(3.12,3.28,7.2,9.48,1.9,4.35,mat='accent')
    s.roof_shed_v(-3.4,3.4,7.0,9.8,4.75,4.35,over=0.15)
    s.steps(((-3.2,9.6),(3.2,9.6)),0.5,w=1.8,top=1.4,n=5)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave/total heights from nomination form, story count and photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Text/Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
