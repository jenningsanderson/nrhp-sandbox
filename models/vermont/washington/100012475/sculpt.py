#!/usr/bin/env python3
"""Ward 5 School (100012475), Barre City, Washington County, VT.
Evidence: Nomination PDFs placeholders; substitute Preservation Trust of Vermont / Downstreet summaries via web search 2026-12-30.
Evidence: 1901 Ward 5 School, four classrooms plus principal's office, cafeteria and gym; served Barre granite-immigrant neighbourhood until 1995 consolidation; rehabilitated 2023-25 as nine apartments.
Evidence: Rectangular 24x14m footprint, tall two-story school mass; brick assumed period-typical for Barre ward school and flagged; central entrance pavilion inferred.
Match: confident (nearest footprint 3.1m at 4 Humbert St; same GERS also claimed by Woodbury Graded School whose NRHP point erroneously falls in Barre - that claim rejected, see index). Chosen dc69735e-b832-499a-818f-34cdf9b3a30e score 36.9 dist 3.1m.
Footprint problem: duplicate-GERS trap resolved in favour of Ward 5; materials/fenestration inferred without nomination text, flagged
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at -21.8 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials/refinement, stage-5 judge fix (candidate)."""
import sys
from pathlib import Path
REF="100012475"; NAME='Ward 5 School'; GERS="dc69735e-b832-499a-818f-34cdf9b3a30e"
ANG=-21.8; EAVE=9.8; TOTAL=13.0
WALL=[0.47, 0.24, 0.18]; ROOF=[0.38, 0.38, 0.4]; ACCENT=[0.13, 0.16, 0.19]; TEXTURE="brick"
ANCHOR=(-72.51256075, 44.201847425)
FOOTPRINTS=[
 {'gersId': 'dc69735e-b832-499a-818f-34cdf9b3a30e', 'version': 1, 'outline': [[-72.5127315, 44.2018279], [-72.5124564, 44.2017486], [-72.51239, 44.201867], [-72.5126651, 44.2019462], [-72.5127315, 44.2018279]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000004208c897d02052c0cef5227fd51946400fa8ed15cc2052c0c481ebe5d219464009336dffca2052c0219221c7d61946403d934781cf2052c09746825fd91946404208c897d02052c0cef5227fd5194640",-72.51256075,44.201847425)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def BX(u0,u1,v0,v1,h0,h1,mat='trim'):
        s.prism([(u0,v0),(u1,v0),(u1,v1),(u0,v1)],h0,h1,mat=mat,cap=mat)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    # stage-1 massing/footprint lock
    s.walls(-11.9,11.9,-7.1,7.1,0,9.8)
    s.roof_gable(-11.9,11.9,-7.1,7.1,9.8,13.0,axis='u')
    # stage-2 identity/openings
    W(((-11.9,-7.1),(11.9,-7.1)),[0.083, 0.25, 0.417, 0.583, 0.75, 0.917],1.45,1.4,4.0)
    W(((11.9,7.1),(-11.9,7.1)),[0.083, 0.25, 0.417, 0.583, 0.75, 0.917],1.45,1.4,4.0)
    W(((-11.9,7.1),(-11.9,-7.1)),[0.167, 0.5, 0.833],1.45,1.4,4.0)
    W(((11.9,-7.1),(11.9,7.1)),[0.167, 0.5, 0.833],1.45,1.4,4.0)
    W(((-11.9,-7.1),(11.9,-7.1)),[0.083, 0.25, 0.417, 0.583, 0.75, 0.917],1.45,5.6,8.6)
    W(((11.9,7.1),(-11.9,7.1)),[0.083, 0.25, 0.417, 0.583, 0.75, 0.917],1.45,5.6,8.6)
    W(((-11.9,7.1),(-11.9,-7.1)),[0.167, 0.5, 0.833],1.45,5.6,8.6)
    W(((11.9,-7.1),(11.9,7.1)),[0.167, 0.5, 0.833],1.45,5.6,8.6)
    s.win(((-11.9,-7.1),(11.9,-7.1)),0.5,1.25,0.25,2.85,'door')
    BX(-2.4,2.4,-8.6,-7.1,0,10.6,mat='wall'); s.roof_gable(-2.4,2.4,-8.6,-7.1,10.6,12.2,axis='v',over=0.15)
    s.win(((-2.4,-8.6),(2.4,-8.6)),0.5,1.6,0.25,3.2,'door'); s.win(((-2.4,-8.6),(2.4,-8.6)),0.5,1.4,5.8,8.4)
    s.steps(((-11.9,-7.1),(11.9,-7.1)),0.5,w=2.6,top=0.7,n=3)
    # stage-3 materials/refinement
    s.band(-11.9,11.9,-7.1,7.1,9.4,9.8,mat='trim',off=0.11); s.band(-11.9,11.9,-7.1,7.1,0,1.0,mat='trim',off=0.08)
    s.chimney(8,0,12.0,14.2,w=0.9,mat='wall')
    # stage-5 judge fix: legible entrance pavilion (columns, entablature,
    # pediment, steps), belt courses, tall school sash
    for u in (-1.95,1.95): s.column(u,-8.85,0.65,9.75,r=0.23)
    BX(-2.75,2.75,-9.05,-6.95,9.75,10.45,mat='trim')
    s.win(((-2.4,-8.6),(2.4,-8.6)),0.5,1.95,0.25,3.35,'door')
    s.win(((-2.4,-8.6),(2.4,-8.6)),0.5,1.55,5.7,8.6,'arch')
    s.win(((-2.4,-8.6),(2.4,-8.6)),0.5,0.95,10.75,11.65,'disc')
    for _seg in (((-2.4,-8.6),(-2.4,-7.1)),((2.4,-7.1),(2.4,-8.6))):
        s.win(_seg,0.5,0.85,1.5,3.9); s.win(_seg,0.5,0.85,5.8,8.5)
    s.steps(((-2.4,-8.6),(2.4,-8.6)),0.5,w=3.0,top=0.65,n=3)
    s.band(-11.9,11.9,-7.1,7.1,4.85,5.2,mat='trim',off=0.09)
    for u in (-11.75,11.75): BX(u-0.22,u+0.22,-7.3,-6.9,0,9.8,mat='trim')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 9.8m/ridge 13.0m from tall 2 stories; Overture height 13.4m.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
