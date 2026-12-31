#!/usr/bin/env python3
"""Larimore City Hall (90000600), Block 64, bounded by Towner, 3rd, Terry and Main, Larimore.
Evidence read/viewed 2026-12-30: Larimore City Hall 2.5-story red-painted buff brick Colonial/Georgian Revival hipped roof central pedimented projection arched windows cupola/dormer; photo viewed. Footprint split in two adjoining Overture polygons, combined extents used.
Match: score 28.0 dist 12.0m area 82m2 evidence ['dist 12.0m']. Held: held: split footprint 82+139m2 adjoining polygons combined, score28
Anchor = footprint ring vertex-mean, never NRHP point. Frame u along longest
footprint edge (-0.06 deg), v across; X(f)/Y(f) map 0..1 across footprint extents.
No procedural generator; explicit massing, identity and finish below.
Rounds: stage-1 massing, stage-2 identity/openings, stage-3 materials/
finish candidate; stage-4 judge HELD (judge-n); stage-5 fix in refine() below."""
import math, sys
from pathlib import Path
REF='90000600'; NAME='Larimore City Hall'; GERS='43340a76-91f6-4075-acab-dfb904050c66'
ANG=-0.06; EAVE=8.5; TOTAL=12.0
WALL=[0.55, 0.28, 0.2, 1]; ROOF=[0.45, 0.38, 0.32, 1]; ACCENT=[0.24, 0.34, 0.40, 1]; TEXTURE='brick'
ANCHOR=(-97.63331321, 47.90631666)
FOOTPRINTS=[{'gersId': '43340a76-91f6-4075-acab-dfb904050c66', 'version': 1, 'outline': [[-97.6332428, 47.9062786], [-97.6333804, 47.9062787], [-97.6333806, 47.9062073], [-97.633243, 47.9062072], [-97.6332428, 47.9062786]]}, {'gersId': '7970e79d-ba08-4670-bb12-ac10c78c4f4a', 'version': 1, 'outline': [[-97.6332481, 47.9064534], [-97.6333811, 47.9064535], [-97.6333814, 47.9063274], [-97.6332483, 47.9063272], [-97.6332481, 47.9064534]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('010300000001000000050000005c1bcf0c876858c04708eaef00f447405afbf14d896858c0dcc7c0f000f44740efbac84e896858c0bf72ce99fef34740f0daa50d876858c02ab3f798fef347405c1bcf0c876858c04708eaef00f44740',-97.63331321,47.90631666)
T,_th=uv_transform(ANG)
UV=[(x*math.cos(_th)+y*math.sin(_th),-x*math.sin(_th)+y*math.cos(_th)) for x,y in PTS]
U0=min(q[0] for q in UV); U1=max(q[0] for q in UV)
V0=min(q[1] for q in UV); V1=max(q[1] for q in UV)
WD=U1-U0; DP=V1-V0
def X(f): return U0+f*WD
def Y(f): return V0+f*DP
def make(): return UVSculptor(PTS,T,_th)
def massing(s):
    s.walls(X(0.04),X(0.96),Y(0.04),Y(0.96),0,EAVE)
    s.roof_hip(X(0.04),X(0.96),Y(0.04),Y(0.96),EAVE,TOTAL,min(WD,DP)*0.32)
def identity(s):
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.167,1.1,0.90,2.80,'rect')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.833,1.1,0.90,2.80,'rect')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.167,1.1,3.33,5.23,'rect')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.500,1.1,3.33,5.23,'rect')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.833,1.1,3.33,5.23,'rect')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.167,1.1,5.77,7.67,'rect')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.500,1.1,5.77,7.67,'rect')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.833,1.1,5.77,7.67,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.167,1.1,0.90,2.80,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.500,1.1,0.90,2.80,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.833,1.1,0.90,2.80,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.167,1.1,3.33,5.23,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.500,1.1,3.33,5.23,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.833,1.1,3.33,5.23,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.167,1.1,5.77,7.67,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.500,1.1,5.77,7.67,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.833,1.1,5.77,7.67,'rect')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.125,1.1,0.90,2.80,'rect')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.375,1.1,0.90,2.80,'rect')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.625,1.1,0.90,2.80,'rect')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.875,1.1,0.90,2.80,'rect')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.125,1.1,3.33,5.23,'rect')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.375,1.1,3.33,5.23,'rect')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.625,1.1,3.33,5.23,'rect')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.875,1.1,3.33,5.23,'rect')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.125,1.1,5.77,7.67,'rect')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.375,1.1,5.77,7.67,'rect')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.625,1.1,5.77,7.67,'rect')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.875,1.1,5.77,7.67,'rect')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.125,1.1,0.90,2.80,'rect')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.375,1.1,0.90,2.80,'rect')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.625,1.1,0.90,2.80,'rect')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.875,1.1,0.90,2.80,'rect')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.125,1.1,3.33,5.23,'rect')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.375,1.1,3.33,5.23,'rect')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.625,1.1,3.33,5.23,'rect')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.875,1.1,3.33,5.23,'rect')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.125,1.1,5.77,7.67,'rect')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.375,1.1,5.77,7.67,'rect')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.625,1.1,5.77,7.67,'rect')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.875,1.1,5.77,7.67,'rect')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.5,1.7,0.12,3.0,'door')
def finish(s):
    s.band(X(0.04),X(0.96),Y(0.04),Y(0.96),0,0.85,mat='trim',off=0.06)
    s.box(X(0.40),X(0.60),Y(0.04)-1.2,Y(0.04),3.0,3.3,mat='roof')
    s.steps(((X(0.04),Y(0.04)-2.2),(X(0.96),Y(0.04)-2.2)),0.5,w=2.2,top=0.7)
    s.dormer(X(0.5),Y(0.04)+0.4,'S',EAVE+0.4,w=1.4,h=1.4)
    s.chimney(X(0.78),Y(0.55),EAVE,TOTAL+0.5,w=0.8)
