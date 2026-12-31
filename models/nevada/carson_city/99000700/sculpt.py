#!/usr/bin/env python3
"""Adams House (990 N. Minnesota St., Carson City).
Evidence: Adams House, 990 N Minnesota (1922-23). NPS Text Section 7 + Photos viewed. Modest 1500 sq ft Craftsman bungalow, rectangular front-gabled, definitive Craftsman porch E facade, perimeter stone foundation shallow crawl, horizontal tongue-and-groove siding, small wood shingles gable ends under eaves/porch, medium-pitched wood-shingle roof wide eaves exposed beams, small brick chimney just below peak S roof, gabled front porch projecting brackets two tapered pillars four steps, concrete porch floor low wood railing, shingled piers, front two pairs 1/1 double-hung, sides 2/2, rear small vertical 1/1 + door transom, front door six small panes top.
MATCH: REASSIGNED to named 020d4095 'Adams House' (169 m2, 17.7x10.2 m, 46.5 m from NRHP point) by name/address/size (1500 sq ft + porch); top db093af4/5603481c are ML fragments S at point, rejected. Flagged.
Frame u at 0 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="99000700"; NAME="Adams House"; GERS="020d4095-3257-4e10-a8d6-6c33ff42d7b7"
ANG=0; EAVE=3.6; TOTAL=6.4
WALL=[0.84, 0.78, 0.66, 1]; ROOF=[0.44, 0.39, 0.33, 1]; ACCENT=[0.36, 0.3, 0.24, 1]; TEXTURE="clapboard"
ANCHOR=(-119.770562725,39.169663225)
FOOTPRINTS=[
 {'gersId': '020d4095-3257-4e10-a8d6-6c33ff42d7b7', 'version': 2, 'outline': [[-119.7705204, 39.1697076], [-119.7707048, 39.1697098], [-119.7707066, 39.1696202], [-119.7705222, 39.1696179], [-119.7705219, 39.1696354], [-119.7705032, 39.1696351], [-119.770502, 39.1696898], [-119.7705207, 39.16969], [-119.7705204, 39.1697076]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000009000000a7b9cb3450f15dc0fbf087fab8954340b2b7393a53f15dc0c567fc0cb9954340ed73c64153f15dc0d8de5d1db6954340e375583c50f15dc079a8120ab69543408456163b50f15dc0379fdf9cb6954340a75da7ec4ff15dc079605b9ab69543402ae09ee74ff15dc07ebb3665b895434007d90d3650f15dc0a83ae466b8954340a7b9cb3450f15dc0fbf087fab8954340",-119.770562725,39.169663225)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(p,q,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win((p,q),t,w,h0,h1,kind)
    # Stage 5: porch gable rebuilt narrower/lower than main gable, tapered
    # pillars on shingled piers, brackets, gable shingles, exposed beams,
    # side 2/2 rhythm. Footprint x -12.4..5.2: house shifted W, porch E.
    s.box(-12.6,5.4,-5.4,5.4,0,0.55,mat='trim')
    s.walls(-12.3,1.8,-5.0,5.0,0.55,3.6)
    s.roof_gable(-12.3,1.8,-5.0,5.0,3.6,6.4,axis='u',over=0.8)
    # Gable-end shingles: horizontal trim strips on E/W gable triangles
    for x in (1.82,-12.32):
        for i,h in enumerate((4.0,4.55,5.1,5.65)):
            wdt=4.6-0.95*i; s.box(x-0.06,x+0.06,-wdt,wdt,h,h+0.16,mat='accent')
    # Wide eaves exposed beams (rafter tails) N/S
    for sgn in (-1,1):
        for i in range(13):
            x=-11.8+1.12*i; s.box(x-0.09,x+0.09,sgn*4.95,sgn*5.55,3.30,3.48,mat='accent')
    # Front porch E: floor, shingled piers, tapered pillars, gable, brackets
    s.box(1.8,5.3,-4.3,4.3,0.3,0.58,mat='trim')
    for v in (-3.55,3.55):
        s.box(4.55,5.3,v-0.55,v+0.55,0.58,1.55,mat='accent')  # shingled pier
        for h in (0.85,1.15): s.box(4.5,5.35,v-0.58,v+0.58,h,h+0.1,mat='trim')
        s.box(4.72,5.18,v-0.36,v+0.36,1.55,2.35,mat='trim')  # tapered pillar (stepped)
        s.box(4.8,5.1,v-0.28,v+0.28,2.35,3.25,mat='trim')
        s.box(4.55,5.35,v-0.45,v+0.45,3.25,3.45,mat='accent')  # capital/bracket block
    s.roof_gable(1.8,5.45,-4.35,4.35,3.45,5.05,axis='u',over=0.5)
    for i,h in enumerate((3.75,4.2,4.65)):
        wdt=3.7-0.85*i; s.box(5.42,5.54,-wdt,wdt,h,h+0.14,mat='accent')  # porch gable shingles
    s.brackets(((5.55,-4.35),(5.55,4.35)),3.42,n=9)
    s.rail(((4.95,-3.55),(4.95,-1.3)),0.58,1.45,n=5); s.rail(((4.95,1.3),(4.95,3.55)),0.58,1.45,n=5)
    s.steps(((5.45,-4.35),(5.45,4.35)),0.5,w=2.4,top=0.58,n=4)
    W((1.8,-5),(1.8,5),[0.5],1.2,0.65,3.2,'door')
    W((1.8,-5),(1.8,5),[0.15,0.29,0.71,0.85],0.85,1.25,3.1)
    for sgn in (-1,1):
        seg=((-11.8,sgn*5),(1.2,sgn*5)) if sgn<0 else ((1.2,sgn*5),(-11.8,sgn*5))
        W(seg[0],seg[1],[0.14,0.38,0.62,0.86],1.0,1.25,3.1)
        for t in (0.14,0.38,0.62,0.86):
            x=-11.8+13*t if sgn<0 else 1.2-13*t
            s.box(x-0.035,x+0.035,sgn*5.02,sgn*5.14,1.25,3.1,mat='trim')
    W((-12.3,5),(-12.3,-5),[0.28,0.72],0.75,1.3,3.0)
    W((-12.3,5),(-12.3,-5),[0.5],1.05,0.65,3.0,'door')
    s.chimney(-5.5,-2.2,5.1,6.85,0.7,mat='accent')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.6 m / ridge 6.4 m bungalow photo proportion; candidate Overture 5.10 m ML between.",photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
