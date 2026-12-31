#!/usr/bin/env python3
"""Williamson House (85001324), Messer Rd., Goshen.
Evidence read/viewed: NPS nomination Section 7 text + Photos PDF. c.1850 1.5-story knee-wall house, main 38x30ft 5x4 bays clapboard granite foundation 6/6 plain surrounds; entrance in ell 31x30ft 4x3 recessed for porch; sugar house behind, barn across Messer Rd. Photo north+west: tall gable main, ell lower left, chimney, shutters. Sketch map: house east of Messer Rd, barn west, sugar house NE.
MATCH: Chosen eea5d86a score46.3 dist23.7m polygon-overlap area165.1m2 height7.0m, east of road per sketch; confident. Rejected fa76562b 201m2 NE (sugar-house/outbuilding position), 2620775b 312m2 west across road = barn.
Frame: u at 8.0deg from east, v=u+90deg; anchor=footprint ring vertex-mean, never NRHP point.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="85001324"; NAME="Williamson House"; GERS="eea5d86a-cf88-4677-994f-b69caef30b0c"
ANG=8.0; EAVE=4.2; TOTAL=7.6
WALL=[0.45, 0.38, 0.32, 1]; ROOF=[0.28, 0.26, 0.25, 1]; ACCENT=[0.16, 0.19, 0.17, 1]; TEXTURE="clapboard"  # Stage 5: darkened to photo facade, dark shutters
ANCHOR=(-72.1132952,43.3335050)
FOOTPRINTS=[{'gersId': 'eea5d86a-cf88-4677-994f-b69caef30b0c', 'version': 2, 'outline': [[-72.113201, 43.3334594], [-72.1132236, 43.3335688], [-72.1133895, 43.3335507], [-72.1133669, 43.3334413], [-72.113201, 43.3334594]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000f83768af3e0752c09bc530ccaeaa4540aac8320e3f0752c0a57be761b2aa45406d8d08c6410752c06a0712cab1aa4540bbfc3d67410752c05f515b34aeaa4540f83768af3e0752c09bc530ccaeaa4540",-72.1132952,43.3335050)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-6.8,4.8,-4.6,4.6,0,4.2); s.roof_gable(-6.8,4.8,-4.6,4.6,4.2,7.6,axis='u',over=.35)
    s.walls(-1,6.8,-6.6,2.0,0,2.95); s.roof_gable(-1,6.8,-6.6,2.0,2.95,5.05,axis='u',over=.3)  # stage6: ell shifted forward/lowered so its roof terminates against main front slope with a clean valley read
    F=((-6.8,-4.6),(4.8,-4.6))
    for u in (-5.6,-3.3,-1.0,1.3,3.6): s.win(F,(u+6.8)/11.6,.85,1.0,2.7)
    for t in (.32,.68):  # Stage 5: gable end two-over-two per photo (was three + attic row)
        s.win(((-6.8,4.6),(-6.8,-4.6)),t,.85,1.0,2.7); s.win(((-6.8,4.6),(-6.8,-4.6)),t,.75,4.7,6.0)
    E=((-1,-6.6),(6.8,-6.6))
    for u in (0.4,4.9): s.win(E,(u+1)/7.8,.85,.9,2.5)
    s.win(E,3.9/7.8,1.0,0,2.45,'door')
    for t in (.3,.7): s.win(((6.8,-6.6),(6.8,2.0)),t,.8,.9,2.5)
    s.chimney(-4.5,0,6.8,8.4,.85,mat='accent')
    s.band(-6.8,4.8,-4.6,4.6,0,.6,mat='accent',off=.07)
    s.box(-1,6.8,-7.4,-6.6,2.6,2.85,mat='trim')
    for u in (-0.6,2.9,6.4): s.column(u,-7.15,0,2.6,.09)
    s.steps(E,3.9/7.8,w=1.7,top=.5,n=3)
    for u in (-5.6,-3.3,-1.0,1.3,3.6):  # main front shutters, regular
        s.box(u-.68,u-.45,-4.78,-4.6,1.0,2.7,mat='accent'); s.box(u+.45,u+.68,-4.78,-4.6,1.0,2.7,mat='accent')
    for u in (0.4,4.9):  # ell front shutters
        s.box(u-.68,u-.45,-6.78,-6.6,.9,2.5,mat='accent'); s.box(u+.45,u+.68,-6.78,-6.6,.9,2.5,mat='accent')
    s.band(-1,6.8,-6.6,2.0,0,.55,mat='accent',off=.07); s.box(6.66,6.94,-6.74,-6.46,0,2.95,mat='trim')  # ell foundation/corner read
    RB=((-6.8,4.6),(4.8,4.6))  # stage6: main rear five-bay 6/6 rhythm (was blank)
    for u in (-5.6,-3.3,-1.0,1.3,3.6): s.win(RB,(u+6.8)/11.6,.85,1.0,2.7)
    for u in (5.2,6.2): s.win(((4.8,2.0),(6.8,2.0)),(u-4.8)/2,.7,.9,2.5)  # ell rear exposed east part
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"knee-wall 1.5-story; Overture height 7.0m corroborates ridge ~7.6; no Overture height used except as noted.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