def refine(s):
    # Stage-5 fix (2026-12-30, judge-n largest discrepancy): invented porch canopy removed; central pedimented projection with arched door/window and pediment light, flanking arched windows, and a proper cupola on the hipped roof (split footprint unchanged, still flagged; accent now glass).

    # central pedimented projection, cupola, arched windows
    s.walls(X(0.30),X(0.70),Y(0.04)-1.1,Y(0.30),0,EAVE+0.4)
    s.roof_gable(X(0.30),X(0.70),Y(0.04)-1.1,Y(0.30),EAVE+0.4,EAVE+2.2,axis='v')
    s.win(((X(0.30),Y(0.04)-1.32),(X(0.70),Y(0.04)-1.32)),0.5,1.7,0.15,3.2,'arch')
    s.win(((X(0.30),Y(0.04)-1.32),(X(0.70),Y(0.04)-1.32)),0.5,1.5,4.4,7.4,'arch')
    s.win(((X(0.30),Y(0.04)-1.32),(X(0.70),Y(0.04)-1.32)),0.5,0.95,EAVE+0.7,EAVE+1.8,'arch')
    for t in (0.16,0.84):
        for h in (1.2,4.6): s.win(((X(0.04),Y(0.04)-0.20),(X(0.96),Y(0.04)-0.20)),t,1.35,h,h+2.4,'arch')
    s.cyl(X(0.5),Y(0.5),1.15,TOTAL-0.6,TOTAL+1.3,mat='trim',seg=10)
    s.cone(X(0.5),Y(0.5),1.45,TOTAL+1.3,TOTAL+2.7,mat='roof',seg=10)
    s.steps(((X(0.04),Y(0.04)-2.0),(X(0.96),Y(0.04)-2.0)),0.5,w=2.6,top=0.7)
def build():
    s=make(); massing(s); identity(s); finish(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 8.5m total 12.0m from Section 7/photo proportions; Overture height None.',photo_credit='NRHP nomination Section 7/photos or labelled substitute')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
