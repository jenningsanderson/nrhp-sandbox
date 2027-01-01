#!/usr/bin/env python3
"""Peerless Coal Company Store (S of US 52, Vivian).
Evidence: 1921 A.B. Mahood brick company store, irregular plan, stone foundation, two-story main block with one-story flanking wings, concrete parapet and fret, company name/date inscribed in concrete panel between triple multipaned second-floor windows and main entrance, center door with flanking display windows and wide transom, west wing four bays with triple windows and arched passage, west rear wing one/two stories, east service doors with overhang/platform. Section 7 + Photos viewed (stepped brick massing, parapet).
MATCH: Top candidate score 35.3, dist 4.7 m, 440.3 m2; no exact-name candidate, size/plan converge with Mahood store. Accepted, flagged irregular/partial footprint.
Frame u at -9 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above. Gaps/inference labelled in README."""
import math, sys
from pathlib import Path
REF="92000322"; NAME='Peerless Coal Company Store'; GERS="67e1af0c-0ae9-4743-87c3-837c0387206c"
ANG=-9; EAVE=8.6; TOTAL=9.4
WALL=[0.55, 0.33, 0.25, 1]; ROOF=[0.35, 0.34, 0.33, 1]; ACCENT=[0.15, 0.18, 0.2, 1]; TEXTURE="brick"
ANCHOR=(-81.49064702, 37.417761410000004)
FOOTPRINTS=[
 {'gersId': '67e1af0c-0ae9-4743-87c3-837c0387206c', 'version': 2, 'outline': [[-81.4905708, 37.4178931], [-81.4908097, 37.417833], [-81.4907803, 37.4177594], [-81.4907023, 37.417779], [-81.4906869, 37.4177403], [-81.4907088, 37.4177348], [-81.490671, 37.4176399], [-81.4904906, 37.4176853], [-81.4905261, 37.4177743], [-81.4905237, 37.417775], [-81.4905708, 37.4178931]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import Builder, UVSculptor, footprint_from_wkb, install_panelization, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000b000000d8971183655f54c0aedc66857db54240d083166d695f54c044183f8d7bb542405981c6f1685f54c05d4cd82379b542409ba49eaa675f54c051fa42c879b54240d704076a675f54c0515c9f8378b5424000f7e1c5675f54c057337c5578b542401f865627675f54c09a00683975b54240b57faf32645f54c08ec23fb676b54240675595c7645f54c0fdcdd5a079b542406d5a84bd645f54c00f0bb5a679b54240d8971183655f54c0aedc66857db54240",-81.49064702,37.417761410000004)
T,_th=uv_transform(ANG)
install_panelization(Builder,[True,2.2])
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.2)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)

    s.walls(-6,6,-7,7,0,8.6); s.box(-6.2,6.2,-7.2,7.2,8.6,8.85,mat='roof')
    s.walls(-14,-6,-7,7,0,4.4); s.box(-14.2,-5.8,-7.2,7.2,4.4,4.65,mat='roof')
    s.walls(6,13,-7,7,0,4.4); s.box(5.8,13.2,-7.2,7.2,4.4,4.65,mat='roof')
    s.walls(-14,-8,-13,-7,0,6.8); s.box(-14.2,-7.8,-13.2,-6.8,6.8,7.05,mat='roof')

        # openings/features

    W(((-6,7),(6,7)),[0.28,0.5,0.72],1.5,5.4,8.0)  # triple multipaned windows
    W(((-6,7),(6,7)),[0.22,0.78],2.6,0.7,3.6); W(((-6,7),(6,7)),[0.5],1.6,0,3.4,'door')
    W(((-6,7),(6,7)),[0.5],7.6,3.7,4.3)  # wide transom over door + display windows
    # stage-5 fix: west wing four bays = triple nearest centre, arched
    # passage, then two single sash bays
    W(((-14,7),(-6,7)),[0.80,0.875,0.95],0.55,1.1,3.7)
    W(((-14,7),(-6,7)),[0.625],1.5,0,3.8,'arch')  # arched passage bay
    W(((-14,7),(-6,7)),[0.125,0.375],1.15,1.1,3.7)
    W(((6,7),(13,7)),[0.36,0.5,0.64],0.8,1.1,3.7)  # east wing triple sash (original)
    for seg in [((-14,-7),(-14,7)),((-6,-7),(6,-7))]:
        W(seg,[0.25,0.5,0.75],1.15,1.2,3.7)
    # east utilitarian side: service entrance + two secondary doors (stage 5)
    W(((13,-7),(13,7)),[0.22,0.5,0.78],1.25,0,3.3,'door')
    W(((13,-7),(13,7)),[0.36,0.64],0.95,1.4,3.4)
    W(((-6,-7),(6,-7)),[0.25,0.5,0.75],1.25,5.4,8.0)
    W(((-14,-13),(-8,-13)),[0.3,0.7],1.1,1.2,3.7); W(((-14,-13),(-8,-13)),[0.3,0.7],1.1,4.6,6.4)

        # materials/refinement

    s.band(-6,6,-7,7,8.15,8.6,mat='trim',off=0.1)
    s.band(-14,-6,-7,7,4.05,4.4,mat='trim',off=0.09); s.band(6,13,-7,7,4.05,4.4,mat='trim',off=0.09)
    s.box(-3.2,3.2,6.95,7.18,4.35,5.25,mat='trim')
    for u in (-6.3,6.3): s.box(u-0.35,u+0.35,6.7,7.25,3.9,4.5,mat='trim')
    # stone foundation distinguished, exposed most on the west (stage 5)
    s.band(-6,6,-7,7,0,0.85,mat='accent',off=0.07)
    s.band(-14,-6,-7,7,0,0.85,mat='accent',off=0.07)
    s.band(6,13,-7,7,0,0.85,mat='accent',off=0.07)
    s.band(-14,-8,-13,-7,0,1.35,mat='accent',off=0.08)
    # east overhang + concrete platform + possible elevator projection
    s.box(13,14.7,-6.2,6.2,3.55,3.8,mat='roof')
    for v in (-5.5,0,5.5): s.box(14.35,14.6,v-0.12,v+0.12,0.5,3.55,mat='trim')
    s.box(13,15.1,-6.6,6.6,0,0.5,mat='trim')
    s.walls(13,14.25,-1.25,1.25,0,6.3); s.box(12.9,14.4,-1.4,1.4,6.3,6.55,mat='roof')
    W(((14.25,-1.25),(14.25,1.25)),[0.5],0.8,4.4,5.9)
    # name/date panel above stays blank: inscription lettering not modelled
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 8.6 m / total 9.4 m parapet from two-story store + photo; Overture height 5.74 m not used as total.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=1,texture_from_stage=1,wall_color_from_stage=1))
if __name__=="__main__":
    main()
