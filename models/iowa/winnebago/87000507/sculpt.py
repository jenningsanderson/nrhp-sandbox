#!/usr/bin/env python3
"""Round Barn, Norway Township, Off CR R60 Scarville (87000507).
True-round Johnston Brothers/Iowa-King type dairy/horse barn c.1910-20, Hillside Stock Farm: circular wall of small red clay tile lower story, larger tile above, around central clay-tile silo; conical asphalt-shingle roof in 8 sections; large hay dormer with half-conical overhang above hay doors. Boundary a circle 80 ft diameter on barn center. Photos viewed: 2-story tile cylinder, conical roof, projecting hay dormer upper right, small square windows, ground doors. footprintProblem SEVERE: nearest Overture candidates are two ML rectangles 15.8x6.6m/17x7m N and S of NRHP point, neither is the round barn (area 106/119m2 vs ~215m2 for 16.5m dia); barn may be demolished or ML-split. Modelled true-round 16.4m dia centred on nearest footprint anchor, exceeding ML outline - coordinator must verify extancy/rematch.
Stage-5 fix (2026-12-31, held pending re-judge): shallower true 8-section conical roof (apex 12.5->11.25, total 13.4->12.6), enlarged projecting hay dormer + half-cone + ground hay doors, explicit small/large clay-tile course banding; footprint/extancy gate unchanged, still HELD.
u east, v north (m); sculpt origin = footprint ring vertex-mean anchor.
No arguments; writes candidate.gltf beside itself. No generator, no photo textures."""
FOOTPRINTS=[
 {'gersId': '414c6a94-2828-406b-8241-45aef97f04f5', 'version': 4, 'outline': [[-93.59798, 43.489455], [-93.59798, 43.489395], [-93.597784, 43.489395], [-93.597784, 43.489455], [-93.59798, 43.489455]]},
]
import math, sys
from pathlib import Path
REF="87000507"; NAME="Round Barn, Norway Township"; GERS="414c6a94-2828-406b-8241-45aef97f04f5"
ANG=0; EAVE=7.8; TOTAL=12.6
WALL=[0.58, 0.32, 0.26, 1]; ROOF=[0.62, 0.6, 0.56, 1]; ACCENT=[0.3, 0.36, 0.4, 1]; TEXTURE="brick"
ANCHOR=(-93.59788200, 43.48942500)
WKB="0103000000010000000500000060eae74d456657c08dee2076a6be454060eae74d456657c0b8e9cf7ea4be45409d84d217426657c0b8e9cf7ea4be45409d84d217426657c08dee2076a6be454060eae74d456657c08dee2076a6be4540"
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization, P
from manual_lib import Builder
install_panelization(Builder,[True,2.4])
PTS=footprint_from_wkb(WKB,*ANCHOR)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.4)
    s.B.c=s.T(0,0)
    s.cyl(0,0,8.2,0,EAVE,mat='wall',seg=36)
    s.cone(0,0,9.35,EAVE,11.25,mat='roof',seg=8)  # r sized so 8 facet chords clear wall r8.2  # shallow 8-section conical roof (photo/Sec.7), was steep 28-seg cone
    s.cyl(0,0,1.5,10.9,12.15,mat='wall',seg=14); s.cone(0,0,1.85,12.15,12.6,mat='roof',seg=14)  # central silo cap
    import math as _m
    for i in range(10):
        a=_m.radians(i*36+10); u,v=8.2*_m.cos(a),8.2*_m.sin(a)
        seg=((u-1.2*_m.sin(a),v+1.2*_m.cos(a)),(u+1.2*_m.sin(a),v-1.2*_m.cos(a)))
        if i%3==0: s.win(seg,0.5,1.5,0,3.1,kind='door')
        else: s.win(seg,0.5,1.1,1.6,3.0)
        s.win(seg,0.5,0.95,5.2,6.6)
    # large projecting hay dormer SE with half-conical overhang above hay doors (photo scale)
    s.box(3.7,8.95,-4.3,1.1,6.9,10.35,mat='wall'); s.cone(7.0,-1.6,3.0,10.35,11.15,mat='roof',seg=18)
    s.win(((8.95,1.1),(8.95,-4.3)),0.5,3.1,7.25,10.05,kind='door')
    s.win(((8.35,0.2),(7.65,-3.7)),0.5,3.0,0,3.4,kind='door')  # ground hay doors below dormer, tangent to cylinder
    for _v in (-3.6,0.4): s.box(8.75,9.05,_v,_v+0.35,6.9,10.35,mat='trim')  # dormer corner boards
    s.cyl(0,0,8.32,0,0.8,mat='trim',seg=36); s.cyl(0,0,8.34,3.85,4.3,mat='trim',seg=36)  # tile story band
    for _h in (0.95,1.9,2.85): s.cyl(0,0,8.25,_h,_h+0.09,mat='accent',seg=36)   # small-tile courses, lower story
    for _h in (5.55,6.85): s.cyl(0,0,8.25,_h,_h+0.09,mat='accent',seg=36)       # larger-tile courses, upper story
    s.cyl(0,0,8.45,EAVE-0.25,EAVE+0.05,mat='trim',seg=28)
    return s.B.g
if __name__=="__main__":
    spec=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"hand-sculpted from nomination/photos; see README",photo_credit="NRHP nomination Photos PDF")
    print(write_model(spec,build(),HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5,extras={"held":True,"stage":5,"status":"held-pending-rejudge","heldReason":"held pending re-judge (stage-5 fix); footprintProblem evidence in README; anchor unverified"}))
