#!/usr/bin/env python3
""" Wilson School (917 E. Main St., Mannington).
Evidence: Section7: Wilson School Collegiate Gothic, symmetrical two-story rectangular raised basement, red brick common bond, 4ft watertable sandstone band, center section projects 2ft, sandstone four-centered arch recessed double entry, ribbon window 5x 6/6 above, crenellated parapet sandstone cap ball finials corners, rear porch. Other-name museum candidate. Footprint 204m2 with rear notch; model flat parapet block.
MATCH: Top candidate score 90.0, dist 0.0m, area 204.9m2, name West Augusta Historical Society Museum, evidence ['point-in-footprint', 'dist 0.0m']; flag: other-name museum match.
Frame u at 1 deg from east, v 90 deg CCW, front read on -v (inference where nomination orientation not tied to footprint); anchor = footprint ring vertex-mean, never NRHP point. No procedural generator; explicit dimensions from evidence. Gaps labelled. Held pending independent judge (no self-judge)."""
import math, sys
from pathlib import Path
REF="01001331"; NAME='Wilson School'; GERS="546a8f1a-3f34-4a2d-9efe-78d4633ae8b0"
ANG=1; EAVE=8.6; TOTAL=10.6
WALL=[0.55, 0.3, 0.24, 1]; ROOF=[0.61, 0.61, 0.59, 1]; ACCENT=[0.2, 0.26, 0.3, 1]; TEXTURE="brick"
ANCHOR=(-80.3345322, 39.52562126666666)
FOOTPRINTS=[
 {'gersId': '546a8f1a-3f34-4a2d-9efe-78d4633ae8b0', 'version': 1, 'outline': [[-80.3344121, 39.5256758], [-80.334688, 39.5256719], [-80.3346863, 39.5255979], [-80.3345839, 39.5255993], [-80.3345835, 39.5255815], [-80.3345065, 39.5255826], [-80.334507, 39.5256026], [-80.3344104, 39.525604], [-80.3344121, 39.5256758]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import Builder, UVSculptor, footprint_from_wkb, install_panelization, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000009000000bf380202671554c03aa6385849c34340469737876b1554c08d76813749c34340d53a16806b1554c053acbfca46c34340291197d2691554c077267ed646c34340ff91e9d0691554c0faf02c4146c343402a73f38d681554c05f2c674a46c343401e520c90681554c0a6d82cf246c343404edce0fa661554c0ca52ebfd46c34340bf380202671554c03aa6385849c34340",-80.3345322,39.52562126666666)
T,_th=uv_transform(ANG)
install_panelization(Builder,[True,2.2])
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.2)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    # --- massing ---
    s.walls(-12.57,9.71,-3.51,5.03,0,8.6)
    for _rv in range(-33,48,23):  # flat roof: long strips + parapet (stage-6, reads flat not hip)
        s.box(-12.37,9.51,_rv/10,min(_rv/10+2.3,4.83),8.6,9.25,mat='roof')
    s.band(-12.57,9.71,-3.51,5.03,8.6,9.4,mat='wall',off=0.05)
    # --- openings/features ---
    W(((9.71,-3.51),(-12.57,-3.51)),[0.8891, 0.8465, 0.8039, 0.7612, 0.7186, 0.281, 0.2383, 0.1957, 0.1531, 0.1104],0.78,1.45,4.0)  # 5-wide 6/6 ribbon windows, each flanking section, story 1
    W(((-12.57,5.03),(9.71,5.03)),[0.125, 0.375, 0.625, 0.875],1.7,1.4,4.0)  # rear bays
    W(((9.71,5.03),(9.71,-3.51)),[0.167, 0.5, 0.833],1.7,1.4,4.0)  # side bays
    W(((-12.57,-3.51),(-12.57,5.03)),[0.167, 0.5, 0.833],1.7,1.4,4.0)  # side bays
    W(((9.71,-3.51),(-12.57,-3.51)),[0.8891, 0.8465, 0.8039, 0.7612, 0.7186, 0.281, 0.2383, 0.1957, 0.1531, 0.1104],0.78,5.0,7.8)  # 5-wide ribbon windows story 2
    W(((9.71,-4.15),(-12.57,-4.15)),[0.566, 0.5, 0.434],0.82,5.0,6.3)  # center ribbon 3 (lower row)
    W(((9.71,-4.15),(-12.57,-4.15)),[0.566, 0.5, 0.434],0.82,6.5,7.8)  # center ribbon +3 (upper row)
    W(((-12.57,5.03),(9.71,5.03)),[0.125, 0.375, 0.625, 0.875],1.7,5.0,7.8)  # rear bays
    W(((9.71,5.03),(9.71,-3.51)),[0.167, 0.5, 0.833],1.7,5.0,7.8)  # side bays
    W(((-12.57,-3.51),(-12.57,5.03)),[0.167, 0.5, 0.833],1.7,5.0,7.8)  # side bays
    W(((9.71,-4.15),(-12.57,-4.15)),[0.5],2.4,0.15,3.55,'arch')  # sandstone four-centered arch surround
    W(((9.71,-4.15),(-12.57,-4.15)),[0.5],1.8,0.15,3.1,'door')  # recessed double entry
    # --- materials/refinement ---
    s.band(-12.57,9.71,-3.51,5.03,8.18,8.6,mat='trim',off=0.07)  # cornice/eave band
    s.band(-12.57,9.71,-3.51,5.03,0,1.22,mat='trim',off=0.05)  # foundation/watertable
    s.band(-12.57,9.71,-3.51,5.03,8.6,9.4,mat='trim',off=0.09)  # parapet coping
    s.band(-12.57,9.71,-3.51,5.03,4.5,4.78,mat='trim',off=0.05)  # floor band
    # --- stage-5 fix: projecting center, crenellated parapet, finials, ribbon surrounds ---
    s.walls(-4.3,1.44,-4.15,-3.35,0,8.6)  # center section projects 2 ft
    s.box(-4.3,1.44,-4.15,-3.3,8.6,9.85,mat='wall')  # raised center parapet
    s.box(-4.48,1.62,-4.33,-3.12,9.85,10.02,mat='trim')  # sandstone cap
    for _u in [x*1.12-12.0 for x in range(20)]:  # crenellation merlons, front
        if -4.6<_u<1.7: continue
        s.box(_u,_u+0.56,-3.7,-3.32,9.4,9.88,mat='trim')
    for _u in (-3.9,-2.5,-1.1,0.3):  # center merlons
        s.box(_u,_u+0.56,-4.32,-3.94,10.02,10.42,mat='trim')
    for _uu in (-12.57,9.71):  # side merlons
        for _v in (-2.6,-1.2,0.2,1.6,3.0,4.4):
            s.box(_uu-0.19,_uu+0.19,_v,_v+0.56,9.4,9.88,mat='trim')
    for _u,_v,_h in [(-12.57,-3.51,9.88),(9.71,-3.51,9.88),(-12.57,5.03,9.88),(9.71,5.03,9.88),
                     (-4.3,-4.15,10.02),(1.44,-4.15,10.02)]:  # ball finials
        s.cyl(_u,_v,0.15,_h,_h+0.22,mat='trim',seg=8)
        s.cyl(_u,_v,0.27,_h+0.22,_h+0.48,mat='trim',seg=10)
        s.cyl(_u,_v,0.16,_h+0.48,_h+0.6,mat='trim',seg=8)
    s.steps(((1.44,-4.15),(-4.3,-4.15)),0.5,w=2.6,top=0.3,n=3)
    W(((9.71,-3.51),(-12.57,-3.51)),[0.14,0.86],1.1,0.35,1.05)  # basement windows
    s.box(-3.4,0.6,5.03,6.35,0,0.3,mat='trim')  # rear porch deck
    s.box(-3.55,0.75,4.95,6.5,3.15,3.4,mat='roof')
    for _u in (-3.2,0.4): s.column(_u,6.15,0.3,3.15,r=0.13,mat='trim')
    # --- stage-6 fix: legible 6/6 ribbon sash + four-centered arch surround ---
    for _c in (-10.9,-9.95,-9.0,-8.05,-7.1,3.65,4.6,5.55,6.5,7.45):  # sash piers between ribbon lights
        for _h0,_h1 in [(1.45,4.0),(5.0,7.8)]:
            s.box(_c-0.09,_c+0.09,-3.70,-3.46,_h0,_h1,mat='trim')
    for _a,_b in [(-11.6,-6.4),(2.95,8.15)]:  # ribbon meeting rails, lintels, sills
        for _h in (2.72,6.4):
            s.box(_a,_b,-3.70,-3.46,_h,_h+0.16,mat='trim')
        for _h in (1.28,4.0,4.83,7.8):
            s.box(_a,_b,-3.72,-3.44,_h,_h+0.18,mat='trim')
    for _h in (5.62,7.12):  # center ribbon rails
        s.box(-3.15,0.3,-4.34,-4.10,_h,_h+0.15,mat='trim')
    for _u in (-2.78,-0.08):  # sandstone arch piers
        s.box(_u-0.28,_u+0.28,-4.42,-4.08,0,3.25,mat='trim')
    for _w,_h in [(2.9,3.25),(2.3,3.55),(1.5,3.82)]:  # stepped four-centered arch head
        s.box(-1.43-_w/2,-1.43+_w/2,-4.42,-4.08,_h,_h+0.3,mat='trim')
    s.box(-1.62,-1.24,-4.48,-4.04,3.55,4.25,mat='trim')  # keystone
    for _u in (-12.57,9.71):  # side sash crosses (oversized panels -> sash)
        for _v in (-2.08,0.76,3.6):
            for _h0,_h1 in [(1.4,4.0),(5.0,7.8)]:
                s.box(_u-0.14,_u+0.14,_v-0.09,_v+0.09,_h0,_h1,mat='trim')
                s.box(_u-0.14,_u+0.14,_v-0.85,_v+0.85,(_h0+_h1)/2,(_h0+_h1)/2+0.15,mat='trim')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'2 stories raised basement + crenellated parapet.',photo_credit="NRHP nomination Text/Photos PDFs (see README; substitutes labelled)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=1,texture_from_stage=1,wall_color_from_stage=1))
if __name__=="__main__":
    main()
