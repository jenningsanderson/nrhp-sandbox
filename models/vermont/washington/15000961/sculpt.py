#!/usr/bin/env python3
"""Aldrich Public Library (15000961), Barre, Washington County, VT.
Evidence: 1907-08 Classical Revival library, two stories, 3x3 bays, steel frame, buff brick veneer, flat built-up asphalt roof, extensive Barre granite belt courses/lintels/entry pediment and columns (Section 7).
Evidence: South facade projecting centre bay, two-story pavilion with closed pediment, five granite steps to double oak doors; rear 2000 addition roughly doubling size inside footprint.
Evidence: Creamy white exterior woodwork, dark metal windows. Photos PDF placeholder; text only.
Match: confident (point-in-footprint, named, score 115). Chosen caea293c-e17b-458b-9e72-7ee4fd55d942 score 115.0 dist 0.0m.
Footprint problem: footprint includes 2000 rear addition; modelled as single mass with historic front pavilion, addition not distinguished
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 59.0 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials/refinement, stage-5 judge fix (candidate)."""
import sys
from pathlib import Path
REF="15000961"; NAME='Aldrich Public Library'; GERS="caea293c-e17b-458b-9e72-7ee4fd55d942"
ANG=59.0; EAVE=9.4; TOTAL=10.0
WALL=[0.78, 0.69, 0.53]; ROOF=[0.32, 0.31, 0.3]; ACCENT=[0.2, 0.16, 0.12]; TEXTURE="brick"
ANCHOR=(-72.50085810769231, 44.197657061538465)
FOOTPRINTS=[
 {'gersId': 'caea293c-e17b-458b-9e72-7ee4fd55d942', 'version': 1, 'outline': [[-72.5008631, 44.1977985], [-72.5008853, 44.197808], [-72.501042, 44.1976197], [-72.5009683, 44.1975882], [-72.5009866, 44.1975662], [-72.5009503, 44.1975507], [-72.5009166, 44.1975363], [-72.5009015, 44.1975544], [-72.5008166, 44.1975181], [-72.5006567, 44.1977104], [-72.5006758, 44.1977186], [-72.5006527, 44.1977463], [-72.5008399, 44.1978264], [-72.5008631, 44.1977985]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000e0000007c911a240e2052c0535914765119464004a337810e2052c08f71c5c55119464009fb7612112052c0cd45329a4b1946404b3558dd0f2052c0aa89f4914a194640feae192a102052c0c2e567d949194640f8dad8910f2052c0a5e661574919464081c17f040f2052c0ed2296de481946401c412ac50e2052c028976b7649194640cf9211610d2052c01defe945481946407d4166c20a2052c01f0a0b934e19464083b982120b2052c0cc67d4d74e194640dd499fb10a2052c0d7b331c04f1946400bc2cbc20d2052c088241f60521946407c911a240e2052c05359147651194640",-72.50085810769231,44.197657061538465)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def BX(u0,u1,v0,v1,h0,h1,mat='trim'):
        s.prism([(u0,v0),(u1,v0),(u1,v1),(u0,v1)],h0,h1,mat=mat,cap=mat)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    # stage-1 massing/footprint lock
    s.walls(-11.5,13.3,-10.7,10.5,0,9.4)
    BX(-11.5,13.3,-10.7,10.5,9.4,10.0,mat='roof')
    # stage-2 identity/openings
    W(((-11.5,-10.7),(13.3,-10.7)),[0.167, 0.5, 0.833],1.5,1.4,4.2)
    W(((13.3,10.5),(-11.5,10.5)),[0.167, 0.5, 0.833],1.5,1.4,4.2)
    W(((-11.5,10.5),(-11.5,-10.7)),[0.167, 0.5, 0.833],1.5,1.4,4.2)
    W(((13.3,-10.7),(13.3,10.5)),[0.167, 0.5, 0.833],1.5,1.4,4.2)
    W(((-11.5,-10.7),(13.3,-10.7)),[0.167, 0.5, 0.833],1.5,5.8,8.6)
    W(((13.3,10.5),(-11.5,10.5)),[0.167, 0.5, 0.833],1.5,5.8,8.6)
    W(((-11.5,10.5),(-11.5,-10.7)),[0.167, 0.5, 0.833],1.5,5.8,8.6)
    W(((13.3,-10.7),(13.3,10.5)),[0.167, 0.5, 0.833],1.5,5.8,8.6)
    s.win(((-11.5,-10.7),(13.3,-10.7)),0.5,1.25,0.25,2.85,'door')
    BX(-4.2,4.2,-13.0,-10.6,0,10.4,mat='wall'); s.roof_gable(-4.2,4.2,-13.0,-10.6,10.4,12.15,axis='v',over=0.2)
    for u in (-3.25,3.25): s.column(u,-12.75,0.75,9.55,r=0.4)
    s.win(((-4.2,-13.0),(4.2,-13.0)),0.5,2.45,0.55,3.85,'door')
    s.steps(((-11.5,-10.7),(13.3,-10.7)),0.5,w=3.4,top=0.75,n=5)
    # stage-3 materials/refinement
    s.band(-11.5,13.3,-10.7,10.5,4.9,5.4,mat='trim',off=0.1); s.band(-11.5,13.3,-10.7,10.5,8.9,9.4,mat='trim',off=0.12)
    s.band(-11.5,13.3,-10.7,10.5,0,0.9,mat='trim',off=0.08)
    # stage-5 judge fix: projecting centre pavilion with closed pediment,
    # granite columns, five steps, double oak doors; rear addition divided
    BX(-4.55,4.55,-13.25,-10.5,9.55,10.35,mat='trim')
    s.win(((-4.2,-13.0),(4.2,-13.0)),0.5,1.05,10.7,11.65,'disc')
    s.win(((-4.2,-13.0),(4.2,-13.0)),0.5,1.7,5.8,8.7,'arch')
    s.steps(((-4.2,-13.0),(4.2,-13.0)),0.5,w=4.6,top=0.78,n=5)
    for u in (-11.3,-6.2,6.2,13.1): BX(u-0.24,u+0.24,-10.95,-10.55,0,9.4,mat='trim')
    BX(-11.7,13.5,1.8,10.7,9.4,9.78,mat='roof')
    s.seg((-11.7,1.8),(13.5,1.8),0,9.4,'trim',off=0.1)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 9.4m flat, pediment to 12.0m; Overture height 11.0m.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
