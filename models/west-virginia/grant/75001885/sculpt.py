#!/usr/bin/env python3
"""Snyder, Noah, Farm (1.5 mi. S of Lahmansville on Rte. 5, Lahmansville).
Evidence: Three log units joined c.1870 in L plan, weatherboarded, metal roof: 2-story original 4-room unit (central door, window each side, repeated above; south stone chimney), slightly lower 2-room Cooplinger section (north brick chimney), 1-story-plus-loft kitchen ell (west-gable brick chimney), porch inside ell. Photos: white clapboard, standing-seam metal gables, tall chimneys, shed porch.
MATCH: Dist 0.2 m score 39.8, 128 m2 L footprint matches joined house; outbuildings of farm not in footprint, not modelled.
Frame u at 2 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="75001885"; NAME='Snyder, Noah, Farm'; GERS="6abf9926-af06-4703-a752-de4010107312"
ANG=2; EAVE=5.2; TOTAL=8.2
WALL=[0.88, 0.85, 0.78, 1]; ROOF=[0.55, 0.57, 0.58, 1]; ACCENT=[0.2, 0.22, 0.24, 1]; TEXTURE="siding"
ANCHOR=(-79.098745, 39.10996431666667)
FOOTPRINTS=[
 {'gersId': '6abf9926-af06-4703-a752-de4010107312', 'version': 4, 'outline': [[-79.0987527, 39.1099661], [-79.0986589, 39.1099689], [-79.0986617, 39.1100241], [-79.0988265, 39.1100191], [-79.0988206, 39.1099028], [-79.0987496, 39.1099049], [-79.0987527, 39.1099661]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import Builder, P, UVSculptor, footprint_from_wkb, install_panelization, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000070000001239d8f651c653c09795815e138e4340663d6b6d50c653c0de89fe75138e434089b7297950c653c0cba20b45158e43409a5e622c53c653c0ba371a1b158e4340f34aa31353c653c092de814b118e43408f9fd7e951c653c0c7951f5d118e43401239d8f651c653c09795815e138e4340",-79.098745,39.10996431666667)
T,_th=uv_transform(ANG)
install_panelization(Builder,[True,2.2])
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.2)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    # stage-5 fix: cleaner stepped gable junctions (smaller overhangs, eave
    # bands + corner boards delineating units, kitchen ell lower), explicit
    # central-door/window-each-side rhythm repeated above, stone vs brick chimneys
    s.walls(-6.8,-0.6,-6.6,6.3,0,5.2)  # original 2-story unit
    s.roof_gable(-6.8,-0.6,-6.6,6.3,5.2,8.2,axis='v',over=0.2)
    s.walls(-0.6,3.6,0.2,6.4,0,4.6)  # Cooplinger section, slightly lower
    s.roof_gable(-0.6,3.6,0.2,6.4,4.6,7.0,axis='u',over=0.18)
    s.walls(3.6,7.5,0.2,6.4,0,3.2)  # kitchen ell, 1 story + loft, lowest
    s.roof_gable(3.6,7.5,0.2,6.4,3.2,5.4,axis='u',over=0.18)
    for (a,b,c,d,e) in [(-6.8,-0.6,-6.6,6.3,5.2),(-0.6,3.6,0.2,6.4,4.6),(3.6,7.5,0.2,6.4,3.2)]:
        s.band(a,b,c,d,e-0.24,e,mat='trim',off=0.06)  # eave line per unit
    for (u,v,h) in [(-0.6,0.2,4.6),(-0.6,6.4,4.6),(3.6,0.2,3.2),(3.6,6.4,3.2)]:
        s.column(u,v,0,h,r=0.1)  # corner boards at unit junctions
    s.box(-0.6,7.5,-1.6,0.2,0,0.35,mat='trim'); s.roof_shed_v(-0.6,7.5,-1.6,0.2,3.0,3.5,over=0.12)  # ell porch
    for u in (-0.2,1.8,3.8,5.8): s.column(u,-1.4,0.35,3.0,r=0.09)
    s.rail(((-0.5,-1.55),(7.4,-1.55)),0.35,1.15,n=18)
    W(((-6.8,-6.6),(-6.8,6.3)),[0.28,0.72],1.05,0.9,2.6)  # original west: window each side
    W(((-6.8,-6.6),(-6.8,6.3)),[0.5],1.15,0,2.35,'door')  # central door
    W(((-6.8,-6.6),(-6.8,6.3)),[0.28,0.5,0.72],1.05,3.3,4.9)  # repeated above, centre included
    W(((-6.8,-6.6),(-0.6,-6.6)),[0.3,0.7],0.95,0.9,2.6); W(((-6.8,-6.6),(-0.6,-6.6)),[0.3,0.7],0.95,3.3,4.9)
    W(((-6.8,6.3),(-0.6,6.3)),[0.3,0.7],0.95,0.9,2.6); W(((-6.8,6.3),(-0.6,6.3)),[0.3,0.7],0.95,3.3,4.9)
    W(((-0.6,6.4),(7.5,6.4)),[0.18,0.42,0.68,0.88],0.9,0.9,2.5); W(((-0.6,6.4),(3.6,6.4)),[0.3,0.7],0.9,3.1,4.4)
    W(((7.5,0.2),(7.5,6.4)),[0.5],0.9,0.9,2.5)
    W(((-0.6,0.2),(7.5,0.2)),[0.25,0.55],0.95,0.7,2.4)
    W(((-0.6,0.2),(7.5,0.2)),[0.82],1.0,0.35,2.35,'door')  # kitchen door from ell porch
    s.chimney(-3.7,-6.4,4.0,9.0,w=1.15,mat='trim')  # stone chimney, south gable (light)
    for h in (5.2,6.6,8.0): s.box(-4.36,-3.04,-7.06,-5.74,h,h+0.16,mat='accent')  # stone coursing bands
    s.chimney(1.5,6.2,3.6,8.0,w=0.9,mat='accent')  # brick chimney, Cooplinger north (dark)
    s.chimney(7.3,3.3,2.6,6.6,w=1.0,mat='accent')  # brick chimney, kitchen gable (dark)
    s.band(-6.8,-0.6,-6.6,6.3,2.85,3.05,mat='trim',off=0.05)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 5.2 m / total 8.2 m from nomination description + photo proportion; Overture height 4.696102619171143 not used as eave.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=1,texture_from_stage=1,wall_color_from_stage=1))
if __name__=="__main__":
    main()
