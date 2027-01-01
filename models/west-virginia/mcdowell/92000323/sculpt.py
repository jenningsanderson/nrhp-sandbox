#!/usr/bin/env python3
"""Algoma Coal and Coke Company Store (Co. Rt. 17, Algoma).
Evidence: 1930s two-story brick company store, flat roof, rectangular plan with facade recessed between projecting end bays, perfectly symmetrical six-bay facade, triple windows both levels in end bays, paired center windows second floor, large multipaned display windows flanking double-door entrance first floor, red brick bands evenly spaced, concrete foundation, large porch/platform. Section 7 + Photos viewed (symmetrical brick facade, recessed center).
MATCH: Top candidate score 90.0, point-in-footprint, 624.0 m2 oversize vs six-bay store; footprint likely merged with platform/side massing. Accepted, flagged merged/oversize, model sized to documented facade.
Frame u at 41 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above. Gaps/inference labelled in README."""
import math, sys
from pathlib import Path
REF="92000323"; NAME='Algoma Coal and Coke Company Store'; GERS="91b6bd74-bbdb-489a-8d6b-8d600af36e1f"
ANG=41; EAVE=8.8; TOTAL=9.7
WALL=[0.86, 0.66, 0.26, 1]; ROOF=[0.56, 0.29, 0.21, 1]; ACCENT=[0.15, 0.18, 0.2, 1]; TEXTURE="ashlar"  # stage-5: glazed yellow tile walls, red brick bands (roof mat)
ANCHOR=(-81.42639700000001, 37.41945403333333)
FOOTPRINTS=[
 {'gersId': '91b6bd74-bbdb-489a-8d6b-8d600af36e1f', 'version': 2, 'outline': [[-81.4263672, 37.419337], [-81.4261445, 37.4195266], [-81.4263116, 37.4196504], [-81.4265781, 37.4194235], [-81.4265122, 37.4193747], [-81.4264684, 37.419412], [-81.4263672, 37.419337]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import Builder, UVSculptor, footprint_from_wkb, install_panelization, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000070000009305a799495b54c05a80b6d5acb54240b3b794f3455b54c0aa66310cb3b54240f3f972b0485b54c06de0b31ab7b54240262c3b0e4d5b54c041d653abafb542401596d3f94b5b54c089a2f611aeb54240c2b11d424b5b54c065c6db4aafb542409305a799495b54c05a80b6d5acb54240",-81.42639700000001,37.41945403333333)
T,_th=uv_transform(ANG)
install_panelization(Builder,[True,2.2])
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.2)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)

    s.walls(-13,13,-8,6.5,0,8.8); s.box(-13.2,13.2,-8.2,6.7,8.8,9.05,mat='accent')  # flat roof, not red band mat
    for uc in (-11,11):
        s.walls(uc-2.2,uc+2.2,6.5,8.2,0,8.8)
    # parapet raised to documented total height 9.7 m (stage 5)
    s.box(-13.2,13.2,7.9,8.25,8.8,9.7,mat='wall'); s.box(-13.2,13.2,-8.25,-7.9,8.8,9.7,mat='wall')
    s.box(-13.25,-12.9,-8.2,8.2,8.8,9.7,mat='wall'); s.box(12.9,13.25,-8.2,8.2,8.8,9.7,mat='wall')
    # short two-story side wing + elevator on the southwest side (stage 5)
    s.walls(-17.6,-13,-4,3,0,8.2); s.box(-17.8,-12.8,-4.2,3.2,8.2,8.45,mat='accent')
    s.walls(-17.6,-16.3,3,5.1,0,9.4); s.box(-17.8,-16.1,2.85,5.25,9.4,9.65,mat='accent')

        # openings/features

    for uc in (-11,11):
        for h0,h1 in [(1.0,3.7),(5.2,8.0)]:
            W(((uc-2.2,8.2),(uc+2.2,8.2)),[0.22,0.5,0.78],0.85,h0,h1)
    W(((-8.8,6.5),(8.8,6.5)),[0.14,0.30,0.70,0.86],1.35,5.2,8.0)
    W(((-8.8,6.5),(8.8,6.5)),[0.18,0.82],3.4,0.85,3.9)
    W(((-8.8,6.5),(8.8,6.5)),[0.5],1.9,0.85,3.9,'door')
    # side/rear openings reduced from generic 4x2 invention (stage 5)
    W(((13,-8),(13,6.5)),[0.35,0.7],1.2,1.2,3.8); W(((13,-8),(13,6.5)),[0.35,0.7],1.2,5.2,8.0)
    W(((-13,-8),(13,-8)),[0.2,0.4,0.6,0.8],1.2,5.2,8.0)
    W(((-13,-8),(13,-8)),[0.3,0.55,0.8],1.2,1.2,3.8)
    # delivery entrance by the elevator, southwest side wing
    W(((-17.6,-4),(-17.6,3)),[0.5],1.7,0,3.4,'door')
    W(((-17.6,-4),(-17.6,3)),[0.28,0.72],1.0,5.0,7.6)
    W(((-17.6,3),(-13,3)),[0.5],1.0,5.0,7.6); W(((-17.6,-4),(-13,-4)),[0.5],1.0,1.2,3.8)
    W(((-17.6,5.1),(-16.3,5.1)),[0.5],0.7,6.8,8.6)

        # materials/refinement

    # evenly spaced horizontal red brick bands, top to bottom: the only
    # decoration on the glazed yellow tile walls (stage-5 palette swap)
    for h in (1.05,2.15,3.25,4.35,5.45,6.55,7.65):
        s.band(-13,13,-8,8.2,h,h+0.34,mat='roof',off=0.07)
        s.band(-17.6,-13,-4,3,h,h+0.34,mat='roof',off=0.07)
    s.band(-13,13,-8,8.2,0,0.8,mat='trim',off=0.08)  # concrete foundation
    s.band(-17.6,-13,-4,5.1,0,0.8,mat='trim',off=0.08)
    # documented overhang between end bays replaces invented porch/platform;
    # company name formerly on the overhang is absent, lettering not modelled
    s.box(-8.8,8.8,6.5,8.35,4.05,4.32,mat='trim')
    for u in (-8.2,-4.1,0,4.1,8.2): s.box(u-0.11,u+0.11,7.9,8.3,3.55,4.05,mat='trim')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 8.8 m / total 9.7 m parapet from two-story store photo; Overture height 5.46 m not used as total.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=1,texture_from_stage=1,wall_color_from_stage=1))
if __name__=="__main__":
    main()
