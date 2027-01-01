#!/usr/bin/env python3
""" Allen, Judge J. W. F., House (South Fork Rd., Moorefield).
Evidence: Section7: 1842 Ingleside Greek Revival, low-pitch hip roof, four brick chimneys at corners (2 dummy), brick dentils under eaves, rose brick painted white, 8ft 6/6 windows green shutters, one-bay temple porch, transom/sidelights diamond pattern, 1960s two-story rear addition. Footprint 201m2 rectangle; stories inferred 2 from photo/form (text truncated) labelled inference.
MATCH: Top candidate score 90.0, dist 0.0m, area 201.3m2, name None, evidence ['point-in-footprint', 'dist 0.0m']; flag: story count inferred.
Frame u at 13 deg from east, v 90 deg CCW, front read on -v (inference where nomination orientation not tied to footprint); anchor = footprint ring vertex-mean, never NRHP point. No procedural generator; explicit dimensions from evidence. Gaps labelled. Held pending independent judge (no self-judge)."""
import math, sys
from pathlib import Path
REF="83003237"; NAME='Allen, Judge J. W. F., House'; GERS="971030e2-4b17-4326-a780-17d0f1c9d88f"
ANG=13; EAVE=7.2; TOTAL=9.4
WALL=[0.94, 0.92, 0.88, 1]; ROOF=[0.4, 0.41, 0.42, 1]; ACCENT=[0.2, 0.32, 0.24, 1]; TEXTURE="brick"
ANCHOR=(-78.96140464, 39.05693842)
FOOTPRINTS=[
 {'gersId': '971030e2-4b17-4326-a780-17d0f1c9d88f', 'version': 4, 'outline': [[-78.9615005, 39.0569608], [-78.9614716, 39.0568661], [-78.9612609, 39.0569049], [-78.9612897, 39.0569995], [-78.9615005, 39.0569608]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import Builder, UVSculptor, footprint_from_wkb, install_panelization, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000009ca5643989bd53c0b693d27d4a87434019822dc088bd53c023e06b63478743401b1b704c85bd53c0b73de6a848874340d3de3bc585bd53c0b63176c24b8743409ca5643989bd53c0b693d27d4a874340",-78.96140464,39.05693842)
T,_th=uv_transform(ANG)
install_panelization(Builder,[True,2.2])
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.2)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    # --- massing ---
    s.walls(-6.77,10.52,-5.84,3.69,0,7.2)
    s.roof_hip(-6.77,10.52,-5.84,3.69,7.2,9.4,inset=3.05,over=0.35)
    s.box(-0.2,3.95,-7.84,-5.84,0,0.35,mat='trim')  # porch deck
    s.roof_gable(-0.2,3.95,-7.84,-5.84,4.2,5.36,axis='v',over=0.3)
    # --- openings/features ---
    W(((10.52,-5.84),(-6.77,-5.84)),[0.1, 0.3, 0.7, 0.9],1.05,0.9,3.4)  # front bays story 1
    W(((-6.77,3.69),(10.52,3.69)),[0.125, 0.375, 0.625, 0.875],1.05,0.9,3.4)  # rear bays
    W(((10.52,3.69),(10.52,-5.84)),[0.167, 0.5, 0.833],1.05,0.9,3.4)  # side bays
    W(((-6.77,-5.84),(-6.77,3.69)),[0.167, 0.5, 0.833],1.05,0.9,3.4)  # side bays
    W(((10.52,-5.84),(-6.77,-5.84)),[0.1, 0.3, 0.5, 0.7, 0.9],1.05,4.2,6.7)  # front bays story 2
    W(((-6.77,3.69),(10.52,3.69)),[0.125, 0.375, 0.625, 0.875],1.05,4.2,6.7)  # rear bays
    W(((10.52,3.69),(10.52,-5.84)),[0.167, 0.5, 0.833],1.05,4.2,6.7)  # side bays
    W(((-6.77,-5.84),(-6.77,3.69)),[0.167, 0.5, 0.833],1.05,4.2,6.7)  # side bays
    W(((10.52,-5.84),(-6.77,-5.84)),[0.5],1.5,0.25,2.7,'door')  # main entrance
    s.column(-0.2,-7.59,0.35,4.2,r=0.14,mat='trim')  # porch/portico column
    s.column(3.95,-7.59,0.35,4.2,r=0.14,mat='trim')  # porch/portico column
    s.steps(((3.95,-7.84),(-0.2,-7.84)),0.5,w=2.2,top=0.35,n=3)
    s.chimney(-5.26,-4.54,6.8,10.0,w=0.85,mat='wall')
    s.chimney(9.02,-4.54,6.8,10.0,w=0.85,mat='wall')
    s.chimney(-5.26,2.39,6.8,10.0,w=0.85,mat='wall')
    s.chimney(9.02,2.39,6.8,10.0,w=0.85,mat='wall')
    # --- materials/refinement ---
    s.band(-6.77,10.52,-5.84,3.69,6.78,7.2,mat='trim',off=0.07)  # cornice/eave band
    s.band(-6.77,10.52,-5.84,3.69,0,0.85,mat='trim',off=0.05)  # foundation/watertable
    s.brackets(((-6.77,-5.96),(10.52,-5.96)),7.15,n=10)  # dentils/brackets
    s.band(-6.77,10.52,-5.84,3.69,3.8,4.08,mat='trim',off=0.05)  # floor band
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'2 stories tall 8ft windows + low hip.',photo_credit="NRHP nomination Text/Photos PDFs (see README; substitutes labelled)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=1,texture_from_stage=1,wall_color_from_stage=1))
if __name__=="__main__":
    main()
