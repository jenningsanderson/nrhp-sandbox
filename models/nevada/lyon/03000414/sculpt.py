#!/usr/bin/env python3
"""Fernley Community Church (03000414), Fernley, Nevada.
Evidence: Stucco 1-story church facing east, steep gable-front roof (asbestos shingles), lower rear el with gable roof, open entry vestibule with shallow arched opening + gable roof + vent grill, open belfry at front gable peak, 3 double-hung 1/1 windows each side + smaller el window north / secondary door south, stucco-brick chimney north between 2nd/3rd windows, 2 small rear windows. Photo 1 confirms belfry, arched porch, sign.
Match: cand0 score 36.2 (margin 12 over 24.2), 3.8 m, 122 m2, named Living Faith Christian Fellowship (current name in photo); 15.0x8.3 m E-W, front east (+u). South candidate rejected as separate building.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 0 deg.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="03000414"; NAME='Fernley Community Church'; GERS="c704b60e-bf3d-4869-8cfc-ddaaae633076"
ANG=0; EAVE=3.6; TOTAL=7.4
WALL=[0.92, 0.9, 0.84, 1]; ROOF=[0.32, 0.3, 0.3, 1]; ACCENT=[0.3, 0.32, 0.34, 1]; TEXTURE="stucco"
ANCHOR=(-119.2525933,39.60655095)
FOOTPRINTS=[
 {'gersId': 'c704b60e-bf3d-4869-8cfc-ddaaae633076', 'version': 2, 'outline': [[-119.2525066, 39.6065883], [-119.2526809, 39.606587], [-119.25268, 39.6065136], [-119.2525057, 39.6065149], [-119.2525066, 39.6065883]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000008c41711129d05dc0705177afa4cd4340ba7482ec2bd05dc0e1968fa4a4cd43409c16bce82bd05dc0244ad63ca2cd43406ee3aa0d29d05dc0b304be47a2cd43408c41711129d05dc0705177afa4cd4340",-119.2525933,39.60655095)
T,_th=uv_transform(ANG)
def massing(s):
    s.walls(-3.5,5.5,-4.1,4.1,0,3.6); s.roof_gable(-3.5,5.5,-4.1,4.1,3.6,6.6,axis='u',over=0.35)
    s.walls(-7.5,-3.5,-3.4,3.4,0,3.0); s.roof_gable(-7.5,-3.5,-3.4,3.4,3.0,5.2,axis='u',over=0.3)
    s.walls(5.5,7.5,-2.2,2.2,0,2.9,sides='NS'); s.roof_gable(5.5,7.5,-2.2,2.2,2.9,4.6,axis='u',over=0.25)
def openings(s):
    for u in (-1.5,1.2,3.9):
     s.win(((5.5,4.1),(-3.5,4.1)),(5.5-u)/9,0.95,1.3,2.9); s.win(((-3.5,-4.1),(5.5,-4.1)),(u+3.5)/9,0.95,1.3,2.9)
    s.win(((-3.5,3.4),(-7.5,3.4)),0.5,0.8,1.4,2.6)
    s.win(((-7.5,-3.4),(-3.5,-3.4)),0.5,0.95,0.1,2.3,'door')
    s.win(((7.5,-2.2),(7.5,2.2)),0.5,1.7,0.1,2.6,'arch')
    for v in (-1.6,1.6): s.win(((-7.5,3.4),(-7.5,-3.4)),(3.4-v)/6.8,0.7,1.6,2.5)
def refine(s):
    s.box(4.9,5.9,-0.75,0.75,5.9,7.0,mat='wall'); s.pyramid(5.4,0,0.95,0.95,7.0,7.9,mat='roof')
    s.win(((5.9,-0.75),(5.9,0.75)),0.5,0.85,6.15,6.85,'arch')
    s.chimney(2.55,4.05,2.5,5.6,w=0.55)
    s.win(((7.5,-2.2),(7.5,2.2)),0.5,0.9,3.55,4.15)
    s.steps(((7.5,-2.2),(7.5,2.2)),0.5,w=2.0,top=0.35,n=2)
def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 3.6/ridge 6.6/belfry 7.9 m from Photo 1 steep gable proportions; Overture height 4.87 is roof-mean, not ridge.',photo_credit='NRHP nomination Photos PDF')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
