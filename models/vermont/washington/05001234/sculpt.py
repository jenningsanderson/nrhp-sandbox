#!/usr/bin/env python3
"""Worcester Town Hall (05001234), Worcester, Washington County, VT.
Evidence: 1912 2.5-story gable-front vernacular frame town hall, Queen Anne details, clapboard, grey standing-seam metal roof, concrete foundation (Section 7).
Evidence: Front (west): full-width hipped porch on four turned posts, centred double-leaf door, paired 1/1 windows 2nd floor, triangular louvered vent and oversized cornice returns in gable, sign board.
Evidence: North/south 4 bays paired windows both floors; one-story rear addition full width, shallow gable roof, brick chimney on north slope. Photos PDF is placeholder (not digitized); text only.
Match: reassigned-assumptive: nearest footprint 0177b5f7 at 27.9m, 22x8.8m rectangle matching gable-front hall + rear addition; next candidate 49m2 rejected as too small. Chosen 0177b5f7-b5d8-4551-9af0-1db3a4dd3ece score 12.1 dist 27.9m.
Footprint problem: assumptive match (score 12.1, no road/name evidence in extract); plan/distance converge, flagged for judge
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at -12.8 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials/refinement, stage-5 judge fix (candidate)."""
import sys
from pathlib import Path
REF="05001234"; NAME='Worcester Town Hall'; GERS="0177b5f7-b5d8-4551-9af0-1db3a4dd3ece"
ANG=-12.8; EAVE=6.8; TOTAL=10.0
WALL=[0.93, 0.91, 0.86]; ROOF=[0.46, 0.48, 0.5]; ACCENT=[0.14, 0.18, 0.21]; TEXTURE="clapboard"
ANCHOR=(-72.549527225, 44.3755835)
FOOTPRINTS=[
 {'gersId': '0177b5f7-b5d8-4551-9af0-1db3a4dd3ece', 'version': 1, 'outline': [[-72.5496502, 44.375644], [-72.5496743, 44.375567], [-72.5494042, 44.375523], [-72.5493802, 44.3756], [-72.5496502, 44.375644]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000005a4f08782d2352c02578431a15304640e97c1ddd2d2352c0793a5794123046403ed23b70292352c0aaf23d23113046407a04920b292352c055302aa9133046405a4f08782d2352c02578431a15304640",-72.549527225,44.3755835)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def BX(u0,u1,v0,v1,h0,h1,mat='trim'):
        s.prism([(u0,v0),(u1,v0),(u1,v1),(u0,v1)],h0,h1,mat=mat,cap=mat)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    # stage-1 massing/footprint lock
    s.walls(-11,4,-4.4,4.4,0,6.8)
    s.roof_gable(-11,4,-4.4,4.4,6.8,10.0,axis='u')
    s.walls(4,11,-4.4,4.4,0,3.4)
    s.roof_gable(4,11,-4.4,4.4,3.4,4.65,axis='u')
    # stage-2 identity/openings
    W(((-11,-4.4),(4,-4.4)),[0.125, 0.375, 0.625, 0.875],1.5,1.0,2.9)
    W(((4,4.4),(-11,4.4)),[0.125, 0.375, 0.625, 0.875],1.5,1.0,2.9)
    W(((-11,4.4),(-11,-4.4)),[0.167, 0.5, 0.833],1.5,1.0,2.9)
    W(((4,-4.4),(4,4.4)),[0.167, 0.5, 0.833],1.5,1.0,2.9)
    W(((-11,-4.4),(4,-4.4)),[0.125, 0.375, 0.625, 0.875],1.5,4.1,6.1)
    W(((4,4.4),(-11,4.4)),[0.125, 0.375, 0.625, 0.875],1.5,4.1,6.1)
    W(((-11,4.4),(-11,-4.4)),[0.167, 0.5, 0.833],1.5,4.1,6.1)
    W(((4,-4.4),(4,4.4)),[0.167, 0.5, 0.833],1.5,4.1,6.1)
    W(((4,-4.4),(11,-4.4)),[0.167, 0.5, 0.833],1.5,1.0,2.8)
    W(((11,4.4),(4,4.4)),[0.167, 0.5, 0.833],1.5,1.0,2.8)
    W(((4,4.4),(4,-4.4)),[0.25, 0.75],1.5,1.0,2.8)
    W(((11,-4.4),(11,4.4)),[0.25, 0.75],1.5,1.0,2.8)
    s.win(((-11,4.4),(-11,-4.4)),0.5,1.25,0.25,2.85,'door')
    s.roof_hip(-12.9,-10.8,-4.7,4.7,3.05,4.05,0.95); BX(-12.75,-10.95,-4.55,4.55,2.82,3.08,mat='trim')
    for v in (-4.0,-1.4,1.4,4.0): s.column(-12.45,v,0,2.85,r=0.17)
    s.win(((-11,4.4),(-11,-4.4)),0.5,1.4,7.6,9.0)
    s.steps(((-11,4.4),(-11,-4.4)),0.5,w=2.0,top=0.4,n=2)
    # stage-3 materials/refinement
    s.band(-11,4,-4.4,4.4,6.4,6.8,mat='trim',off=0.1); s.chimney(7.5,2.0,4.2,5.9,w=0.7,mat='roof')
    # stage-5 judge fix: hipped porch on turned posts, triangular gable vent,
    # oversized cornice returns, sign board, paired-window rhythm
    BX(-12.7,-10.9,-4.6,4.6,0,0.32,mat='trim')
    s.rail(((-12.55,-4.0),(-12.55,4.0)),0.35,1.05,n=28)
    for v in (-4.0,-1.4,1.4,4.0):
        BX(-12.68,-12.22,v-0.23,v+0.23,0.32,0.62,mat='trim')
        BX(-12.68,-12.22,v-0.23,v+0.23,2.45,2.85,mat='trim')
    s.B.g.triangle('trim', [s.T(-11.18,-1.05)[0],7.15,-s.T(-11.18,-1.05)[1]],
                   [s.T(-11.18,1.05)[0],7.15,-s.T(-11.18,1.05)[1]],
                   [s.T(-11.18,0)[0],8.75,-s.T(-11.18,0)[1]])
    s.win(((-11,4.4),(-11,-4.4)),0.5,0.85,7.35,8.25)
    for v in (-4.55,4.55): BX(-11.45,-10.75,v-0.28,v+0.28,6.15,6.85,mat='trim')
    BX(-11.32,-10.98,-1.9,1.9,3.65,4.4,mat='trim')
    s.win(((-11,4.4),(-11,-4.4)),0.5,1.7,0.25,3.0,'door')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.8m/ridge 10.0m from 2.5 stories; Overture height 7.2m.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
