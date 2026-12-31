#!/usr/bin/env python3
"""Hotel Bunyan (100012120), 211 Main Street, Fowler.
Evidence: 1906 hotel (period of significance 1906-1921, listed 2025-08-12), two-story white clapboard building with wide wraparound front porch on white columns and upper cornice, per City of Fowler / KSN restoration photo summaries found by web search. NPS nomination Text/Photos PDFs return placeholder (not digitized); Kansas SHPO minutes confirm owners/criterion only. Mapillary: no panoramas within 300 m. Roof form, bay count and porch orientation are INFERENCE flagged in README.
MATCH: point-in-footprint 950c069d score 90.0, dist 0.0 m, 348.4 m2, L-shaped 22.3x18.0 m (south main block + NE wing, NW notch), Overture height 5.95 m. Anchor=footprint ring vertex-mean. Frame u=east, v=north; porch placed on south+east (inferred front).
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="100012120"; NAME="Hotel Bunyan"; GERS="950c069d-3604-4337-b464-56a38a165d3e"
ANG=0.8; EAVE=6.9; TOTAL=9.3
WALL=[0.92, 0.9, 0.85, 1]; ROOF=[0.35, 0.33, 0.32, 1]; ACCENT=[0.2, 0.24, 0.3, 1]; TEXTURE="siding"
ANCHOR=(-100.19585343,37.37964198)
FOOTPRINTS=[
 {'gersId': '950c069d-3604-4337-b464-56a38a165d3e', 'version': 4, 'outline': [[-100.1958127, 37.3797036], [-100.1958122, 37.3796802], [-100.1959999, 37.3796777], [-100.1959971, 37.3795414], [-100.1957477, 37.3795446], [-100.195751, 37.3797044], [-100.1958127, 37.3797036]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000070000000ea9fd31880c59c03416a8209ab042401acae42f880c59c029f85c5c99b042403c212a438b0c59c0a042644799b0424018a76b378b0c59c0313d06d094b042401a715c21870c59c0cc2fdeea94b0424032ca332f870c59c0db125e279ab042400ea9fd31880c59c03416a8209ab04240",-100.19585343,37.37964198)
T,_th=uv_transform(ANG)
U0,U1,V0,V1=-12.7,9.3,-10.9,4.0
Sf=((U1,V0),(U0,V0)); Nf=((U0,V1),(3.6,V1)); Wf=((U0,V0),(U0,V1)); Ef=((U1,6.9),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: massing - south main block + NE wing (L footprint), hip roof inferred
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.walls(3.6,9.1,4.0,6.9,0,EAVE,sides='NEW')
    s.roof_hip(U0,U1,V0,V1,EAVE,TOTAL,4.2,over=0.35)
    s.roof_hip(3.6,9.1,4.0,6.9,EAVE,8.6,2.0,over=0.3)
    # Stage 2: regular hotel fenestration (inferred bay rhythm, flagged)
    for i in range(7):
        u=-10.2+i*3.1; seg=((u+1.4,V0),(u-1.4,V0))
        if i!=3: s.win(seg,0.5,1.05,1.0,2.9)
        s.win(seg,0.5,1.05,4.15,6.15)
    s.win(Sf,(U1-(-1.0))/(U1-U0),1.7,0.15,2.95,'door')  # central south entrance under porch
    for i in range(4):
        v=-8.2+i*3.6; seg=((U1,v+1.6),(U1,v-1.6))
        s.win(seg,0.5,1.0,1.0,2.9); s.win(seg,0.5,1.0,4.15,6.15)
        seg=((U0,v-1.6),(U0,v+1.6)); s.win(seg,0.5,1.0,1.0,2.9); s.win(seg,0.5,1.0,4.15,6.15)
    for u in (-9.0,-5.5,-2.0,1.0):
        seg=((u-1.4,V1),(u+1.4,V1)); s.win(seg,0.5,1.0,1.0,2.9); s.win(seg,0.5,1.0,4.15,6.15)
    for u in (5.2,7.6):
        seg=((u-1.1,6.9),(u+1.1,6.9)); s.win(seg,0.5,1.0,4.15,6.15)
    # Stage 3: wraparound porch (south+east, white columns), cornice, foundation, chimney
    s.box(U0,U1+1.9,V0-1.9,V0,3.25,3.5,mat='roof')  # south porch roof
    s.box(U1,U1+1.9,V0,3.5,3.25,3.5,mat='roof')  # east wrap
    s.box(U0,U1+1.9,V0-1.9,V0,0,0.28,mat='trim')  # porch deck
    s.box(U1,U1+1.9,V0,3.5,0,0.28,mat='trim')
    for i in range(8): s.column(U0+0.5+i*3.05,V0-1.65,0.28,3.25,0.13,mat='trim')
    for i in range(5): s.column(U1+1.65,V0+0.6+i*3.4,0.28,3.25,0.13,mat='trim')
    s.band(U0,U1,V0,V1,6.55,6.9,mat='trim',off=0.14)  # upper cornice
    s.band(U0,U1,V0,V1,0,0.5,mat='trim',off=0.07)  # foundation (neutral)
    # Fix round: invented chimney REMOVED (no nomination evidence for it).
    s.steps(Sf,(U1-(-1.0))/(U1-U0),w=2.6,top=0.3,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.9m/total 9.3m: two storeys, Overture height 5.95m as lower bound; roof pitch inferred, flagged.",photo_credit="NRHP nomination (see README evidence note)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
