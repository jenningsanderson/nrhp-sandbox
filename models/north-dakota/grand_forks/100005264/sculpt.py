#!/usr/bin/env python3
"""West Elementary School (100005264), 615 North 25th St., Grand Forks.
Evidence read/viewed 2026-12-30: Mid-Century Schools MPS: one-story brick flat-roof elementary school, Overture class school, 1 floor. Nomination PDFs placeholders - substitute evidence labelled.
Match: certain: point-in-footprint, score 90, 2225.6m2, class school. Anchor = footprint ring vertex-mean, never NRHP point.
Frame u along principal footprint edge (0.16 deg), v across; X(f)/Y(f) map 0..1 across footprint extents in that frame.
No procedural generator; explicit massing, identity and finish below.
Rounds: stage-1 massing, stage-2 identity/openings, stage-3 materials/
finish candidate; stage-4 judge HELD (judge-m); stage-5 fix in refine() below."""
import math, sys
from pathlib import Path
REF='100005264'; NAME='West Elementary School'; GERS='96551645-7e2f-4cd5-822a-dee3be50fcca'
ANG=0.16; EAVE=4.6; TOTAL=5.1
WALL=[0.58, 0.36, 0.28, 1]; ROOF=[0.32, 0.32, 0.32, 1]; ACCENT=[0.85, 0.82, 0.75, 1]; TEXTURE='brick'
ANCHOR=(-97.0631926562,47.9258028313)
FOOTPRINTS=[{"gersId": '96551645-7e2f-4cd5-822a-dee3be50fcca', "version": 4, "outline": [[-97.0628383, 47.9260439], [-97.0636828, 47.9260423], [-97.0636822, 47.9259005], [-97.0635722, 47.9259007], [-97.0635722, 47.925891], [-97.063572, 47.9258464], [-97.0632419, 47.925847], [-97.0632415, 47.925757], [-97.0630925, 47.9257573], [-97.063091, 47.9254145], [-97.063048, 47.9254146], [-97.0628423, 47.925415], [-97.0628442, 47.9258525], [-97.0629615, 47.9258523], [-97.062962, 47.925955], [-97.0628379, 47.9259553], [-97.0628383, 47.9260439]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('01030000000100000011000000ebdbee8a054458c08594449b88f6474055d40561134458c0379bd88d88f647409795815e134458c0ce6c57e883f64740d3fb2191114458c0f8eb04ea83f64740d3fb2191114458c09354a69883f647403e3c4b90114458c0468f842282f64740290fc1270c4458c0c30c8d2782f64740009013260c4458c0838593347ff64740dd0720b5094458c042c417377ff64740016bd5ae094458c0425f7afb73f6474001857afa084458c0d71e51fc73f647408cd3b59b054458c02a1dacff73f6474092efada3054458c0bd35b05582f647400edaab8f074458c094b6025482f6474002b9c491074458c0aa4885b185f64740c25c4189054458c0688709b485f64740ebdbee8a054458c08594449b88f64740',-97.0631926562,47.9258028313)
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
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.042,1.8,0.90,3.01,'rect')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.125,1.8,0.90,3.01,'rect')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.208,1.8,0.90,3.01,'rect')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.292,1.8,0.90,3.01,'rect')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.375,1.8,0.90,3.01,'rect')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.458,1.8,0.90,3.01,'rect')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.625,1.8,0.90,3.01,'rect')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.708,1.8,0.90,3.01,'rect')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.792,1.8,0.90,3.01,'rect')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.875,1.8,0.90,3.01,'rect')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.958,1.8,0.90,3.01,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.042,1.8,0.90,3.01,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.125,1.8,0.90,3.01,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.208,1.8,0.90,3.01,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.292,1.8,0.90,3.01,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.375,1.8,0.90,3.01,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.458,1.8,0.90,3.01,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.542,1.8,0.90,3.01,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.625,1.8,0.90,3.01,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.708,1.8,0.90,3.01,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.792,1.8,0.90,3.01,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.875,1.8,0.90,3.01,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.958,1.8,0.90,3.01,'rect')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.083,1.8,0.90,3.01,'rect')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.25,1.8,0.90,3.01,'rect')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.417,1.8,0.90,3.01,'rect')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.583,1.8,0.90,3.01,'rect')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.75,1.8,0.90,3.01,'rect')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.917,1.8,0.90,3.01,'rect')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.083,1.8,0.90,3.01,'rect')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.25,1.8,0.90,3.01,'rect')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.417,1.8,0.90,3.01,'rect')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.583,1.8,0.90,3.01,'rect')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.75,1.8,0.90,3.01,'rect')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.917,1.8,0.90,3.01,'rect')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.5,1.7,0.12,2.30,'door')
def finish(s):
    s.band(X(0.04),X(0.96),Y(0.04),Y(0.96),0,0.8,mat='trim',off=0.06)
    s.band(X(0.04),X(0.96),Y(0.04),Y(0.96),EAVE-0.5,EAVE+0.05,mat='trim',off=0.10)
    s.box(X(0.36),X(0.64),Y(0.04-0.02),Y(0.04),EAVE-0.9,EAVE-0.25,mat='trim')
    s.steps(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.5,w=3.0,top=0.7,n=3)
def refine(s):
    # Stage-5 fix (2026-12-30, judge-m largest discrepancy): S classroom ribbon with piers and projecting glazed entrance/canopy on the certain footprint (repeated N).

    s.seg((X(0.06),Y(0.04)-0.20),(X(0.94),Y(0.04)-0.20),1.45,3.3,'accent')
    for i in range(17): s.box(X(0.06+0.055*i)-0.14,X(0.06+0.055*i)+0.14,Y(0.04)-0.34,Y(0.04)-0.05,0.7,EAVE,mat='trim')
    s.box(X(0.41),X(0.59),Y(0.04)-1.8,Y(0.04),0,3.8,mat='accent')
    s.box(X(0.38),X(0.62),Y(0.04)-2.2,Y(0.04),3.8,4.1,mat='trim')
    s.win(((X(0.41),Y(0.04)-1.85),(X(0.59),Y(0.04)-1.85)),0.5,3.4,0.12,3.4,'door')
    s.seg((X(0.06),Y(0.96)+0.20),(X(0.94),Y(0.96)+0.20),1.45,3.3,'accent')
def build():
    s=make(); massing(s); identity(s); finish(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 4.6m, total 5.1m from Section 7/photo proportions; Overture height 4.563170433044434.',photo_credit='NRHP nomination Section 7/photos or labelled substitute')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
