#!/usr/bin/env python3
"""Hartford Library (94001447), Hartford, Windsor County, VT.
Evidence: Hartford Library brick + clapboard exterior, hipped asphalt roof, first-story granite sills/jack arches cream Roman-brick voussoirs (Section 7).
Evidence: Two-story square Queen Anne tower southeast corner, pyramidal asphalt roof finial.
Evidence: Granite steps, pedimented shingled arched porch central entry. Photos viewed.
Match: reassigned by exact name: 390537bb 'Hartford Library' (144m2, h11.5) 6.7m; top 1185m2 point-in footprint is merged neighbours, rejected. Chosen 390537bb-cc2c-4d26-8829-eee48d77fe10 score 58.3 dist 6.7m.
Footprint problem: assumptive-flagged reassignment, name+size converge; tower corner inferred southeast, flagged
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 88.2 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1 massing, stage-2 identity/openings,
stage-3 candidate judged HELD; stage-5 fix round applied
(pending independent re-judge, no self-score)."""
import sys
from pathlib import Path
REF="94001447"; NAME='Hartford Library'; GERS="390537bb-cc2c-4d26-8829-eee48d77fe10"
ANG=88.2; EAVE=6.6; TOTAL=10.0
WALL=[0.55, 0.3, 0.22]; ROOF=[0.34, 0.33, 0.32]; ACCENT=[0.2, 0.24, 0.28]; TEXTURE="brick"
ANCHOR=(-72.34269558000001, 43.6614992)
FOOTPRINTS=[
 {'gersId': '390537bb-cc2c-4d26-8829-eee48d77fe10', 'version': 1, 'outline': [[-72.3426218, 43.6614499], [-72.3426168, 43.661569], [-72.3427523, 43.6615719], [-72.3427573, 43.6614529], [-72.3427297, 43.6614523], [-72.3426218, 43.6614499]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000060000006379fc83ed1552c0a338ec63aad44540dac3036fed1552c01286014baed445403ec857a7ef1552c0ee395563aed44540c77d50bcef1552c014ac167daad445408c378d48ef1552c0972e0e78aad445406379fc83ed1552c0a338ec63aad44540",-72.34269558000001,43.6614992)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    # massing (footprint-rooted)
    s.walls(-5.3,7.9,-6.1,4.8,0,6.6)
    s.roof_hip(-5.3,7.9,-6.1,4.8,6.6,10.0,3.5)
    # openings / identity features
    W(((-5.3,-6.1),(7.9,-6.1)),[0.125, 0.375, 0.625, 0.875],1.05,1.1,3.6)
    W(((7.9,4.8),(-5.3,4.8)),[0.125, 0.375, 0.625, 0.875],1.05,1.1,3.6)
    W(((-5.3,4.8),(-5.3,-6.1)),[0.167, 0.5, 0.833],1.05,1.1,3.6)
    W(((7.9,-6.1),(7.9,4.8)),[0.167, 0.5, 0.833],1.05,1.1,3.6)
    W(((-5.3,-6.1),(7.9,-6.1)),[0.125, 0.375, 0.625, 0.875],1.05,4.6,6.2)
    W(((7.9,4.8),(-5.3,4.8)),[0.125, 0.375, 0.625, 0.875],1.05,4.6,6.2)
    W(((-5.3,4.8),(-5.3,-6.1)),[0.167, 0.5, 0.833],1.05,4.6,6.2)
    W(((7.9,-6.1),(7.9,4.8)),[0.167, 0.5, 0.833],1.05,4.6,6.2)
    s.win(((-5.3,-6.1),(7.9,-6.1)),0.5,1.25,0.25,2.85,'door')
    # materials / refinement
    s.band(-5.3,7.9,-6.1,4.8,6.1,6.6,mat='trim',off=0.1)

    # stage-5 fix: clapboard upper, integrated tower, arched porch, voussoirs
    s.box(-5.42,8.02,-6.22,4.92,3.95,6.6,mat='trim')
    s.band(-5.3,7.9,-6.1,4.8,3.78,4.05,mat='accent',off=0.15)
    for t in (0.125,0.375,0.625,0.875):
        s.win(((-5.3,-6.26),(7.9,-6.26)),t,1.0,4.6,6.2)
        s.win(((7.9,4.96),(-5.3,4.96)),t,1.0,4.6,6.2)
    for t in (0.167,0.5,0.833):
        s.win(((-5.46,4.8),(-5.46,-6.1)),t,1.0,4.6,6.2)
        s.win(((8.06,-6.1),(8.06,4.8)),t,1.0,4.6,6.2)
    s.box(4.7,8.05,1.6,4.95,0,3.95,mat='wall')
    s.box(4.7,8.05,1.6,4.95,3.95,10.7,mat='trim')
    s.pyramid(6.38,3.28,2.05,2.05,10.7,13.5,mat='roof')
    s.cone(6.38,3.28,0.22,13.5,14.5,mat='accent',seg=8)
    for h0,h1 in ((1.2,3.5),(4.7,6.9),(7.8,10.0)):
        s.win(((4.7,4.99),(8.05,4.99)),0.5,1.0,h0,h1,'arch')
        s.win(((8.09,1.6),(8.09,4.95)),0.5,1.0,h0,h1,'arch')
    s.roof_gable(-2.0,2.0,-7.9,-6.1,3.9,5.7,axis='v',gable='trim',over=0.14)
    s.win(((-2.0,-7.94),(2.0,-7.94)),0.5,1.7,1.4,3.75,'arch')
    for u in (-1.75,1.75): s.column(u,-7.65,0,3.9,r=0.16)
    s.steps(((-2.0,-8.15),(2.0,-8.15)),0.5,w=2.6,top=0.6,n=4)
    for u in (-3.65,-0.35,2.95,6.25):
        s.win(((-5.3,-6.16),(7.9,-6.16)),(u+5.3)/13.2,1.5,3.55,4.05,'arch',mat='trim')
        s.box(u-0.68,u+0.68,-6.28,-6.08,0.92,1.12,mat='trim')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.6m/hip 10.0m, tower 13.4m; Overture height 11.5m.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
