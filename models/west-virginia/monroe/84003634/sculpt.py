#!/usr/bin/env python3
""" Estill, Wallace, Sr., House (WV 122, Union).
Evidence: Section7+photo: 1773 stone block 20.5x25.5ft + frame addition total 20.5x48ft front, 5-bay (3 stone+2 clapboard), medium gable raised-seam metal, exterior stone end chimneys, gable attic windows, 1-story rear ell 16x24ft, three porches, front porch c.1915 classical columns. Footprint 181m2; model stone+frame as one mass with stone texture note (single wall mat limitation), rear ell, front porch.
MATCH: Top candidate score 38.6, dist 1.4m, area 181.5m2, name None, evidence ['dist 1.4m']; flag: stone+frame single-material limitation.
Frame u at 23 deg from east, v 90 deg CCW, front read on -v (inference where nomination orientation not tied to footprint); anchor = footprint ring vertex-mean, never NRHP point. No procedural generator; explicit dimensions from evidence. Gaps labelled. Stage-5 fix after independent judge HELD (fixer did not judge); held pending independent re-judge."""
import math, sys
from pathlib import Path
REF="84003634"; NAME='Estill, Wallace, Sr., House'; GERS="80f25093-016e-46ca-a371-f841570a7a47"
ANG=23; EAVE=6.2; TOTAL=9.6
WALL=[0.62, 0.58, 0.5, 1]; ROOF=[0.45, 0.46, 0.47, 1]; ACCENT=[0.2, 0.24, 0.28, 1]; TEXTURE="stone"
ANCHOR=(-80.62838047142857, 37.52627594285714)
FOOTPRINTS=[
 {'gersId': '80f25093-016e-46ca-a371-f841570a7a47', 'version': 4, 'outline': [[-80.6282765, 37.5262544], [-80.6283402, 37.5263734], [-80.6284516, 37.5263359], [-80.6284139, 37.5262656], [-80.6284653, 37.5262483], [-80.6284393, 37.5261996], [-80.6282765, 37.5262544]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import Builder, UVSculptor, footprint_from_wkb, install_panelization, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000070000001a16a3ae352854c024b0de4d5cc34240c670d0b9362854c0fe3d1d3460c342409c470f8d382854c0f99a8af95ec342408436efee372854c04281d2ab5cc34240ef8a85c6382854c0ad09b31a5cc342405a417859382854c08a952c825ac342401a16a3ae352854c024b0de4d5cc34240",-80.62838047142857,37.52627594285714)
T,_th=uv_transform(ANG)
install_panelization(Builder,[True,2.2])
def build():
    # Stage 5 (judge fix): documented two-material composition restored -
    # 1773 stone block (3 bays, stone texture) vs frame/clapboard addition
    # (2 bays, pale trim material + horizontal clapboard shadow lines, frame
    # rear ell); massive exterior stone end chimneys from the ground (were
    # floating), attic gable windows, classical porch columns + entablature.
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.2)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    # --- massing: stone 3-bay + frame 2-bay under one gable, frame rear ell ---
    s.walls(-7.31,0.9,-3.63,4.97,0,6.2,mat='wall')    # stone block
    s.walls(0.9,6.74,-3.63,4.97,0,6.2,mat='trim')     # frame addition
    s.roof_gable(-7.31,6.74,-3.63,4.97,6.2,8.8,axis='u',over=0.35)
    s.walls(0.5,6.74,4.97,8.27,0,3.4,mat='trim')      # frame rear ell
    s.roof_shed_v(0.5,6.74,4.97,8.27,4.2,3.4,over=0.3)
    s.box(-6.75,6.18,-5.43,-3.63,0,0.35,mat='trim')   # porch deck
    s.box(-6.9,6.33,-5.55,-3.55,3.25,3.5,mat='trim')  # porch entablature
    s.roof_shed_v(-6.9,6.33,-5.55,-3.55,3.5,4.15,over=0.1)
    # clapboard shadow lines on frame front + frame gable end
    for i in range(9):
        h=0.7+i*0.62
        s.box(0.95,6.7,-3.72,-3.63,h,h+0.07,mat='wall')
        s.box(6.74,6.83,-3.55,4.9,h,h+0.07,mat='wall')
    s.box(0.82,0.98,-3.75,5.05,0,6.2,mat='trim')  # material break pilaster
    # --- openings/features ---
    W(((6.74,-3.63),(-7.31,-3.63)),[0.1,0.3,0.7,0.9],1.05,1.0,3.2)
    W(((-7.31,4.97),(6.74,4.97)),[0.125,0.375,0.625,0.875],1.05,1.0,3.2)
    W(((6.74,4.97),(6.74,-3.63)),[0.25,0.75],1.05,1.0,3.2)
    W(((-7.31,-3.63),(-7.31,4.97)),[0.25,0.75],1.05,1.0,3.2)
    W(((6.74,-3.63),(-7.31,-3.63)),[0.1,0.3,0.5,0.7,0.9],1.05,3.9,5.8)
    W(((-7.31,4.97),(6.74,4.97)),[0.125,0.375,0.625,0.875],1.05,3.9,5.8)
    W(((6.74,4.97),(6.74,-3.63)),[0.25,0.75],1.05,3.9,5.8)
    W(((-7.31,-3.63),(-7.31,4.97)),[0.25,0.75],1.05,3.9,5.8)
    W(((6.74,4.97),(0.5,4.97)),[0.25,0.5,0.75],0.95,1.1,3.1)
    W(((6.74,8.27),(6.74,4.97)),[0.3,0.7],0.95,1.1,3.1)
    W(((6.74,-3.63),(-7.31,-3.63)),[0.5],1.2,0.25,2.7,'door')
    W(((-7.31,-1.0),(-7.31,2.3)),[0.5],0.7,6.7,7.7)   # stone attic window
    W(((6.74,2.3),(6.74,-1.0)),[0.5],0.7,6.7,7.7)      # frame attic window
    for u in (-6.55,-3.4,-0.25,2.9,5.95):
        s.column(u,-5.2,0.35,3.25,r=0.17,mat='trim')
        s.box(u-0.24,u+0.24,-5.44,-4.96,3.05,3.25,mat='trim')
    s.steps(((6.18,-5.43),(-6.75,-5.43)),0.5,w=2.2,top=0.35,n=3)
    s.chimney(-7.75,0.67,0,9.6,w=1.25,mat='wall')  # exterior stone, from ground
    s.chimney(7.18,0.67,0,9.6,w=1.25,mat='wall')
    # --- materials/refinement ---
    s.band(-7.31,6.74,-3.63,4.97,5.78,6.2,mat='trim',off=0.07)
    s.band(-7.31,6.74,-3.63,4.97,0,0.85,mat='trim',off=0.05)
    s.band(0.5,6.74,4.97,8.27,2.98,3.4,mat='trim',off=0.07)
    s.band(0.5,6.74,4.97,8.27,0,0.85,mat='trim',off=0.05)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'2 stories + medium gable; photo proportion.',photo_credit="NRHP nomination Text/Photos PDFs (see README; substitutes labelled)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=1,texture_from_stage=1,wall_color_from_stage=1))
if __name__=="__main__":
    main()
