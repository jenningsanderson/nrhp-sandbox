#!/usr/bin/env python3
"""First Freewill Baptist Church (78000209), N of Lovelock, East Alton, NH.
Evidence: Text + Photos viewed: c.1826 First Freewill Baptist Church, clapboard on cut stone, gable-front west, corner pilasters partial entablature abbreviated returns, front two 4-panel doors wide architraves, central 8/8 window, three second-story gallery windows above, four 16/12 windows each side, rear two first-story + gable light, forward belfry on clapboard tower pilasters/entablature, square flushboard belfry louvered openings, cross-gable roof weathervane, original bell. Photo front confirms proportions/belfry.
MATCH: Assumptive nearest: 66e90a39 score32.2 dist7.8m area64.3m2 11.1x6.2m; ML outline narrower/shorter than photo proportions (likely tree-truncated), flagged. Rejected 0627b0ae 15.4m east smaller/lower (outbuilding) and larger houses south/north. identity_held.
Frame: u at 0 deg from east, explicit dimensions rooted in Overture footprint
66e90a39-da72-49c4-bda1-4031734f3d3c v4 area 64.3 m2 score 32.2 dist 7.8 m.
Anchor = footprint ring vertex-mean, never NRHP point. No procedural generator."""
import sys
from pathlib import Path
REF="78000209"; NAME="First Freewill Baptist Church"; GERS="66e90a39-da72-49c4-bda1-4031734f3d3c"
ANG=0; EAVE=5.4; TOTAL=8.4
WALL=[0.93, 0.92, 0.88, 1]; ROOF=[0.3, 0.29, 0.28, 1]; ACCENT=[0.95, 0.94, 0.9, 1]; TEXTURE="clapboard"
ANCHOR=(-71.199435550,43.519099950)
FOOTPRINTS=[{'gersId': '66e90a39-da72-49c4-bda1-4031734f3d3c', 'version': 4, 'outline': [[-71.199367, 43.5190743], [-71.1993685, 43.5191276], [-71.1995041, 43.5191256], [-71.1995026, 43.5190723], [-71.199367, 43.5190743]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000b439ce6dc2cc51c0d858d30671c2454091d61874c2cc51c0b939f0c572c24540bf3ad8acc4cc51c0194229b572c24540e39d8da6c4cc51c037610cf670c24540b439ce6dc2cc51c0d858d30671c24540",-71.199435550,43.519099950)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # stage5: ML outline (11.1x6.2m) is tree-truncated; nave rebuilt at photo
    # proportions (13.0x7.6m) centred on footprint anchor -- identity still held.
    s.walls(-6.5,6.5,-3.8,3.8,0,5.4)
    s.roof_gable(-6.5,6.5,-3.8,3.8,5.4,8.4,axis='u',over=0.3)
    s.walls(-7.4,-5.6,-1.35,1.35,0,9.2)  # forward tower
    s.walls(-7.15,-5.85,-1.05,1.05,9.2,11.3)  # belfry
    # front: two doors, central window, three gallery windows (regular)
    s.win(((-6.5,-3.8),(-6.5,3.8)),0.16,0.95,0.2,2.45,'door')
    s.win(((-6.5,-3.8),(-6.5,3.8)),0.84,0.95,0.2,2.45,'door')
    s.win(((-7.4,-1.35),(-7.4,1.35)),0.5,0.95,0.9,2.7)
    for t in (0.16,0.5,0.84):
        seg=((-7.4,-1.35),(-7.4,1.35)) if t==0.5 else ((-6.5,-3.8),(-6.5,3.8))
        s.win(seg,t,0.95,3.5,5.1)
    for u in (-3.6,-0.7,2.2,4.9):  # four tall side windows, regular rhythm
        s.win(((-6.5,-3.8),(6.5,-3.8)),(u+6.5)/13.0,1.0,1.2,4.2)
        s.win(((6.5,3.8),(-6.5,3.8)),(6.5-u)/13.0,1.0,1.2,4.2)
    for t in (0.3,0.7): s.win(((6.5,-3.8),(6.5,3.8)),t,0.95,1.2,3.4)
    s.win(((6.5,-3.8),(6.5,3.8)),0.5,0.8,5.9,7.3)
    # louvered belfry openings on all four faces: dark panel + slat strips
    for seg in [((-7.15,-1.05),(-7.15,1.05)),((-5.85,1.05),(-5.85,-1.05)),
                ((-7.15,1.05),(-5.85,1.05)),((-5.85,-1.05),(-7.15,-1.05))]:
        s.win(seg,0.5,0.85,9.6,11.0,mat='roof')
        for h in (9.9,10.25,10.6): s.seg(seg[0],seg[1],h,h+0.09,mat='trim',off=0.1)
    s.roof_gable(-7.15,-5.85,-1.05,1.05,11.3,12.5,axis='v',over=0.18)  # cross-gable cap
    s.box(-6.58,-6.42,-0.08,0.08,12.5,13.4,mat='accent')  # weathervane finial
    s.band(-6.5,6.5,-3.8,3.8,0,0.55,mat='trim',off=0.05)  # cut-stone foundation
    s.band(-6.5,6.5,-3.8,3.8,5.05,5.4,mat='trim',off=0.09)  # entablature
    s.band(-7.15,-5.85,-1.05,1.05,10.95,11.3,mat='trim',off=0.08)
    s.band(-7.4,-5.6,-1.35,1.35,8.85,9.2,mat='trim',off=0.08)
    for v in (-3.8,3.8):  # corner pilasters + abbreviated returns, front
        s.box(-6.68,-6.5,v-0.22,v+0.22,0.55,5.05,mat='trim')
        s.box(-6.68,-6.1,v-0.22 if v<0 else v-0.05,v+0.05 if v<0 else v+0.22,5.05,5.4,mat='trim')
    for v in (-1.35,1.35): s.box(-7.55,-7.4,v-0.18,v+0.18,0,8.85,mat='trim')  # tower pilasters
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 5.4m/total 8.4m from nomination form/photo proportion (Overture height 5.6222243309021 not used as sole source).",photo_credit="NRHP nomination Photos PDF / web evidence in README")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
