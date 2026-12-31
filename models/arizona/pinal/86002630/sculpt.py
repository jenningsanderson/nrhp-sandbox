#!/usr/bin/env python3
"""Littlefield, Inez and Davis, Bea, House (86002630), 1913 Elizabeth St., Florence.
Evidence read/viewed: c.1924 Bungalow, inventory form in Photos PDF (Text not digitized): 1 story, 30x20 ft, local cobblestone construction (only wholly cobblestone house in Florence), gable roof asbestos shingle, exposed rafters, 6-part wood casements, central glazed entry, rubble veranda, rubble cobblestone foundation. Photo: front cross-gable, cobblestone walls and chimney, inset rubble porch.
MATCH: chosen GERS score 35.4 dist 4.6m area 127m2 margin 4.6 over next candidate; awaiting judge; footprint 127m2 vs 30x20ft (56m2) inventory block - includes veranda/additions or ML overreach, footprintProblem likely too-big.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 0.5deg, modelled extent 15.0x8.4m, front -v.
Openings are placed on modelled sub-rectangle walls, never on a bounding box.
Stage 5 fix (az4-3): shrank 127 m2 outline to documented 30x20 ft cobblestone block + front cross-gable bay with gable window, rubble-pier porch, darker cobblestone palette, dense casements. Awaiting re-judge; held flags in README retained where identity/footprint remain in doubt.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="86002630"; NAME="Littlefield, Inez and Davis, Bea, House"; GERS="dee6b67a-3f5c-4023-ab9b-e7754b6bf7a8"
ANG=0.55; EAVE=3.2; TOTAL=5.4; W=9.1; D=8.4
WALL=[0.46, 0.40, 0.34, 1]; ROOF=[0.38, 0.3, 0.24, 1]; ACCENT=[0.18, 0.20, 0.18, 1]; TEXTURE="stone"
ANCHOR=(-111.3861368,33.0273254)
FOOTPRINTS=[
 {'gersId': 'dee6b67a-3f5c-4023-ab9b-e7754b6bf7a8', 'version': 4, 'outline': [[-111.3862168, 33.0272866], [-111.3860559, 33.0272878], [-111.3860567, 33.0273643], [-111.3862177, 33.027363], [-111.3862168, 33.0272866]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000009c4aabc6b7d85bc03c4f97207e834040623bce23b5d85bc0374aa82a7e834040b5392927b5d85bc0fac962ac80834040baa871cab7d85bc06b0f7ba1808340409c4aabc6b7d85bc03c4f97207e834040",-111.3861368,33.0273254)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 5 fix: documented 30x20 ft (9.1x6.1 m) cobblestone block plus
    # front cross-gable projection, not the 127 m2 stretched outline. Front -v.
    s.walls(-4.55,4.55,-1.05,5.05,0,EAVE)  # main block, centroid inside
    s.roof_gable(-4.55,4.55,-1.05,5.05,EAVE,5.0,axis='u',over=0.55)
    s.walls(-2.3,2.3,-3.35,-1.05,0,EAVE)  # front cross-gable bay
    s.roof_gable(-2.3,2.3,-3.35,1.2,EAVE,TOTAL,axis='v',over=0.4)
    s.brackets(((-4.55,-1.05),(4.55,-1.05)),3.15,n=10)  # exposed rafters
    # dense 6-part casements + central glazed entry in the cross-gable bay
    s.win(((-2.3,-3.35),(2.3,-3.35)),0.5,1.3,0.15,2.8,'door')
    for t in (0.18,0.82): s.win(((-2.3,-3.35),(2.3,-3.35)),t,1.05,1.0,2.8)
    s.win(((-2.3,-3.35),(2.3,-3.35)),0.5,0.85,3.85,4.75)  # gable dormer window
    for seg in (((-4.55,-1.05),(-2.3,-1.05)),((2.3,-1.05),(4.55,-1.05))):
        s.win(seg,0.5,1.15,1.0,2.8)
    for t in (0.18,0.42,0.66,0.88): s.win(((-4.55,5.05),(4.55,5.05)),t,1.15,1.0,2.8)
    for t in (0.22,0.52,0.82):
        s.win(((-4.55,-1.05),(-4.55,5.05)),t,1.15,1.0,2.8)
        s.win(((4.55,-1.05),(4.55,5.05)),t,1.15,1.0,2.8)
    # inset rubble porch flanking the bay: cobblestone piers + shed roof
    s.box(-4.55,4.55,-4.35,-3.35,0,0.35,mat='wall')
    for u in (-4.25,-2.55,2.55,4.25): s.box(u-0.3,u+0.3,-4.35,-3.75,0.35,2.7,mat='wall')
    s.roof_shed_v(-4.7,4.7,-4.5,-3.25,2.7,3.05,over=0.1)
    s.chimney(4.35,2.0,3.6,6.1,0.85,mat='wall')  # cobblestone chimney at gable end
    s.steps(((-2.3,-4.35),(2.3,-4.35)),0.5,w=1.9,top=0.35,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.2m/total 5.6m from nomination form, photo proportion and Overture height 3.7656431198120117.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
