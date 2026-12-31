#!/usr/bin/env python3
"""Valley Junior High School (100005262), 2100 5th Ave. North, Grand Forks.
Evidence read/viewed 2026-12-30: Mid-Century Schools MPS: one-story brick flat-roof junior high. Nomination PDFs placeholders - substitute evidence labelled; replacement school/demolition of existing reported 2024-2026 in search results, footprint may mix old/new.
Match: reassigned: 9978.5m2 school footprint c37d232a 30.9m from point (candidate list house-scale nearest rejected). Anchor = footprint ring vertex-mean, never NRHP point.
Frame u along principal footprint edge (-89.98 deg), v across; X(f)/Y(f) map 0..1 across footprint extents in that frame.
No procedural generator; explicit massing, identity and finish below.
Rounds: stage-1 massing, stage-2 identity/openings, stage-3 materials/
finish candidate; stage-4 judge HELD (judge-m); stage-5 fix in refine() below."""
import math, sys
from pathlib import Path
REF='100005262'; NAME='Valley Junior High School'; GERS='c37d232a-0723-431b-88c0-87d90b4149f7'
ANG=-89.98; EAVE=5.2; TOTAL=5.9
WALL=[0.58, 0.36, 0.28, 1]; ROOF=[0.32, 0.32, 0.32, 1]; ACCENT=[0.85, 0.82, 0.75, 1]; TEXTURE='brick'
ANCHOR=(-97.0564797444,47.9250853611)
FOOTPRINTS=[{"gersId": 'c37d232a-0723-431b-88c0-87d90b4149f7', "version": 2, "outline": [[-97.0575789, 47.924925], [-97.0575772, 47.9246016], [-97.0568375, 47.9245916], [-97.0568381, 47.924729], [-97.0563746, 47.9247299], [-97.0563744, 47.9246678], [-97.0561081, 47.9246682], [-97.0561075, 47.9244683], [-97.0556497, 47.9244688], [-97.0556498, 47.9245136], [-97.0555806, 47.9245137], [-97.055581, 47.925448], [-97.0555224, 47.925448], [-97.0555224, 47.9255311], [-97.0558495, 47.9255311], [-97.0558495, 47.9254425], [-97.0557976, 47.9254425], [-97.0557972, 47.9249202], [-97.0561727, 47.9249201], [-97.0561731, 47.9253429], [-97.056109, 47.9253429], [-97.0561093, 47.9254759], [-97.0564907, 47.9254755], [-97.0564904, 47.925342], [-97.0564478, 47.9253421], [-97.056446, 47.9249258], [-97.0567931, 47.9249251], [-97.0567949, 47.9253141], [-97.0571466, 47.9253133], [-97.057147, 47.925405], [-97.0572898, 47.9254047], [-97.0572894, 47.9253233], [-97.0575623, 47.9253227], [-97.0575615, 47.9251653], [-97.0573262, 47.9251659], [-97.057325, 47.9249255], [-97.0575789, 47.924925]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('01030000000100000025000000231c695faf4358c05c2041f163f64740b2bf4758af4358c026ea605859f64740eeebc039a34358c002147e0459f64740ac2a453ca34358c0d65416855df64740ced435a49b4358c01211a38c5df6474039155fa39b4358c00755b4835bf647409ba26d46974358c05a530f875bf64740dc63e943974358c028582dfa54f647401062c2c38f4358c010165ffe54f64740dac12dc48f4358c0865a2e7656f64740b1d2eea18e4358c01b1a057756f64740db519ca38e4358c006137f1475f64740820cd3ad8d4358c006137f1475f64740820cd3ad8d4358c028f796cd77f64740deffc709934358c028f796cd77f64740deffc709934358c00cea5be674f6474080cc1830924358c00cea5be674f64740564d6b2e924358c07434fdc863f64740655b6155984358c0df7426c863f647408eda0e57984358c0fb8adaa271f64740b900344a974358c0fb8adaa271f647401820764b974358c03bde89fe75f64740cd412b8b9d4358c0e7df2efb75f647406e22e9899d4358c0c0ce4d9b71f6474098bb3bd79c4358c0558e249c71f647405cffaecf9c4358c0021df7f763f64740dcc8867fa24358c0f1df17f263f6474018851387a24358c08b0343b170f64740f784364aa84358c0e4068daa70f647402104e44ba84358c00647c9ab73f647403e59d6a2aa4358c0480845a973f6474014da28a1aa4358c008dd6ffe70f64740e2fec819af4358c08b5f67f970f647408f006e16af4358c0707209d16bf647400e8d823bab4358c0edef11d66bf64740910f7a36ab4358c044de72f563f64740231c695faf4358c05c2041f163f64740',-97.0564797444,47.9250853611)
T,_th=uv_transform(ANG)
UV=[[x*math.cos(_th)+y*math.sin(_th),-x*math.sin(_th)+y*math.cos(_th)] for x,y in PTS]
U0=min(q[0] for q in UV); U1=max(q[0] for q in UV)
V0=min(q[1] for q in UV); V1=max(q[1] for q in UV)
WD=U1-U0; DP=V1-V0
def X(f): return U0+f*WD
def Y(f): return V0+f*DP
def make(): return UVSculptor(PTS,T,_th)
def massing(s):
    s.walls(X(0.04),X(0.96),Y(0.04),Y(0.96),0,EAVE)
    s.prism([(X(0.04),Y(0.04)),(X(0.96),Y(0.04)),(X(0.96),Y(0.96)),(X(0.04),Y(0.96))],EAVE,EAVE+0.35,mat='roof',cap='roof')
def identity(s):
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.036,1.8,0.90,3.10,'rect')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.107,1.8,0.90,3.10,'rect')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.179,1.8,0.90,3.10,'rect')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.25,1.8,0.90,3.10,'rect')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.321,1.8,0.90,3.10,'rect')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.393,1.8,0.90,3.10,'rect')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.464,1.8,0.90,3.10,'rect')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.607,1.8,0.90,3.10,'rect')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.679,1.8,0.90,3.10,'rect')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.75,1.8,0.90,3.10,'rect')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.821,1.8,0.90,3.10,'rect')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.893,1.8,0.90,3.10,'rect')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.964,1.8,0.90,3.10,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.036,1.8,0.90,3.10,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.107,1.8,0.90,3.10,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.179,1.8,0.90,3.10,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.25,1.8,0.90,3.10,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.321,1.8,0.90,3.10,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.393,1.8,0.90,3.10,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.464,1.8,0.90,3.10,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.536,1.8,0.90,3.10,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.607,1.8,0.90,3.10,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.679,1.8,0.90,3.10,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.75,1.8,0.90,3.10,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.821,1.8,0.90,3.10,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.893,1.8,0.90,3.10,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.964,1.8,0.90,3.10,'rect')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.071,1.8,0.90,3.10,'rect')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.214,1.8,0.90,3.10,'rect')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.357,1.8,0.90,3.10,'rect')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.5,1.8,0.90,3.10,'rect')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.643,1.8,0.90,3.10,'rect')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.786,1.8,0.90,3.10,'rect')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.929,1.8,0.90,3.10,'rect')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.071,1.8,0.90,3.10,'rect')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.214,1.8,0.90,3.10,'rect')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.357,1.8,0.90,3.10,'rect')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.5,1.8,0.90,3.10,'rect')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.643,1.8,0.90,3.10,'rect')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.786,1.8,0.90,3.10,'rect')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.929,1.8,0.90,3.10,'rect')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.5,1.7,0.12,2.60,'door')
def finish(s):
    s.band(X(0.04),X(0.96),Y(0.04),Y(0.96),0,0.8,mat='trim',off=0.06)
    s.band(X(0.04),X(0.96),Y(0.04),Y(0.96),EAVE-0.5,EAVE+0.05,mat='trim',off=0.10)
    s.box(X(0.36),X(0.64),Y(0.04-0.02),Y(0.04),EAVE-0.9,EAVE-0.25,mat='trim')
    s.steps(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.5,w=3.0,top=0.7,n=3)
