#!/usr/bin/env python3
"""La Grange (74000601). Evidence: NPS Text Sec.7 + Photos p.1 viewed. Federal brick manor, five-bay centre-hall, Flemish-bond south facade, box cornice, stone foundation, arched entry with semicircular light under later one-story Roman Doric portico, rear (north) attached dependencies raised to 2.5-storey gabled wings (west smokehouse 2 bays, east kitchen 4 bays centre chimney), enclosed modern connector. MATCH top, exact name, point-in-footprint, score 115. Footprint main+portico protrusion south+NE dependency block read directly; west dependency is subsumed in connector notch (flagged). Anchor unverified.
Frame u at 5 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean (closing vertex included), never the NRHP point. Bespoke, no generator."""
import math, sys
from pathlib import Path
REF="74000601"; NAME="La Grange"; GERS="80c3441c-7de0-4c90-a9fc-e638f1f84bda"
ANG=5; EAVE=6.4; TOTAL=9.2
WALL=[0.82, 0.78, 0.7, 1]; ROOF=[0.22, 0.21, 0.23, 1]; ACCENT=[0.1, 0.11, 0.12, 1]; TEXTURE="brick"
ANCHOR=(-75.7484107117647, 39.60621059411765)
FOOTPRINTS=[
 {'gersId': '80c3441c-7de0-4c90-a9fc-e638f1f84bda', 'version': 2, 'outline': [[-75.7484459, 39.60624], [-75.7485156, 39.6062348], [-75.7485062, 39.6061522], [-75.7484405, 39.6061563], [-75.7484351, 39.6061305], [-75.7483868, 39.6061356], [-75.7483895, 39.6061604], [-75.7483332, 39.6061625], [-75.7483412, 39.6062183], [-75.748312, 39.6062208], [-75.7483265, 39.606303], [-75.748411, 39.6062968], [-75.7484029, 39.6062462], [-75.7484244, 39.6062431], [-75.7484233, 39.6062208], [-75.7484421, 39.6062188], [-75.7484459, 39.60624]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("01030000000100000011000000d1d4a189e6ef52c076c3b64599cd4340efa2f9ade7ef52c03bd9171a99cd43409b768c86e7ef52c000b3316596cd43401fa0fb72e6ef52c0d761968796cd43406c6b555ce6ef52c0d74d29af95cd434085b0bf91e5ef52c07e78f1d995cd4340deca129de5ef52c0ad10fba996cd4340b520efb0e4ef52c0e3c798bb96cd4340f60f7dd2e4ef52c04d5eae8f98cd434014cd0358e4ef52c0d613a7a498cd4340bb0ed594e4ef52c0bc3b32569bcd4340de3d40f7e5ef52c0b1d52f229bcd4340d2ee46d5e5ef52c08229b97999cd4340d261742fe6ef52c07cf6b75f99cd43401f44d72ae6ef52c0d613a7a498cd4340c69cb179e6ef52c0351ce09398cd4340d1d4a189e6ef52c076c3b64599cd4340",-75.7484107117647,39.60621059411765)
T,_th=uv_transform(ANG)

def massing(s):
    s.walls(-8.9,6.0,-5.5,3.7,0,6.4); s.roof_gable(-8.9,6.0,-5.5,3.7,6.4,9.2,axis="u",over=0.35)
    s.walls(0.8,8.0,0.6,9.7,0,5.8); s.roof_gable(0.8,8.0,0.6,9.7,5.8,8.4,axis="v",over=0.35)
    s.walls(-2.8,0.8,1.4,4.1,0,4.2); s.roof_shed_u(-2.8,0.8,1.4,4.1,4.6,4.2,over=0.2)
    s.box(-3.1,1.3,-8.5,-5.4,3.55,3.75,mat='trim'); s.roof_gable(-3.1,1.3,-8.5,-5.4,3.75,4.75,axis="v",over=0.18)
def openings(s):
    W=lambda p,q,ts,w,h0,h1,k="rect": [s.win((p,q),t,w,h0,h1,k) for t in ts]
    for u in (-6.9,-3.9,2.1,5.1):
        s.win(((u-0.6,-5.5),(u+0.6,-5.5)),0.5,1.1,0.85,3.05); s.win(((u-0.6,-5.5),(u+0.6,-5.5)),0.5,1.1,3.95,5.95)
        for h0,h1 in ((0.85,3.05),(3.95,5.95)):
            s.box(u-1.05,u-0.62,-5.72,-5.5,h0,h1,mat='accent'); s.box(u+0.62,u+1.05,-5.72,-5.5,h0,h1,mat='accent')
    s.win(((-1.5,-5.5),(-0.3,-5.5)),0.5,1.15,0.1,2.9,"arch"); s.win(((-1.5,-5.5),(-0.3,-5.5)),0.5,1.1,3.95,5.95)
    W((6.0,3.7),(-8.9,3.7),[0.15,0.38,0.62,0.85],1.05,0.9,2.9); W((6.0,3.7),(-8.9,3.7),[0.15,0.38,0.62,0.85],1.05,3.95,5.9)
    W((-8.9,3.7),(-8.9,-5.5),[0.35,0.65],1.0,0.9,2.9); W((-8.9,3.7),(-8.9,-5.5),[0.35,0.65],1.0,3.95,5.9)
    W((8.0,0.6),(8.0,9.7),[0.16,0.40,0.64,0.88],1.0,0.85,2.7); W((8.0,0.6),(8.0,9.7),[0.16,0.40,0.64,0.88],1.0,3.7,5.4)
    W((8.0,9.7),(0.8,9.7),[0.3,0.7],1.0,0.85,2.7); W((8.0,9.7),(0.8,9.7),[0.3,0.7],1.0,3.7,5.4)
    W((0.8,9.7),(0.8,4.1),[0.3,0.7],0.95,0.85,2.7)
def refine(s):
    s.band(-8.9,6.0,-5.5,3.7,6.12,6.4,mat='trim',off=0.12); s.band(0.8,8.0,0.6,9.7,5.55,5.8,mat='trim',off=0.10)
    s.chimney(-8.3,-0.9,8.0,10.0,w=0.95); s.chimney(5.4,-0.9,8.0,10.0,w=0.95); s.chimney(4.4,5.15,7.4,9.3,w=0.95)
    for u in (-2.85,-1.55,-0.25,1.05): s.column(u,-8.25,0.25,3.55,0.13)
    s.box(-3.1,1.3,-8.5,-5.4,0,0.25,mat='trim'); s.steps(((-3.0,-8.5),(1.2,-8.5)),0.5,w=2.4,top=0.28,n=2)

def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Main eave 6.4/ridge 9.2 m (two-storey five-bay, Photo); dependency eave 5.8/ridge 8.4; Overture height 4.44 m below eave, not used.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
