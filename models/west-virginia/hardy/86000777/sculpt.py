#!/usr/bin/env python3
""" Meadows, The (US 220, Moorefield).
Evidence: Inventory: mid-19th c. brick Greek Revival, stone foundation, standing-seam, attenuated frieze decorated vent windows, low-pitch hipped roof with captain's walk, entrance, front porch possibly c.1900. Plan 90x40ft sketch. Footprint 347m2; model 2-story hip block + captain walk + front porch, bays inferred 5.
MATCH: Top candidate score 34.5, dist 5.5m, area 347.4m2, name None, evidence ['dist 5.5m']; flag: bays inferred.
Frame u at -28 deg from east, v 90 deg CCW, front read on -v (inference where nomination orientation not tied to footprint); anchor = footprint ring vertex-mean, never NRHP point. No procedural generator; explicit dimensions from evidence. Gaps labelled. Held pending independent judge (no self-judge)."""
import math, sys
from pathlib import Path
REF="86000777"; NAME='Meadows, The'; GERS="e31fce56-779e-4e82-a788-bb22c82535c9"
ANG=-28; EAVE=7.4; TOTAL=10.0
WALL=[0.58, 0.33, 0.27, 1]; ROOF=[0.47, 0.48, 0.49, 1]; ACCENT=[0.19, 0.23, 0.27, 1]; TEXTURE="brick"
ANCHOR=(-78.95531302857144, 39.08581194285715)
FOOTPRINTS=[
 {'gersId': 'e31fce56-779e-4e82-a788-bb22c82535c9', 'version': 4, 'outline': [[-78.9553309, 39.0858003], [-78.955182, 39.0857393], [-78.9551217, 39.0858279], [-78.9553923, 39.0859388], [-78.9554775, 39.0858134], [-78.9553559, 39.0857636], [-78.9553309, 39.0858003]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import Builder, UVSculptor, footprint_from_wkb, install_panelization, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000007000000ee16372424bd53c0563e1581fb8a434095eeaeb321bd53c0b0bd6081f98a4340cc4cc4b620bd53c0ccca9b68fc8a43406ad6be2525bd53c08fbae70a008b434016a4198b26bd53c07f47f9eefb8a43409aa2128d24bd53c0f797384dfa8a4340ee16372424bd53c0563e1581fb8a4340",-78.95531302857144,39.08581194285715)
T,_th=uv_transform(ANG)
install_panelization(Builder,[True,2.2])
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.2)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    # --- massing ---
    s.walls(-11.31,12.45,-5.26,8.05,0,7.4)
    s.roof_hip(-11.31,12.45,-5.26,8.05,7.4,8.9,inset=4.26,over=0.35)
    s.box(-6.56,7.7,-7.46,-5.26,0,0.35,mat='trim')  # porch deck
    s.roof_hip(-6.56,7.7,-7.46,-5.26,3.8,5.0,inset=1.0,over=0.3)
    # --- openings/features ---
    W(((12.45,-5.26),(-11.31,-5.26)),[0.1, 0.3, 0.7, 0.9],1.05,1.0,3.7)  # front bays story 1
    W(((-11.31,8.05),(12.45,8.05)),[0.125, 0.375, 0.625, 0.875],1.05,1.0,3.7)  # rear bays
    W(((12.45,8.05),(12.45,-5.26)),[0.125, 0.375, 0.625, 0.875],1.05,1.0,3.7)  # side bays
    W(((-11.31,-5.26),(-11.31,8.05)),[0.125, 0.375, 0.625, 0.875],1.05,1.0,3.7)  # side bays
    W(((12.45,-5.26),(-11.31,-5.26)),[0.1, 0.3, 0.5, 0.7, 0.9],1.05,4.5,7.0)  # front bays story 2
    W(((-11.31,8.05),(12.45,8.05)),[0.125, 0.375, 0.625, 0.875],1.05,4.5,7.0)  # rear bays
    W(((12.45,8.05),(12.45,-5.26)),[0.125, 0.375, 0.625, 0.875],1.05,4.5,7.0)  # side bays
    W(((-11.31,-5.26),(-11.31,8.05)),[0.125, 0.375, 0.625, 0.875],1.05,4.5,7.0)  # side bays
    W(((12.45,-5.26),(-11.31,-5.26)),[0.5],1.6,0.25,2.7,'door')  # main entrance
    s.column(-6.56,-7.21,0.35,3.8,r=0.14,mat='trim')  # porch/portico column
    s.column(-1.81,-7.21,0.35,3.8,r=0.14,mat='trim')  # porch/portico column
    s.column(2.95,-7.21,0.35,3.8,r=0.14,mat='trim')  # porch/portico column
    s.column(7.7,-7.21,0.35,3.8,r=0.14,mat='trim')  # porch/portico column
    s.steps(((7.7,-7.46),(-6.56,-7.46)),0.5,w=2.2,top=0.35,n=3)
    s.chimney(-7.88,1.39,7.0,10.2,w=0.85,mat='wall')
    s.chimney(9.02,1.39,7.0,10.2,w=0.85,mat='wall')
    # --- materials/refinement ---
    s.rail(((-2.03,3.1),(3.17,3.1)),8.75,9.65,n=9)  # captain's walk rail
    s.box(-2.13,3.27,-0.4,3.2,8.65,8.85,mat='trim')  # captain's walk deck
    s.band(-11.31,12.45,-5.26,8.05,6.98,7.4,mat='trim',off=0.07)  # cornice/eave band
    s.band(-11.31,12.45,-5.26,8.05,0,0.85,mat='trim',off=0.05)  # foundation/watertable
    s.band(-11.31,12.45,-5.26,8.05,4.1,4.38,mat='trim',off=0.05)  # floor band
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'2 stories + low hip + captain walk.',photo_credit="NRHP nomination Text/Photos PDFs (see README; substitutes labelled)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=1,texture_from_stage=1,wall_color_from_stage=1))
if __name__=="__main__":
    main()
