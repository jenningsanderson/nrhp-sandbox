#!/usr/bin/env python3
"""Strong, John, House (80000326), Addison, Addison County, VT.
Evidence: John Strong House: 5x2-bay 2-story symmetrical Flemish-bond brick, hipped roof, large brick chimneys each side, central gable pediment with semi-elliptical fanlight (Sec.7).
Evidence: 12/12 sash with rubbed-brick jack arches, high water table, brick stringcourse, glazed-brick patterns, 9/9 sidelights, 1-bay gabled entrance porch on columns/pilasters.
Evidence: Rear ell volume in footprint modelled as second mass.
Match: matched (named John Strong Mansion, score 38.3, 1.7m). Chosen 9295d639-34de-4067-bcc7-0bc91814901b score 38.3 dist 1.7m.
Footprint problem: merged footprint main block + rear ell
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at -16.0 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials/refinement, stage-5 judge fix (candidate)."""
import sys
from pathlib import Path
REF="80000326"; NAME='Strong, John, House'; GERS="9295d639-34de-4067-bcc7-0bc91814901b"
ANG=-16.0; EAVE=6.8; TOTAL=9.4
WALL=[0.55, 0.3, 0.22]; ROOF=[0.34, 0.33, 0.32]; ACCENT=[0.16, 0.2, 0.24]; TEXTURE="brick"
ANCHOR=(-73.41173306666667, 44.054748)
FOOTPRINTS=[
 {'gersId': '9295d639-34de-4067-bcc7-0bc91814901b', 'version': 2, 'outline': [[-73.4117921, 44.0548339], [-73.4118197, 44.0547652], [-73.4117578, 44.0547523], [-73.4117845, 44.0546858], [-73.4116493, 44.0546578], [-73.411595, 44.054793], [-73.4117921, 44.0548339]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000007000000139040cd5a5a52c0279b17cc040746404ed603415b5a52c0bd7acb8b02074640de37633d5a5a52c0bdf0941f02074640fb1f60ad5a5a52c01e47bdf1ff064640f63a4e76585a52c054bcdb06ff0646409e0c8e92575a52c05d86ff7403074640139040cd5a5a52c0279b17cc04074640",-73.41173306666667,44.054748)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    # stage-1 massing/footprint lock
    s.walls(-7.2,9.2,-0.1,7.8,0,6.8)
    s.roof_hip(-7.2,9.2,-0.1,7.8,6.8,9.4,2.5)
    # stage-5: rear ell lowered to a subordinate volume
    s.walls(-2.1,9.2,-7.7,-0.1,0,3.7); s.roof_gable(-2.1,9.2,-7.7,-0.1,3.7,5.5,axis='u')
    # stage-2 identity/openings
    W(((-7.2,-0.1),(9.2,-0.1)),[0.1, 0.3, 0.5, 0.7, 0.9],1.05,1.1,3.2,'rect')
    W(((9.2,7.8),(-7.2,7.8)),[0.1, 0.3, 0.5, 0.7, 0.9],1.05,1.1,3.2,'rect')
    W(((-7.2,7.8),(-7.2,-0.1)),[0.25, 0.75],1.05,1.1,3.2,'rect')
    W(((9.2,-0.1),(9.2,7.8)),[0.25, 0.75],1.05,1.1,3.2,'rect')
    W(((-7.2,-0.1),(9.2,-0.1)),[0.1, 0.3, 0.5, 0.7, 0.9],1.05,4.4,6.4,'rect')
    W(((9.2,7.8),(-7.2,7.8)),[0.1, 0.3, 0.5, 0.7, 0.9],1.05,4.4,6.4,'rect')
    W(((-7.2,7.8),(-7.2,-0.1)),[0.25, 0.75],1.05,4.4,6.4,'rect')
    W(((9.2,-0.1),(9.2,7.8)),[0.25, 0.75],1.05,4.4,6.4,'rect')
    W(((-2.1,-7.7),(9.2,-7.7)),[0.125, 0.375, 0.625, 0.875],1.05,1.0,3.0,'rect')
    W(((9.2,-0.1),(-2.1,-0.1)),[0.125, 0.375, 0.625, 0.875],1.05,1.0,3.0,'rect')
    W(((-2.1,-0.1),(-2.1,-7.7)),[0.25, 0.75],1.05,1.0,3.0,'rect')
    W(((9.2,-7.7),(9.2,-0.1)),[0.25, 0.75],1.05,1.0,3.0,'rect')
    W(((-2.1,-7.7),(9.2,-7.7)),[0.125, 0.375, 0.625, 0.875],1.05,3.8,5.2,'rect')
    W(((9.2,-0.1),(-2.1,-0.1)),[0.125, 0.375, 0.625, 0.875],1.05,3.8,5.2,'rect')
    W(((-2.1,-0.1),(-2.1,-7.7)),[0.25, 0.75],1.05,3.8,5.2,'rect')
    W(((9.2,-7.7),(9.2,-0.1)),[0.25, 0.75],1.05,3.8,5.2,'rect')
    s.win(((9.2,7.8),(-7.2,7.8)),0.5,1.35,0.2,2.9,'door')
    s.box(-0.2,2.8,7.8,9.4,0,3.4,mat='wall'); s.roof_gable(-0.2,2.8,7.8,9.4,3.4,4.8,axis='v',over=0.15)
    for u in (0.1,2.5): s.column(u,9.2,0,3.4,r=0.15)
    s.win(((-7.2,7.8),(9.2,7.8)),0.5,1.6,7.2,8.4,'arch')
    # stage-3 materials/refinement
    for u in (-6.5,8.5): s.chimney(u,3.8,8.6,10.6,w=0.95,mat='accent')
    s.band(-7.2,9.2,-0.1,7.8,3.55,3.85,mat='trim',off=0.09); s.band(-7.2,9.2,-0.1,7.8,6.35,6.8,mat='trim',off=0.12)
    def POLY(seg,t,w,pts,mat='accent'): s.B.poly(s.T(*seg[0]),s.T(*seg[1]),t,w,pts,mat,0.10)

    # stage-5 fix: jack arches, stringcourse, glazed-brick pattern, sidelights/fanlight
    seg=((9.2,7.8),(-7.2,7.8))
    for t in (0.1,0.3,0.5,0.7,0.9):
        for z in (3.25,6.45): POLY(seg,t,1.4,[(-.5,z),(.5,z),(.5,z+0.3),(-.5,z+0.3)],'trim')
    s.band(-7.2,9.2,-0.1,7.8,3.55,3.9,mat='trim',off=0.14)
    for i in range(16):
        t=0.04+i*0.06
        if i%2==0: POLY(seg,t,0.42,[(-.5,3.95),(.5,3.95),(.5,4.35),(-.5,4.35)],'accent')
    s.win(seg,0.5,1.7,2.95,3.85,'arch')
    for t in (0.452,0.548): s.win(seg,t,0.34,0.3,2.9)
    for t in (0.1,0.3,0.7,0.9):
        POLY(seg,t,0.09,[(-.5,1.1),(.5,1.1),(.5,3.2),(-.5,3.2)],'trim')
        POLY(seg,t,1.05,[(-.5,2.1),(.5,2.1),(.5,2.24),(-.5,2.24)],'trim')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.8m/hip 9.4m; Overture height 6.56m is eave-scale.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
