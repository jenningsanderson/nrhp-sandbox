#!/usr/bin/env python3
""" Byrnside--Beirne--Johnson House (Co. Rd. 13 S of Union, Union).
Evidence: Section7: large 2.5-story five-bay front, two-story rear wing, T plan, cut limestone foundation + large limestone gable-end chimneys, south front two-story gable-end porch c.1900 shingled gable turned posts/balustrade, board-and-batten white siding decorative belt, standing-seam tin roof, 2/2 sash green louvered shutters, partial return cornice, rear wing porches. Footprint 236m2 T-ish; model main+rear wing.
MATCH: Top candidate score 38.6, dist 1.4m, area 236.9m2, name None, evidence ['dist 1.4m']; flag: T-plan approximated in rotated frame.
Frame u at -61 deg from east, v 90 deg CCW, front read on -v (inference where nomination orientation not tied to footprint); anchor = footprint ring vertex-mean, never NRHP point. No procedural generator; explicit dimensions from evidence. Gaps labelled. Stage-5 fix after judge HELD 3.20; stage-6 fix after re-judge HELD 3.40 (fixer did not judge); held pending independent re-judge."""
import math, sys
from pathlib import Path
REF="93001358"; NAME='Byrnside--Beirne--Johnson House'; GERS="f8988fd0-346a-4468-bd40-ec068b0b2c3e"
ANG=-61; EAVE=7.4; TOTAL=11.2
WALL=[0.93, 0.91, 0.86, 1]; ROOF=[0.5, 0.52, 0.53, 1]; ACCENT=[0.18, 0.3, 0.22, 1]; TEXTURE="clapboard"
ANCHOR=(-80.53839832222222, 37.575128388888885)
FOOTPRINTS=[
 {'gersId': 'f8988fd0-346a-4468-bd40-ec068b0b2c3e', 'version': 4, 'outline': [[-80.538471, 37.5751953], [-80.5384289, 37.5751339], [-80.53846, 37.5751205], [-80.5384087, 37.5750457], [-80.5383683, 37.575063], [-80.5383633, 37.5750558], [-80.5382577, 37.5751012], [-80.538356, 37.5752448], [-80.538471, 37.5751953]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import Builder, UVSculptor, footprint_from_wkb, install_panelization, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000090000000bb6114f762254c00d28e5ff9fc94240292e7d9e752254c014a9d5fc9dc94240118dee20762254c02c616d8c9dc942407198c349752254c04b9af5189bc94240006d50a0742254c0e01115aa9bc9424077b7578b742254c00430af6d9bc942407e946cd0722254c0f7f186ea9cc94240be66b96c742254c0d798219fa1c942400bb6114f762254c00d28e5ff9fc94240",-80.53839832222222,37.575128388888885)
T,_th=uv_transform(ANG)
install_panelization(Builder,[True,2.2])
def build():
    # Stage 5 (judge fix): two-story porch rebuilt attached, turned posts/
    # balustrades, shingled porch gable; limestone end chimneys; battens.
    # Stage 6 (re-judge fix, fixer did not judge): documented main roof is a
    # side gable -- "large limestone chimneys centered on the gable ends",
    # "partial return of the cornice" at the gable ends, standing-seam tin.
    # Panelized slope quads fanned diagonally and read hip/pyramidal, so
    # slopes are now single planes (gable_panel_step=None) with an explicit
    # ridge cap, barge trim up both gable slopes and partial-return cornice
    # at the eaves; porch gable shingle bands, thicker turned posts, lower
    # side balustrades and an upper balcony door make the two-story south
    # porch legible; rear-wing upper windows + brick chimney added.
    s=UVSculptor(PTS,T,_th,gable_panel_step=None)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    # --- massing ---
    s.walls(-8.67,7.73,-4.5,2.87,0,7.4)
    s.roof_gable(-8.67,7.73,-4.5,2.87,7.4,10.6,axis='u',over=0.35)
    s.box(-9.02,8.08,-1.02,-0.61,10.52,10.74,mat='roof')   # ridge cap, full length
    for ue in (-8.67,7.73):  # barge trim + partial-return cornice, gable ends
        sgn=-1 if ue<0 else 1
        for v0 in (-4.85,2.22):
            s.B.roof_quad('trim',(T(ue+sgn*0.02,v0),7.42),(T(ue+sgn*0.24,v0),7.42),
                          (T(ue+sgn*0.24,-0.815),10.62),(T(ue+sgn*0.02,-0.815),10.62))
        s.box(min(ue,ue+sgn*0.28),max(ue,ue+sgn*0.28),-4.85,2.22,7.12,7.42,mat='trim')
        s.box(ue-1.1,ue+1.1,-4.72,-4.42,7.12,7.42,mat='trim')  # cornice return, front
        s.box(ue-1.1,ue+1.1,2.65,2.95,7.12,7.42,mat='trim')    # cornice return, rear
    s.walls(-3.75,2.81,2.87,9.06,0,6.4)
    s.roof_gable(-3.75,2.81,2.87,9.06,6.4,9.0,axis='v',over=0.35)
    # two-story porch, attached to front wall
    s.box(-3.5,2.55,-6.85,-4.5,0,0.4,mat='trim')        # lower deck
    s.box(-3.5,2.55,-6.85,-4.5,3.55,3.8,mat='trim')     # upper deck / lower ceiling
    s.box(-3.65,2.7,-7.0,-4.4,6.55,6.8,mat='trim')      # entablature
    s.roof_gable(-3.65,2.7,-7.0,-4.4,6.8,8.15,axis='v',over=0.15)  # shingled gable
    for h in (6.98,7.28,7.58,7.86):  # squared/scalloped shingle bands, porch gable
        hw=3.02*(8.15-h)/1.35
        s.box(-0.475-hw,-0.475+hw,-6.94,-6.84,h,h+0.1,mat='trim')
    # board-and-batten vertical strips on front
    u=-8.3
    while u<7.5:
        if not (-3.6<u<2.65):
            s.box(u,u+0.09,-4.59,-4.5,0.4,7.0,mat='trim')
        u+=0.85
    # --- openings/features ---
    W(((7.73,-4.5),(-8.67,-4.5)),[0.1,0.3,0.7,0.9],1.05,1.0,3.4)
    W(((-8.67,2.87),(7.73,2.87)),[0.125,0.375,0.625,0.875],1.05,1.0,3.4)
    W(((7.73,2.87),(7.73,-4.5)),[0.167,0.5,0.833],1.05,1.0,3.4)
    W(((-8.67,-4.5),(-8.67,2.87)),[0.167,0.5,0.833],1.05,1.0,3.4)
    W(((7.73,-4.5),(-8.67,-4.5)),[0.1,0.3,0.7,0.9],1.05,4.2,6.6)
    W(((7.73,-4.5),(-8.67,-4.5)),[0.5],1.3,3.85,6.35,'door')  # upper porch door
    W(((-8.67,2.87),(7.73,2.87)),[0.125,0.375,0.625,0.875],1.05,4.2,6.6)
    W(((7.73,2.87),(7.73,-4.5)),[0.167,0.5,0.833],1.05,4.2,6.6)
    W(((-8.67,-4.5),(-8.67,2.87)),[0.167,0.5,0.833],1.05,4.2,6.6)
    W(((2.81,2.87),(-3.75,2.87)),[0.25,0.5,0.75],0.95,1.1,3.1)
    W(((2.81,9.06),(2.81,2.87)),[0.3,0.7],0.95,1.1,3.1)
    W(((-3.75,9.06),(-3.75,2.87)),[0.3,0.7],0.95,1.1,3.1)
    W(((-3.75,9.06),(2.81,9.06)),[0.3,0.7],0.95,1.1,3.1)
    W(((2.81,9.06),(2.81,2.87)),[0.3,0.7],0.95,4.0,5.9)
    W(((-3.75,9.06),(-3.75,2.87)),[0.3,0.7],0.95,4.0,5.9)
    W(((-3.75,9.06),(2.81,9.06)),[0.3,0.7],0.95,4.0,5.9)
    s.chimney(-0.47,6.0,0,9.7,w=0.95,mat='wall')  # rear-wing brick chimney (kitchen/dining)
    W(((7.73,-4.5),(-8.67,-4.5)),[0.5],1.5,0.25,2.7,'door')
    # green louvered shutters flanking front sash
    for cu in (-7.03,-3.75,2.81,6.09):
        for h0,h1 in ((1.0,3.4),(4.2,6.6)):
            s.box(cu-0.95,cu-0.6,-4.62,-4.5,h0,h1,mat='accent')
            s.box(cu+0.6,cu+0.95,-4.62,-4.5,h0,h1,mat='accent')
    for u in (-3.3,-1.35,0.6,2.35):
        s.column(u,-6.6,0.4,3.55,r=0.21,mat='trim')
        s.column(u,-6.6,3.8,6.55,r=0.2,mat='trim')
        s.box(u-0.2,u+0.2,-6.8,-6.4,1.85,2.05,mat='trim')   # turned-post collar
        s.box(u-0.2,u+0.2,-6.8,-6.4,5.05,5.25,mat='trim')
    s.rail(((-3.4,-6.72),(2.45,-6.72)),0.4,1.3,n=15)    # lower balustrade
    s.rail(((-3.4,-6.72),(2.45,-6.72)),3.8,4.7,n=15)    # upper balustrade
    s.rail(((-3.42,-6.72),(-3.42,-4.6)),0.4,1.3,n=6)
    s.rail(((2.47,-6.72),(2.47,-4.6)),0.4,1.3,n=6)
    s.rail(((-3.42,-6.72),(-3.42,-4.6)),3.8,4.7,n=6)
    s.rail(((2.47,-6.72),(2.47,-4.6)),3.8,4.7,n=6)
    s.steps(((2.55,-6.85),(-3.5,-6.85)),0.5,w=2.4,top=0.4,n=3)
    # large limestone end chimneys from ground, stone banding
    for cu in (-9.05,8.1):
        s.chimney(cu,-0.81,0,11.2,w=1.45,mat='trim')
        for h in (2.2,4.4,6.6,8.8):
            s.box(cu-0.78,cu+0.78,-1.59,-0.03,h,h+0.12,mat='wall')
    # --- materials/refinement ---
    s.band(-8.67,7.73,-4.5,2.87,6.98,7.4,mat='trim',off=0.07)
    s.band(-8.67,7.73,-4.5,2.87,0,0.85,mat='trim',off=0.05)
    s.band(-3.75,2.81,2.87,9.06,5.98,6.4,mat='trim',off=0.07)
    s.band(-3.75,2.81,2.87,9.06,0,0.85,mat='trim',off=0.05)
    s.band(-8.67,7.73,-4.5,2.87,3.8,4.08,mat='trim',off=0.05)  # decorative belt
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'2.5 stories + steep gable.',photo_credit="NRHP nomination Text/Photos PDFs (see README; substitutes labelled)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=1,texture_from_stage=1,wall_color_from_stage=1))
if __name__=="__main__":
    main()