def refine(s):
    # Stage-5 fix (2026-12-30, judge-m largest discrepancy): classroom ribbon with piers, projecting glazed entrance/canopy and raised central parapet block (merged/oversize footprint identity unresolved, still flagged).

    # legible entrance + classroom ribbon; stepped parapet separates historic core read
    s.seg((X(0.06),Y(0.04)-0.20),(X(0.94),Y(0.04)-0.20),1.6,3.7,'accent')
    for i in range(25): s.box(X(0.06+0.037*i)-0.15,X(0.06+0.037*i)+0.15,Y(0.04)-0.34,Y(0.04)-0.05,0.7,EAVE,mat='trim')
    s.box(X(0.43),X(0.57),Y(0.04)-1.9,Y(0.04),0,4.5,mat='accent')
    s.box(X(0.40),X(0.60),Y(0.04)-2.4,Y(0.04),4.5,4.85,mat='trim')
    s.win(((X(0.43),Y(0.04)-1.95),(X(0.57),Y(0.04)-1.95)),0.5,3.6,0.12,3.9,'door')
    s.box(X(0.34),X(0.66),Y(0.04)-0.3,Y(0.30),EAVE,EAVE+0.85,mat='wall')
    s.seg((X(0.06),Y(0.96)+0.20),(X(0.94),Y(0.96)+0.20),1.6,3.7,'accent')
def build():
    s=make(); massing(s); identity(s); finish(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 5.2m, total 5.9m from Section 7/photo proportions; Overture height 5.1437506675720215.',photo_credit='NRHP nomination Section 7/photos or labelled substitute')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
