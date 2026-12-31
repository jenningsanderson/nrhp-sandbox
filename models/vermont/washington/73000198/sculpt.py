#!/usr/bin/env python3
"""Barre City Hall and Opera House (73000198), Barre, Washington County, VT.
Evidence: Four-story rectangular City Hall and Opera House, stone foundation, flat roof, Beaux-Arts classicism (nomination description).
Evidence: East main elevation: towering three-story archway with recessed iron entrance, arcade of small round-arched windows, balcony with wrought-iron railing, art-glass fanlight, stone pilasters and pediment inscribed City Hall.
Evidence: First story rusticated stone, upper stories brick with stone trim, round-arched/circular windows, shallow fourth attic story behind moulded belt course, bracketed metal cornice.
Match: confident (named Barre City Hall, 16.4m, score 39.9). Chosen a69cd7bb-cd6b-43f7-b032-5f5c02822639 score 39.9 dist 16.4m.
Footprint problem: footprint includes rear opera-house mass; modelled as single 4-story block with arch frontispiece
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 14.7 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials/refinement, stage-5 judge fix (candidate)."""
import sys
from pathlib import Path
REF="73000198"; NAME='Barre City Hall and Opera House'; GERS="a69cd7bb-cd6b-43f7-b032-5f5c02822639"
ANG=14.7; EAVE=15.6; TOTAL=16.2
WALL=[0.47, 0.24, 0.18]; ROOF=[0.32, 0.31, 0.3]; ACCENT=[0.13, 0.16, 0.19]; TEXTURE="brick"
ANCHOR=(-72.501944225, 44.196754875)
FOOTPRINTS=[
 {'gersId': 'a69cd7bb-cd6b-43f7-b032-5f5c02822639', 'version': 2, 'outline': [[-72.5015634, 44.1966703], [-72.5016437, 44.1969191], [-72.5020818, 44.1968361], [-72.5020592, 44.1968176], [-72.5021144, 44.196808], [-72.502075, 44.1966917], [-72.5020258, 44.1967002], [-72.5019905, 44.196596], [-72.5015634, 44.1966703]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000009000000b7f75f9d192052c0194c0d7e2c194640a56f2dee1a2052c0983a23a534194640adbab31b222052c00a16e2ec31194640fb29e9bc212052c07ca3b1513119464071b66fa4222052c0abcb290131194640e9482eff212052c0847291312d194640e32fd230212052c0ef0edf782d194640c619c39c202052c02043c70e2a194640b7f75f9d192052c0194c0d7e2c194640",-72.501944225,44.196754875)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def BX(u0,u1,v0,v1,h0,h1,mat='trim'):
        s.prism([(u0,v0),(u1,v0),(u1,v1),(u0,v1)],h0,h1,mat=mat,cap=mat)
    def W(seg,ts,w,h0,h1,kind="arch"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    # stage-1 massing/footprint lock
    s.walls(-8,27.8,-16.8,11.5,0,15.6)
    BX(-8,27.8,-16.8,11.5,15.6,16.2,mat='roof')
    # stage-2 identity/openings
    W(((-8,-16.8),(27.8,-16.8)),[0.062, 0.188, 0.312, 0.438, 0.562, 0.688, 0.812, 0.938],1.4,1.2,4.4)
    W(((27.8,11.5),(-8,11.5)),[0.062, 0.188, 0.312, 0.438, 0.562, 0.688, 0.812, 0.938],1.4,1.2,4.4)
    W(((-8,11.5),(-8,-16.8)),[0.083, 0.25, 0.417, 0.583, 0.75, 0.917],1.4,1.2,4.4)
    W(((27.8,-16.8),(27.8,11.5)),[0.083, 0.25, 0.417, 0.583, 0.75, 0.917],1.4,1.2,4.4)
    W(((-8,-16.8),(27.8,-16.8)),[0.062, 0.188, 0.312, 0.438, 0.562, 0.688, 0.812, 0.938],1.4,6.0,9.0)
    W(((27.8,11.5),(-8,11.5)),[0.062, 0.188, 0.312, 0.438, 0.562, 0.688, 0.812, 0.938],1.4,6.0,9.0)
    W(((-8,11.5),(-8,-16.8)),[0.083, 0.25, 0.417, 0.583, 0.75, 0.917],1.4,6.0,9.0)
    W(((27.8,-16.8),(27.8,11.5)),[0.083, 0.25, 0.417, 0.583, 0.75, 0.917],1.4,6.0,9.0)
    W(((-8,-16.8),(27.8,-16.8)),[0.062, 0.188, 0.312, 0.438, 0.562, 0.688, 0.812, 0.938],1.4,10.2,13.0)
    W(((27.8,11.5),(-8,11.5)),[0.062, 0.188, 0.312, 0.438, 0.562, 0.688, 0.812, 0.938],1.4,10.2,13.0)
    W(((-8,11.5),(-8,-16.8)),[0.083, 0.25, 0.417, 0.583, 0.75, 0.917],1.4,10.2,13.0)
    W(((27.8,-16.8),(27.8,11.5)),[0.083, 0.25, 0.417, 0.583, 0.75, 0.917],1.4,10.2,13.0)
    W(((-8,-16.8),(27.8,-16.8)),[0.062, 0.188, 0.312, 0.438, 0.562, 0.688, 0.812, 0.938],1.4,14.0,15.2)
    W(((27.8,11.5),(-8,11.5)),[0.062, 0.188, 0.312, 0.438, 0.562, 0.688, 0.812, 0.938],1.4,14.0,15.2)
    W(((-8,11.5),(-8,-16.8)),[0.083, 0.25, 0.417, 0.583, 0.75, 0.917],1.4,14.0,15.2)
    W(((27.8,-16.8),(27.8,11.5)),[0.083, 0.25, 0.417, 0.583, 0.75, 0.917],1.4,14.0,15.2)
    s.win(((27.8,-16.8),(27.8,11.5)),0.5,1.25,0.25,2.85,'door')
    BX(27.8,29.3,-6,6,0,13.4,mat='wall')
    s.win(((29.3,-6),(29.3,6)),0.5,5.6,0.9,12.7,'arch')
    s.roof_gable(27.8,29.4,-7,7,13.4,15.8,axis='v',over=0.2)
    s.band(-8,27.8,-16.8,11.5,0,4.8,mat='trim',off=0.1)
    # stage-3 materials/refinement
    s.band(-8,27.8,-16.8,11.5,13.4,13.9,mat='trim',off=0.12); s.band(-8,27.8,-16.8,11.5,15.1,15.6,mat='trim',off=0.14)
    # stage-5 judge fix: towering arch frontispiece with recessed iron
    # entrance, balcony, fanlight, inscribed pediment band, rusticated
    # stone first story under brick upper stories, bracketed cornice
    s.win(((29.3,-6),(29.3,6)),0.5,2.5,0.2,3.9,'door')
    s.win(((29.3,-6),(29.3,6)),0.5,2.7,10.6,13.3,'disc')
    BX(29.3,30.35,-3.1,3.1,6.75,7.08,mat='trim')
    s.rail(((30.28,-3.0),(30.28,3.0)),7.1,8.05,n=18)
    BX(29.32,29.62,-4.6,4.6,13.55,14.45,mat='trim')
    for v in (-6.2,6.2): BX(29.05,29.55,v-0.42,v+0.42,0,13.4,mat='trim')
    for t in (0.18,0.34,0.5,0.66,0.82):
        s.win(((27.8,-16.8),(27.8,11.5)),t,1.15,14.05,15.15,'disc')
    s.brackets(((28.05,-15),(28.05,10)),15.15,n=14)
    s.brackets(((-7,-17.05),(27,-17.05)),15.15,n=16)
    for h0 in (1.35,2.75,4.05): s.band(-8,27.8,-16.8,11.5,h0,h0+0.22,mat='wall',off=0.13)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 15.6m flat from 4 stories incl. attic; no Overture height.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
