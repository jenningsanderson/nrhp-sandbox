#!/usr/bin/env python3
"""Walters Rock Island Depot (98001147), 220 W. Nevada, Walters.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF. 1920 one-story Italianate depot, red ceramic-tile hipped roof, extended open eaves with decorative wood brackets, concrete foundation, red brick lower walls / stucco upper with brick trim and quoins, centered gabled cross-section forming bay windows both sides with 'Walters' name plate, brick chimney toward south end; west (track) fenestration sequenced in text: 12/1, pedestrian door, 12/1, bay (6/1+triple 9/1+6/1), 12/1, pedestrian door, freight door; east rear freight door, paired and bay windows; north two windows + hanging sign, south three small 6-pane. Photos 1-2 viewed.
MATCH: score 39.3, dist 0.7m, margin 39.3; 26.7x10.6m rectangle on NNW-SSE axis fits long depot plan. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at -71.2deg from east, v perpendicular. No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="98001147"; NAME='Walters Rock Island Depot'; GERS="400c0cc4-276d-4659-9c76-58967b80a9ff"
ANG=-71.2; EAVE=3.7; TOTAL=6.2
WALL=[0.78, 0.7, 0.58, 1]; ROOF=[0.58, 0.26, 0.2, 1]; ACCENT=[0.45, 0.24, 0.19, 1]; TEXTURE="stucco"
ANCHOR=(-98.31171725,34.35453775)
FOOTPRINTS=[
 {'gersId': '400c0cc4-276d-4659-9c76-58967b80a9ff', 'version': 4, 'outline': [[-98.311725, 34.354408], [-98.311616, 34.354439], [-98.31171, 34.354667], [-98.311818, 34.354637], [-98.311725, 34.354408]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000001e166a4df39358c06bb8c83d5d2d4140433a3c84f19358c0a6b6d4415e2d414084f57f0ef39358c037fc6eba652d414077137cd3f49358c0cc79c6be642d41401e166a4df39358c06bb8c83d5d2d4140",-98.31171725,34.35453775)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # massing
    s.walls(-13.3,13.3,-5.3,5.3,0,3.7)
    s.roof_hip(-13.3,13.3,-5.3,5.3,3.7,5.9,5.2,over=0.42)  # stage5: eaves no longer swallow bay/brackets
    s.walls(-2.2,2.2,-6.45,6.45,0,4.15); s.roof_gable(-2.2,2.2,-6.45,6.45,4.15,5.4,axis='v',over=0.22)  # centered bay proud both sides
    # openings/features
    for t,w,k in ((0.93,1.1,'rect'),(0.8,1.2,'door'),(0.67,1.1,'rect'),(0.32,1.1,'rect'),(0.2,1.2,'door'),(0.07,1.9,'door')):
        s.win(((13.3,-5.3),(-13.3,-5.3)),t,w,0.35 if k=='door' else 1.15,3.15,k)
    for t,w,k in ((0.92,1.1,'rect'),(0.8,1.1,'rect'),(0.67,1.1,'rect'),(0.28,1.5,'rect'),(0.1,1.9,'door')):
        s.win(((-13.3,5.3),(13.3,5.3)),t,w,0.35 if k=='door' else 1.15,3.15,k)
    for t,w in ((0.18,0.85),(0.38,0.95),(0.5,0.95),(0.62,0.95),(0.82,0.85)): s.win(((2.2,-6.45),(-2.2,-6.45)),t,w,1.05,3.25)  # stage5: triple 9/1 bay + 6/1 sides, track side
    for t in (0.3,0.5,0.7): s.win(((-2.2,6.45),(2.2,6.45)),t,0.95,1.05,3.25)
    for t in (0.3,0.7): s.win(((-13.3,5.3),(-13.3,-5.3)),t,1.1,1.2,3.0)
    for t in (0.25,0.5,0.75): s.win(((13.3,-5.3),(13.3,5.3)),t,0.8,1.7,2.7)
    # materials/refinement
    s.band(-13.3,13.3,-5.3,5.3,0,1.05,mat='accent',off=0.06)
    s.band(-13.3,13.3,-5.3,5.3,3.35,3.7,mat='trim',off=0.1)
    s.brackets(((13.3,-5.3),(-13.3,-5.3)),3.6,n=18); s.brackets(((-13.3,5.3),(13.3,5.3)),3.6,n=18)
    for i in range(13):  # larger decorative eave brackets, both long sides
        u=-12.0+i*2.0; s.box(u-0.13,u+0.13,-5.75,-5.3,3.15,3.72,mat='trim'); s.box(u-0.13,u+0.13,5.3,5.75,3.15,3.72,mat='trim')
    s.chimney(9.5,0,4.9,6.9,0.85)
    s.box(-1.7,1.7,-6.72,-6.5,4.35,4.95,mat='trim'); s.box(-1.45,1.45,-6.78,-6.7,4.48,4.82,mat='accent')  # Walters name plate, legible plate not roof
    s.box(-1.7,1.7,6.5,6.72,4.35,4.95,mat='trim')
    s.box(-13.6,-13.3,-1.6,1.6,2.9,3.5,mat='trim')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.7m/total 6.4m from nomination storeys + photo proportion; Overture height not used as truth.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
