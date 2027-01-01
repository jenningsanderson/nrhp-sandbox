#!/usr/bin/env python3
""" Old Hardy County Courthouse (Winchester Ave. and Elm St., Moorefield).
Evidence: Section7: 1792-93 brick 18in walls stone foundation approx 25x50ft, courtroom, arched brick passageway to courtyard, gabled roof belfry with bell, Flemish bond; c.1833 two-story brick addition 50x25ft stretcher, ~6ft from courthouse, slightly upturned gable, porch c.1902 Elm/Winchester, painted white. Candidates split sections; top 196m2 merged L - flag merged; model two sections + belfry within top footprint.
MATCH: Top candidate score 34.3, dist 5.7m, area 196.1m2, name None, evidence ['dist 5.7m']; flag: merged two sections; candidates 2/3 are single sections.
Frame u at -88 deg from east, v 90 deg CCW, front read on -v (inference where nomination orientation not tied to footprint); anchor = footprint ring vertex-mean, never NRHP point. No procedural generator; explicit dimensions from evidence. Gaps labelled. Stage-5 fix after independent judge HELD (fixer did not judge); held pending independent re-judge."""
import math, sys
from pathlib import Path
REF="74002002"; NAME='Old Hardy County Courthouse'; GERS="41d711a5-7213-4c9d-966d-663fea6fc508"
ANG=-88; EAVE=7.0; TOTAL=12.0
WALL=[0.92, 0.9, 0.85, 1]; ROOF=[0.42, 0.43, 0.44, 1]; ACCENT=[0.2, 0.24, 0.28, 1]; TEXTURE="brick"
ANCHOR=(-78.96786557142858, 39.061862000000005)
FOOTPRINTS=[
 {'gersId': '41d711a5-7213-4c9d-966d-663fea6fc508', 'version': 2, 'outline': [[-78.9678063, 39.0619362], [-78.9679645, 39.0619329], [-78.9679598, 39.0617976], [-78.9678597, 39.0617997], [-78.9678602, 39.0618151], [-78.9678022, 39.0618163], [-78.9678063, 39.0619362]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import Builder, UVSculptor, footprint_from_wkb, install_panelization, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000700000038d7d589f0bd53c021b88086ed87434018cc5f21f3bd53c0f205d26aed874340ef35a90df3bd53c0537cd7fbe887434073a7cf69f1bd53c08933750de98743406786e86bf1bd53c01173a48ee9874340cc7fa378f0bd53c00b6eb598e987434038d7d589f0bd53c021b88086ed874340",-78.96786557142858,39.061862000000005)
T,_th=uv_transform(ANG)
install_panelization(Builder,[True,2.2])
def build():
    # Stage 5 (judge fix): ~6 ft (1.85 m) gap reopened between 1792
    # courthouse and c.1833 addition; arched brick passageway modelled in
    # the gap (recessed arch panels both faces); c.1902 porch across the
    # addition front; both fronts given two-story bays + shutters (front
    # was largely blank); belfry enlarged with arched openings all faces.
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.2)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    # --- massing: two sections, 1.85 m gap ---
    s.walls(-7.53,-1.2,-7.7,4.72,0,7.0)    # 1792 courthouse
    s.roof_gable(-7.53,-1.2,-7.7,4.72,7.0,9.6,axis='v',over=0.3)
    s.walls(0.65,6.45,-7.7,4.72,0,7.0)     # c.1833 addition
    s.roof_gable(0.65,6.45,-7.7,4.72,7.0,9.4,axis='v',over=0.3)
    # arched passageway recessed in the gap, linking to courtyard
    s.box(-1.2,0.65,-2.6,-1.9,0,3.6,mat='accent')
    W(((0.65,-2.6),(-1.2,-2.6)),[0.5],1.5,0.1,3.3,'arch')
    W(((-1.2,-1.9),(0.65,-1.9)),[0.5],1.5,0.1,3.3,'arch')
    s.box(-1.35,0.8,-2.85,-1.65,3.6,3.85,mat='trim')  # passageway cap
    # c.1902 porch across addition front
    s.box(0.45,6.65,-9.35,-7.7,0,0.4,mat='trim')
    s.box(0.3,6.8,-9.5,-7.6,3.3,3.55,mat='trim')
    s.roof_shed_v(0.3,6.8,-9.5,-7.6,3.55,4.15,over=0.1)
    # --- openings/features: both fronts, two stories ---
    for (a,b) in (((-1.2,-7.7),(-7.53,-7.7)),((6.45,-7.7),(0.65,-7.7))):
        W((a,b),[0.18,0.82],1.05,1.0,3.6)
        W((a,b),[0.18,0.5,0.82],1.05,4.3,6.6)
    W(((-7.53,4.72),(-1.2,4.72)),[0.2,0.5,0.8],1.05,1.0,3.6)
    W(((0.65,4.72),(6.45,4.72)),[0.2,0.5,0.8],1.05,1.0,3.6)
    W(((-7.53,4.72),(-1.2,4.72)),[0.2,0.5,0.8],1.05,4.3,6.6)
    W(((0.65,4.72),(6.45,4.72)),[0.2,0.5,0.8],1.05,4.3,6.6)
    W(((-1.2,4.72),(-1.2,-7.7)),[0.15,0.85],1.0,1.0,3.6)   # gap faces
    W(((0.65,-7.7),(0.65,4.72)),[0.15,0.85],1.0,1.0,3.6)
    W(((-7.53,-7.7),(-7.53,4.72)),[0.25,0.5,0.75],1.0,1.0,3.6)
    W(((6.45,4.72),(6.45,-7.7)),[0.25,0.5,0.75],1.0,1.0,3.6)
    W(((-1.2,-7.7),(-7.53,-7.7)),[0.5],1.7,0.2,3.1,'arch')  # courthouse arch door
    W(((6.45,-7.7),(0.65,-7.7)),[0.5],1.5,0.3,2.9,'door')   # addition door under porch
    # shutters on front sash
    for cu in (-6.39,-2.34,1.69,5.41):
        for h0,h1 in ((1.0,3.6),(4.3,6.6)):
            s.box(cu-0.92,cu-0.6,-7.82,-7.7,h0,h1,mat='accent')
            s.box(cu+0.6,cu+0.92,-7.82,-7.7,h0,h1,mat='accent')
    for u in (0.75,2.35,3.95,5.55,6.4):
        s.column(u,-9.15,0.4,3.3,r=0.15,mat='trim')
    s.steps(((6.65,-9.35),(0.45,-9.35)),0.5,w=2.6,top=0.4,n=3)
    # belfry with bell, arched openings all faces
    s.walls(-5.25,-3.5,-2.35,-0.6,9.3,10.65)
    W(((-3.5,-2.35),(-5.25,-2.35)),[0.5],0.95,9.6,10.45,'arch')
    W(((-5.25,-0.6),(-3.5,-0.6)),[0.5],0.95,9.6,10.45,'arch')
    W(((-3.5,-0.6),(-3.5,-2.35)),[0.5],0.95,9.6,10.45,'arch')
    W(((-5.25,-2.35),(-5.25,-0.6)),[0.5],0.95,9.6,10.45,'arch')
    s.box(-4.72,-4.02,-1.82,-1.12,9.65,10.25,mat='accent')  # bell
    s.pyramid(-4.37,-1.47,1.2,1.2,10.65,11.6,mat='roof')
    s.cone(-4.37,-1.47,0.08,11.6,12.0,mat='trim',seg=6)
    # --- materials/refinement ---
    s.band(-7.53,-1.2,-7.7,4.72,6.58,7.0,mat='trim',off=0.07)
    s.band(-7.53,-1.2,-7.7,4.72,0,0.85,mat='trim',off=0.05)
    s.band(0.65,6.45,-7.7,4.72,6.58,7.0,mat='trim',off=0.07)
    s.band(0.65,6.45,-7.7,4.72,0,0.85,mat='trim',off=0.05)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'2 stories + gable + belfry.',photo_credit="NRHP nomination Text/Photos PDFs (see README; substitutes labelled)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=1,texture_from_stage=1,wall_color_from_stage=1))
if __name__=="__main__":
    main()
