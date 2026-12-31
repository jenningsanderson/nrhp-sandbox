#!/usr/bin/env python3
"""Hoag Gristmill and Knight House Complex (80000325), Starksboro, Addison County, VT.
Evidence: Hoag Gristmill: 2.5-story fieldstone random-ashlar mill 30ft6 x 36ft, second-floor entrance, wooden attic story rebuilt after 1896 fire with fish-scale shingles/clapboard upper walls (Sec.7).
Evidence: 6/6 and 8/8 sash, fixed six-pane upper windows, narrow brick ridge chimney, stone sluiceway/wheel pit.
Evidence: Knight House 1.5-story 5x4-bay with ells is separate footprint in complex, not modelled.
Match: reassigned: chosen 0b5efe28 90.9m, 111.5m2 h12.7 matches documented mill footprint/height; top candidates are neighbours. Chosen 0b5efe28-3142-4ace-b9ff-b291855a6307 score 0.0 dist 90.9m.
Footprint problem: complex: mill only; Knight House separate
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at -83.8 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials/refinement, stage-5 judge fix (candidate)."""
import sys
from pathlib import Path
REF="80000325"; NAME='Hoag Gristmill and Knight House Complex'; GERS="0b5efe28-3142-4ace-b9ff-b291855a6307"
ANG=-83.8; EAVE=7.2; TOTAL=10.6
WALL=[0.62, 0.55, 0.47]; ROOF=[0.34, 0.33, 0.32]; ACCENT=[0.35, 0.28, 0.22]; TEXTURE="ashlar"
ANCHOR=(-73.06720285, 44.2439626)
FOOTPRINTS=[
 {'gersId': '0b5efe28-3142-4ace-b9ff-b291855a6307', 'version': 1, 'outline': [[-73.067228, 44.243878], [-73.067124, 44.243886], [-73.067142, 44.244006], [-73.0671864, 44.2440026], [-73.0672168, 44.2440002], [-73.067245, 44.243998], [-73.0672407, 44.2439677], [-73.0672399, 44.2439623], [-73.067228, 44.243878]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000090000000858ab764d4452c0611bf164371f4640b63176c24b4452c0e4f90ca8371f4640098cf50d4c4452c08e03af963b1f46401aaf2fc84c4452c0ca91297a3b1f4640796fb1474d4452c0d69b07663b1f464073f4f8bd4d4452c00b2593533b1f464073ddefab4d4452c0e26366553a1f464020df94a84d4452c07dfa19283a1f46400858ab764d4452c0611bf164371f4640",-73.06720285,44.2439626)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    # stage-1 massing/footprint lock
    s.walls(-5.5,5.5,-4.65,4.65,0,7.2)  # stage-5: documented 30ft6x36ft
    s.roof_gable(-5.5,5.5,-4.65,4.65,7.2,10.6,axis='u')
    # stage-2 identity/openings
    W(((-5.5,-4.65),(5.5,-4.65)),[0.125, 0.375, 0.625, 0.875],1.05,1.1,3.1,'rect')
    W(((5.5,4.65),(-5.5,4.65)),[0.125, 0.375, 0.625, 0.875],1.05,1.1,3.1,'rect')
    W(((-5.5,4.65),(-5.5,-4.65)),[0.167, 0.5, 0.833],1.05,1.1,3.1,'rect')
    W(((5.5,-4.65),(5.5,4.65)),[0.167, 0.5, 0.833],1.05,1.1,3.1,'rect')
    W(((-5.5,-4.65),(5.5,-4.65)),[0.125, 0.375, 0.625, 0.875],1.05,4.2,6.4,'rect')
    W(((5.5,4.65),(-5.5,4.65)),[0.125, 0.375, 0.625, 0.875],1.05,4.2,6.4,'rect')
    W(((-5.5,4.65),(-5.5,-4.65)),[0.167, 0.5, 0.833],1.05,4.2,6.4,'rect')
    W(((5.5,-4.65),(5.5,4.65)),[0.167, 0.5, 0.833],1.05,4.2,6.4,'rect')
    pass  # stage-5: second-floor entrance below
    s.band(-5.5,5.5,-4.65,4.65,5.4,7.2,mat='trim',off=0.09)  # wooden attic story
    for u in (-3,0,3): s.win(((-5.5,-4.65),(5.5,-4.65)),(u+5.5)/11.0,1.0,5.8,6.9)
    s.chimney(0,0,9.9,11.4,w=0.45,mat='accent')  # narrow ridge chimney
    # stage-3 materials/refinement
    s.band(-5.5,5.5,-4.65,4.65,0,0.7,mat='accent',off=0.08)
    def POLY(seg,t,w,pts,mat='accent'): s.B.poly(s.T(*seg[0]),s.T(*seg[1]),t,w,pts,mat,0.10)

    # stage-5 fix: fish-scale attic courses, 2nd-floor entrance, sluiceway/wheel pit
    for z in (5.65,6.05,6.45,6.85):
        s.band(-5.5,5.5,-4.65,4.65,z,z+0.16,mat='accent',off=0.12)
    s.win(((-5.5,-4.65),(5.5,-4.65)),0.5,1.35,3.35,5.9,'door')
    for i in range(5): s.box(-0.9,0.9,-6.6+i*0.42,-6.2+i*0.42,0,0.65*(i+1),mat='trim')
    s.box(-4.6,-1.6,-7.6,-4.65,0,0.85,mat='accent')       # stone sluiceway channel
    s.box(-4.3,-1.9,-7.3,-5.0,0.85,1.0,mat='trim')
    s.box(2.2,4.6,-6.9,-4.65,0,1.5,mat='accent')          # wheel-pit stone walls
    s.cyl(3.4,-5.75,0.95,0.25,1.65,mat='trim',seg=12)     # wheel in pit
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 7.2m/ridge 10.6m from 2.5 stories; Overture height 12.7m.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
