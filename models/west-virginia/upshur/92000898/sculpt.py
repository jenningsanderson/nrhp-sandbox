#!/usr/bin/env python3
"""Southern Methodist Church Building (81 W. Main St., Buckhannon).
Evidence: One-story weatherboard Greek Revival/Gothic church 45x33 ft, gable roof, 3 Gothic windows each side, front double doors with Gothic window above, quatrefoil in front gable, 1891 vestibule and 3-story 8x10 ft bell tower, sandstone foundation. Photo1 front SE elevation: white siding, steep gable, square flat-capped tower at front corner, pointed-arch entrance porch.
MATCH: Point-in-footprint score 90, 128 m2 rectangle = main block; tower/vestibule not separately traced, modelled within front corner of footprint, flagged.
Frame u at 116 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="92000898"; NAME='Southern Methodist Church Building'; GERS="f03acd41-026a-40c8-a22c-ef7c594e31b9"
ANG=116; EAVE=4.6; TOTAL=9.5
WALL=[0.92, 0.9, 0.84, 1]; ROOF=[0.25, 0.25, 0.27, 1]; ACCENT=[0.16, 0.2, 0.24, 1]; TEXTURE="siding"
ANCHOR=(-80.233560275, 38.99342045)
FOOTPRINTS=[
 {'gersId': 'f03acd41-026a-40c8-a22c-ef7c594e31b9', 'version': 4, 'outline': [[-80.2335457, 38.9934947], [-80.2336418, 38.9934548], [-80.2335773, 38.9933465], [-80.2334763, 38.9933858], [-80.2335457, 38.9934947]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import Builder, P, UVSculptor, footprint_from_wkb, install_panelization, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000c5e7a969f20e54c0ea9f96d52a7f4340a17ebcfcf30e54c0f106e286297f4340a12534eef20e54c04c8c65fa257f434008399446f10e54c0c8a71144277f4340c5e7a969f20e54c0ea9f96d52a7f4340",-80.233560275,38.99342045)
T,_th=uv_transform(ANG)
install_panelization(Builder,[True,2.2])
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.2)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    # stage-5 fix: narrower/taller flat-capped tower, distinct vestibule,
    # front Gothic window clear of porch roof, centred quatrefoil
    s.box(-6.8,6.8,-5.0,5.0,0,0.5,mat='trim')  # sandstone foundation
    s.walls(-6.7,6.7,-4.9,4.9,0.5,4.6)
    s.roof_gable(-6.7,6.7,-4.9,4.9,4.6,7.4,axis='u',over=0.22)
    s.walls(-6.7,-4.25,2.45,4.9,0.5,8.9)  # 3-story 8x10ft bell tower, front corner
    s.band(-6.7,-4.25,2.45,4.9,8.5,8.9,mat='trim',off=0.09)
    s.box(-6.85,-4.1,2.3,5.05,8.9,9.15,mat='trim')  # flat cap near/above ridge, no spire
    s.band(-6.7,-4.25,2.45,4.9,3.35,3.55,mat='trim',off=0.06)
    s.band(-6.7,-4.25,2.45,4.9,6.15,6.35,mat='trim',off=0.06)
    s.walls(-7.7,-6.7,-1.9,1.9,0.5,3.2)  # separate 1891 vestibule volume
    s.roof_gable(-7.7,-6.7,-1.9,1.9,3.2,4.35,axis='u',over=0.12)
    s.band(-7.7,-6.7,-1.9,1.9,3.0,3.2,mat='trim',off=0.07)
    for v in (-1.9,1.9): s.column(-7.68,v,0.5,3.2,r=0.09)  # corner boards
    W(((-6.7,-4.9),(6.7,-4.9)),[0.25,0.5,0.75],1.0,1.2,3.9,'gothic')
    W(((-6.7,4.9),(6.7,4.9)),[0.25,0.5,0.75],1.0,1.2,3.9,'gothic')
    W(((6.7,-4.9),(6.7,4.9)),[0.5],1.4,1.2,4.2,'gothic')  # large rear window
    s.win(((-7.7,-1.9),(-7.7,1.9)),0.5,2.05,0.45,3.3,'gothic',mat='trim')  # pointed-arch porch trim
    W(((-7.7,-1.9),(-7.7,1.9)),[0.5],1.6,0.5,3.0,'door')
    W(((-6.7,-4.9),(-6.7,4.9)),[0.5],0.9,4.85,6.45,'gothic')  # front window clear above porch ridge 4.35
    W(((-6.7,-4.9),(-6.7,4.9)),[0.5],0.6,6.65,7.25,'disc')  # quatrefoil centred in gable
    for h0,h1 in [(1.4,3.2),(4.0,6.0),(6.6,8.35)]:  # tower Gothic openings, 3 floors
        W(((-6.7,2.45),(-6.7,4.9)),[0.5],0.75,h0,h1,'gothic')
        W(((-6.7,4.9),(-4.25,4.9)),[0.5],0.75,h0,h1,'gothic')
    s.band(-6.7,6.7,-4.9,4.9,4.35,4.6,mat='trim',off=0.07)  # return cornice
    s.brackets(((-6.82,-4.9),(-6.82,2.3)),4.6,n=12)  # dentils, front gable
    s.brackets(((-6.7,-5.02),(6.7,-5.02)),4.6,n=12)
    s.band(-6.7,6.7,-4.9,4.9,0.42,0.62,mat='trim',off=0.08)  # watertable
    s.steps(((-7.7,-1.9),(-7.7,1.9)),0.5,w=2.0,top=0.5,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 4.6 m / total 9.5 m from nomination description + photo proportion; Overture height 5.584790229797363 not used as eave.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=1,texture_from_stage=1,wall_color_from_stage=1))
if __name__=="__main__":
    main()
