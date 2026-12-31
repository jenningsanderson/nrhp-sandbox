#!/usr/bin/env python3
"""First Congregational Church of Cornwall Parsonage (15000376), Cornwall, Addison County, VT.
Evidence: Cornwall Parsonage: 3x3-bay 2.5-story gable-front sidehall dwelling, two-part south ell, slate foundation/roof, wood clapboard, plain corner boards, boxed cornice returns (Sec.7).
Evidence: Regular 6/6 sash, triangular multi-light east gable window, off-centre interior brick ridge chimney, ell chimneys.
Evidence: Queen Anne entry porch at east first bay, c.1900 north entry vestibule, enclosed west full-width shed porch; ell 1.5-story north + 1-story south.
Match: confident (point-in-footprint, score 90). Chosen 33f33392-249c-4030-854f-7132cedca56b score 90.0 dist 0.0m.
Footprint problem: merged footprint main block + ell; porches modelled as additions
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 5.3 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials/refinement (candidate)."""
import sys
from pathlib import Path
REF="15000376"; NAME='First Congregational Church of Cornwall Parsonage'; GERS="33f33392-249c-4030-854f-7132cedca56b"
ANG=5.3; EAVE=6.6; TOTAL=9.6
WALL=[0.97, 0.97, 0.95]; ROOF=[0.40, 0.42, 0.45]; ACCENT=[0.32, 0.44, 0.52]; TEXTURE="clapboard"
ANCHOR=(-73.210268475, 43.960711125)
FOOTPRINTS=[
 {'gersId': '33f33392-249c-4030-854f-7132cedca56b', 'version': 1, 'outline': [[-73.2101576, 43.9608074], [-73.2103731, 43.960793], [-73.2103611, 43.9607001], [-73.2103404, 43.9607015], [-73.2103309, 43.9606277], [-73.2102148, 43.9606354], [-73.2102243, 43.9607093], [-73.2101456, 43.9607146], [-73.2101576, 43.9608074]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000900000060c0dc38734d52c09d60a4bcfbfa4540521dbcc0764d52c0e59cd843fbfa45407036678e764d52c0c8618b38f8fa4540c4c19437764d52c0ecdb4944f8fa4540a635bc0f764d52c0dc9035d9f5fa4540a7c8c628744d52c0a030cd19f6fa4540c4549f50744d52c0453bb885f8fa45407ed98706734d52c016e52db2f8fa454060c0dc38734d52c09d60a4bcfbfa4540",-73.210268475,43.960711125)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    # massing/footprint lock
    s.walls(-7.5,9.8,-0.5,9.8,0,6.6)
    s.roof_gable(-7.5,9.8,-0.5,9.8,6.6,9.6,axis='u')
    s.walls(-5.8,3.5,-8.7,-0.5,0,4.6)
    s.roof_gable(-5.8,3.5,-8.7,-0.5,4.6,7.0,axis='v')
    # identity/openings
    W(((-7.5,-0.5),(9.8,-0.5)),[0.167, 0.5, 0.833],1.22,1.1,3.1,'rect')
    W(((9.8,9.8),(-7.5,9.8)),[0.167, 0.5, 0.833],1.22,1.1,3.1,'rect')
    W(((-7.5,9.8),(-7.5,-0.5)),[0.167, 0.5, 0.833],1.22,1.1,3.1,'rect')
    W(((9.8,-0.5),(9.8,9.8)),[0.167, 0.5, 0.833],1.22,1.1,3.1,'rect')
    W(((-7.5,-0.5),(9.8,-0.5)),[0.167, 0.5, 0.833],1.22,4.2,6.2,'rect')
    W(((9.8,9.8),(-7.5,9.8)),[0.167, 0.5, 0.833],1.22,4.2,6.2,'rect')
    W(((-7.5,9.8),(-7.5,-0.5)),[0.167, 0.5, 0.833],1.22,4.2,6.2,'rect')
    W(((9.8,-0.5),(9.8,9.8)),[0.167, 0.5, 0.833],1.22,4.2,6.2,'rect')
    W(((-5.8,-8.7),(3.5,-8.7)),[0.25, 0.75],1.22,1.0,2.9,'rect')
    W(((3.5,-0.5),(-5.8,-0.5)),[0.25, 0.75],1.22,1.0,2.9,'rect')
    W(((-5.8,-0.5),(-5.8,-8.7)),[0.167, 0.5, 0.833],1.22,1.0,2.9,'rect')
    W(((3.5,-8.7),(3.5,-0.5)),[0.167, 0.5, 0.833],1.22,1.0,2.9,'rect')
    W(((-5.8,-8.7),(3.5,-8.7)),[0.25, 0.75],1.22,3.6,4.8,'rect')
    W(((3.5,-0.5),(-5.8,-0.5)),[0.25, 0.75],1.22,3.6,4.8,'rect')
    W(((-5.8,-0.5),(-5.8,-8.7)),[0.167, 0.5, 0.833],1.22,3.6,4.8,'rect')
    W(((3.5,-8.7),(3.5,-0.5)),[0.167, 0.5, 0.833],1.22,3.6,4.8,'rect')
    s.win(((9.8,-0.5),(9.8,9.8)),0.2,1.35,0.2,2.9,'door')
    s.box(9.8,11.3,1.1,4.3,0,0.22,mat='trim'); s.pyramid(10.55,2.7,1.05,1.9,3.0,3.95,mat='roof')
    s.win(((9.8,-0.5),(9.8,9.8)),0.5,1.5,7.3,8.85,'disc')
    s.box(-7.5,9.8,9.8,11.0,0,3.0,mat='wall'); s.roof_shed_v(-7.5,9.8,9.8,11.0,3.4,3.0)
    # materials/refinement + stage-5 fix round (judge-addison-a HELD)
    s.chimney(3.0,4.6,8.6,10.4,w=0.62,mat='wall'); s.chimney(-1.0,-0.5,6.0,8.0,w=0.58,mat='wall')
    s.band(-7.5,9.8,-0.5,9.8,6.2,6.6,mat='trim',off=0.1)
    for v in (1.35,4.05): s.column(11.15,v,0,3.0,r=0.16)
    s.rail(((11.15,1.35),(11.15,4.05)),0.2,1.0,n=8); s.brackets(((11.2,1.1),(11.2,4.3)),2.95,n=6)
    s.box(-2.0,1.5,9.8,11.1,0,3.1,mat='wall'); s.win(((-2.0,11.1),(1.5,11.1)),0.5,1.1,0.15,2.7,'door')
    for u in (-5.5,-1.5,2.5,6.5): s.win(((-7.5,11.0),(9.8,11.0)),(u+7.5)/17.3,1.15,1.0,2.7,'rect')
    s.band(-5.8,3.5,-8.7,-0.5,4.25,4.6,mat='trim',off=0.10); s.band(-7.5,9.8,-0.5,9.8,0,0.55,mat='trim',off=0.07)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.6m/ridge 9.6m from 2.5 stories; Overture height 7.1m.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
