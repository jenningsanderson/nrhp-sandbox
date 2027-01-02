#!/usr/bin/env python3
"""Immanuel Lutheran Church (88000022), South Dakota tranche C. Nomination Section 7 read + photos viewed where digitized (see README); held pending judge. No generic generator, no photo textures."""
FOOTPRINTS=[
 {'gersId': '4f59ad15-5cc2-4761-8018-8d8f78b4656c', 'version': 4, 'outline': [[-100.7268268, 44.0958058], [-100.7266542, 44.0958044], [-100.726653, 44.0958776], [-100.7268257, 44.095879], [-100.7268268, 44.0958058]]},
]
import math, sys
from pathlib import Path
REF="88000022"; NAME="Immanuel Lutheran Church"
GERS="4f59ad15-5cc2-4761-8018-8d8f78b4656c"
ANG=0; EAVE=4.6; TOTAL=10.6
WALL=[0.92, 0.9, 0.85, 1]; ROOF=[0.16, 0.15, 0.15, 1]; ACCENT=[0.18,0.2,0.24,1]; TEXTURE="clapboard"
ANCHOR=(-100.726739925, 44.0958417)
WKB="01030000000100000005000000cef68d54842e59c031e24c5d430c464011209e80812e59c00d688e51430c464094a2957b812e59c0a1359ab7450c46401cd9f04f842e59c0c4af58c3450c4640cef68d54842e59c031e24c5d430c4640"
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization
from manual_lib import Builder
install_panelization(Builder,[True,2.4])
PTS=footprint_from_wkb(WKB,*ANCHOR)
T,_th=uv_transform(ANG)

# Local m: rect x -6.95..6.95 (E-W), y -4.12..4.12. East front tower, nave west.
def build(stage=3):
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.4); s.B.c=s.T(0,0)
    s.walls(-6.9,4.6,-4.05,4.05,0,EAVE,mat="wall")  # nave, clapboard on concrete basement
    s.roof_gable(-6.9,4.6,-4.05,4.05,EAVE,7.6,axis="u",over=0.45)  # asphalt gable
    s.walls(4.6,6.95,-1.75,1.75,0,7.4,mat="wall")  # narthex/bell tower, centre of east gable
    s.pyramid(5.78,0,1.55,1.95,7.4,TOTAL,mat="roof")  # steep pyramidal tower roof
    s.box(5.7,5.86,-0.08,0.08,TOTAL-0.1,TOTAL+0.45,"accent")  # finial
    if stage<2: return s
    E=((6.95,-1.75),(6.95,1.75))
    s.win(E,0.5,1.7,0.55,2.95,"door")  # double door, raised basement entry
    s.win(E,0.5,1.2,5.4,6.7,"rect")    # tower window (photo)
    s.steps(E,0.5,w=2.0,top=0.55,n=4)
    for side in (4.05,-4.05):  # four double-hung windows each axial facade
        seg=((-6.9,side),(4.6,side)) if side>0 else ((4.6,side),(-6.9,side))
        for t in (0.16,0.38,0.60,0.82): s.win(seg,t,0.95,1.7,3.9,"rect")
        for t in (0.2,0.5,0.8): s.win(seg,t,0.8,0.25,0.85,"rect")  # basement windows
    s.win(((4.6,1.75),(6.95,1.75)),0.5,0.8,4.6,5.9,"rect")  # tower side light
    s.win(((4.6,-1.75),(6.95,-1.75)),0.5,0.8,4.6,5.9,"rect")
    s.chimney(0,-4.25,2.5,7.0,w=0.65,mat="wall")  # brick chimney, centre of south facade
    if stage<3: return s
    s.band(-6.9,6.95,-4.05,4.05,0,0.95,mat="trim",off=0.05)  # concrete basement
    for z in (1.6,2.6,3.6): s.band(-6.9,4.6,-4.05,4.05,z,z+0.09,mat="trim",off=0.03)  # clapboard courses
    s.band(4.6,6.95,-1.75,1.75,7.15,7.4,mat="trim",off=0.08)  # tower eave trim
    return s

SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,
 "Heights photo/nomination-estimated (see README); held pending independent judge.")
if __name__=="__main__":
    print(write_model(SPEC,build(3).B.g,HERE,"candidate",stage=3,
        extras={"held":True,"stage":3,"footprintProblem":None,
                "heldReason":'pending judge'}))
