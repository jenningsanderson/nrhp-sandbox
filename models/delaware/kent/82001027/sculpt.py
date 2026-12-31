#!/usr/bin/env python3
"""Peterson and Mustard's Hermitage Farm (Road 325, Smyrna vicinity). Evidence: NPS Text Sec.7 + Photos 1-5 viewed (SE oblique, entry detail, north oblique; outbuildings NOT modelled). Ca.1863 two-story frame Italianate-eclectic 'peach house': ell plan, 3-bay main block + long service wing right rear, very low-pitched roofs hipped in front/gabled on wing, deep bracketed eaves, 4/4 sash (narrow casement pair centre 2nd story), shallow-arched 2nd-story surrounds to frieze, corner pilasters, small centred low portico on two pairs squared Tuscan posts, Greek Revival entry sidelights/transom double doors, 6/6 wing windows, screened shed porch south side of wing. MATCH top exact-name polygon-overlap score 55 dist 102.3m (polygon) area 212.1. Frame u NE, v NW; main block v -8.38..-1.97 u -4.5..8.32, wing v -1.97..11.33 u -1.5..8.2; facade south v=-8.38. Anchor unverified."""
import math, sys
from pathlib import Path
REF="82001027"; NAME="Peterson and Mustard's Hermitage Farm"; GERS="b11b41fd-9eac-4358-88a7-a3594aa8f51f"
ANG=25.4; EAVE=6.8; TOTAL=7.9
WALL=[0.88, 0.85, 0.78, 1]; ROOF=[0.36, 0.35, 0.33, 1]; ACCENT=[0.16, 0.19, 0.24, 1]; TEXTURE="clapboard"
ANCHOR=(-75.56948074285715, 39.29129471428571)
FOOTPRINTS=[
 {'gersId': 'b11b41fd-9eac-4358-88a7-a3594aa8f51f', 'version': 2, 'outline': [[-75.5695185, 39.291261], [-75.5694862, 39.2912088], [-75.5693519, 39.2912586], [-75.5694513, 39.2914191], [-75.5695529, 39.2913814], [-75.5694859, 39.2912731], [-75.5695185, 39.291261]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("01030000000100000007000000e3fdb8fd72e452c0d5cc5a0a48a543407e213f7672e452c05927785446a54340979af34270e452c0e1d638f647a543408a8adde371e452c002f797384da54340e3b5018e73e452c0d3d457fc4ba543401f02fd7472e452c02e5adb6f48a54340e3fdb8fd72e452c0d5cc5a0a48a54340",-75.56948074285715,39.29129471428571)
T,_th=uv_transform(ANG)

def massing(s):
    s.box(-4.5,8.32,-8.38,-1.97,0,0.4,mat='trim'); s.box(-1.5,8.2,-1.97,11.33,0,0.4,mat='trim')
    s.walls(-4.5,8.32,-8.38,-1.97,0,6.8)  # 3-bay main block
    s.roof_hip(-4.5,8.32,-8.38,-1.97,6.8,7.45,inset=3.4,over=0.55)  # near-flat peach-house hip, deep eaves (Photos 1,3)
    s.walls(-1.5,8.2,-1.97,11.33,0,6.2)   # long service wing, right rear
    s.roof_gable(-1.5,8.2,-1.97,11.33,6.2,6.95,axis="v",over=0.45)  # very low-pitched wing gable
    # centred portico, low hip roof on paired squared posts
    s.box(-0.4,4.2,-10.1,-8.38,0,0.35,mat='trim')
    s.box(-0.55,4.35,-10.25,-8.3,3.35,3.62,mat='trim')  # flat entablature
    s.box(-0.62,4.42,-10.32,-8.28,3.62,3.74,mat='roof')  # near-flat cap
    for u in (-0.15,0.35,3.45,3.95): s.column(u,-9.85,0.35,3.35,0.14)
    # screened shed porch along south side of wing (east face in frame)
    s.box(8.2,9.3,0.5,9.5,0,0.3,mat='trim')
    s.box(8.15,9.45,0.4,9.6,2.95,3.12,mat='roof')  # single flat shed slab, no triangular fragments
    s.seg((9.3,0.55),(9.3,9.45),0.35,2.92,mat='accent')  # screening
    for v in (0.8,3.5,6.2,9.2): s.column(9.15,v,0.3,2.95,0.09)
def openings(s):
    s.win(((1.0,-8.38),(2.8,-8.38)),0.5,1.55,0.15,2.9,"door")  # double doors + sidelights
    for u in (-2.6,6.4):
        s.win(((u-0.55,-8.38),(u+0.55,-8.38)),0.5,1.0,0.9,2.9); s.win(((u-0.55,-8.38),(u+0.55,-8.38)),0.5,1.0,4.0,6.15,"arch")
    for u in (1.45,2.35): s.win(((u-0.28,-8.38),(u+0.28,-8.38)),0.5,0.5,4.0,6.15,"arch")  # casement pair
    for v in (-6.5,-3.8):  # main block west side
        s.win(((-4.5,v+0.55),(-4.5,v-0.55)),0.5,1.0,0.9,2.9); s.win(((-4.5,v+0.55),(-4.5,v-0.55)),0.5,1.0,4.0,6.0)
    for v in (1.5,4.5,7.5,10.0):  # wing east (porch side) 6/6 + doors
        s.win(((8.2,v-0.5),(8.2,v+0.5)),0.5,0.9,0.9,2.7); s.win(((8.2,v-0.5),(8.2,v+0.5)),0.5,0.9,3.8,5.7)
    for v in (1.5,5.0,8.5):  # wing west
        s.win(((-1.5,v+0.5),(-1.5,v-0.5)),0.5,0.9,0.9,2.7); s.win(((-1.5,v+0.5),(-1.5,v-0.5)),0.5,0.9,3.8,5.7)
    for u in (1.0,4.5): s.win(((u+0.5,11.33),(u-0.5,11.33)),0.5,0.9,0.9,2.7)
def refine(s):
    s.band(-4.5,8.32,-8.38,-1.97,6.35,6.8,mat='trim',off=0.12)  # elaborate bracketed cornice
    s.brackets(((-4.5,-8.45),(8.32,-8.45)),6.45,n=16)
    s.band(-1.5,8.2,-1.97,11.33,5.85,6.2,mat='trim',off=0.09)
    for u,v in ((-4.5,-8.38),(8.32,-8.38)): s.box(u-0.16,u+0.16,v-0.16,v+0.16,0.4,6.8,mat='trim')  # corner pilasters
    s.chimney(6.8,0.5,6.9,7.9,w=0.7,mat='wall'); s.chimney(3.2,9.8,6.6,7.5,w=0.65,mat='wall')
    s.steps(((0.6,-10.1),(3.2,-10.1)),0.5,w=2.6,top=0.35,n=2)

def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Stage 5: main eave 6.8/near-flat hip top 7.45m, wing ridge 6.95m, wide flat 4-column portico, screened wing porch under one flat slab, per Photos 1-3; Overture height 4.79m below eave, not used.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
