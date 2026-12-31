#!/usr/bin/env python3
"""Gay, Daniel, House (78000252), Gaysville, Windsor County, VT.
Evidence: 2.5-story post-and-beam house rectangular plan, white clapboard (Section 7).
Evidence: Greek Revival pilastered doorway within porch, wood side panels; two-story three-bay clapboard addition with one-story Doric portico + Queen Anne balustrade.
Evidence: Photos viewed; bays from footprint/photos.
Match: confident (point-in-footprint, score 90). Chosen 6a5f9350-c3b6-498e-902b-d41e85d2d2bd score 90.0 dist 0.0m.
Footprint problem: footprint merges main+addition+porch; sub-blocks modelled, flagged
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at -12.4 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1 massing, stage-2 identity/openings,
stage-3 candidate judged HELD; stage-5 fix round applied
(pending independent re-judge, no self-score)."""
import sys
from pathlib import Path
REF="78000252"; NAME='Gay, Daniel, House'; GERS="6a5f9350-c3b6-498e-902b-d41e85d2d2bd"
ANG=-12.4; EAVE=6.6; TOTAL=9.8
WALL=[0.92, 0.9, 0.85]; ROOF=[0.34, 0.33, 0.32]; ACCENT=[0.16, 0.2, 0.24]; TEXTURE="clapboard"
ANCHOR=(-72.69768035, 43.78826129)
FOOTPRINTS=[
 {'gersId': '6a5f9350-c3b6-498e-902b-d41e85d2d2bd', 'version': 1, 'outline': [[-72.6976582, 43.7882649], [-72.6976441, 43.7883082], [-72.6976432, 43.7883109], [-72.697655, 43.7883128], [-72.69766, 43.7883136], [-72.6976848, 43.7883176], [-72.6976931, 43.7883189], [-72.6977147, 43.7883224], [-72.6977672, 43.7883309], [-72.6977872, 43.7882659], [-72.6978161, 43.7882701], [-72.6978282, 43.7882719], [-72.6978322, 43.7882593], [-72.6978337, 43.7882545], [-72.6978391, 43.7882377], [-72.6978411, 43.7882312], [-72.6978459, 43.7882161], [-72.6978472, 43.7882119], [-72.6975522, 43.7881649], [-72.6975428, 43.7881947], [-72.697541, 43.7882004], [-72.6975289, 43.7882387], [-72.6975272, 43.7882439], [-72.697543, 43.7882464], [-72.6975588, 43.788249], [-72.6975728, 43.7882512], [-72.6975922, 43.7882543], [-72.6976026, 43.788256], [-72.6976255, 43.7882596], [-72.6976325, 43.7882608], [-72.6976582, 43.7882649]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000001f0000005232946ea62c52c0d80a3fdde5e44540d56f7033a62c52c096157948e7e44540b711aa2fa62c52c0484a1f5fe7e4454004392861a62c52c054820f6fe7e445408dee2076a62c52c0fb7ec575e7e44540a5ba25dea62c52c03c6e5397e7e4454045c9f500a72c52c0cb283ba2e7e44540109c8e5ba72c52c0245a97bfe7e445402d0ec237a82c52c08ff6e406e8e4454050e4a48ba82c52c0a886a2e5e5e44540d307dc04a92c52c013f5dd08e6e44540804e9c37a92c52c08a6df717e6e4454020466348a92c52c0492245aee5e44540fde2ad4ea92c52c061360186e5e44540af175465a92c52c0b57c13f9e4e445408093b76da92c52c0ead78cc2e4e445407489d981a92c52c020d7e143e4e44540bb664d87a92c52c0b568a620e4e445402f90fbb1a42c52c074ad6296e2e44540db638e8aa42c52c0b5b05d90e3e44540a0a70183a42c52c0d9582ec0e3e44540f3604150a42c52c085f87601e5e4454082042049a42c52c0c0e2152de5e445407023658ba42c52c049980e42e5e445405e42aacda42c52c0670dde57e5e4454011a56208a52c52c03184526ae5e44540763cc159a52c52c037b75384e5e44540b1266085a52c52c019709692e5e44540c3d66ce5a52c52c00861c9b0e5e445401c08c902a62c52c0025cdabae5e445405232946ea62c52c0d80a3fdde5e44540",-72.69768035,43.78826129)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    # massing (footprint-rooted)
    s.walls(-8.5,12.4,-8.2,6.0,0,6.6)
    s.roof_gable(-8.5,12.4,-8.2,6.0,6.6,9.8,axis='u')
    s.walls(-11.9,-8.5,-8.2,-1.3,0,6.0)
    s.roof_gable(-11.9,-8.5,-8.2,-1.3,6.0,8.4,axis='v')
    # openings / identity features
    W(((-8.5,-8.2),(12.4,-8.2)),[0.1, 0.3, 0.5, 0.7, 0.9],1.05,1.0,3.1)
    W(((12.4,6.0),(-8.5,6.0)),[0.1, 0.3, 0.5, 0.7, 0.9],1.05,1.0,3.1)
    W(((-8.5,6.0),(-8.5,-8.2)),[0.167, 0.5, 0.833],1.05,1.0,3.1)
    W(((12.4,-8.2),(12.4,6.0)),[0.167, 0.5, 0.833],1.05,1.0,3.1)
    W(((-8.5,-8.2),(12.4,-8.2)),[0.1, 0.3, 0.5, 0.7, 0.9],1.05,4.2,6.3)
    W(((12.4,6.0),(-8.5,6.0)),[0.1, 0.3, 0.5, 0.7, 0.9],1.05,4.2,6.3)
    W(((-8.5,6.0),(-8.5,-8.2)),[0.167, 0.5, 0.833],1.05,4.2,6.3)
    W(((12.4,-8.2),(12.4,6.0)),[0.167, 0.5, 0.833],1.05,4.2,6.3)
    W(((-11.9,-8.2),(-8.5,-8.2)),[0.25, 0.75],1.05,1.0,3.0)
    W(((-8.5,-1.3),(-11.9,-1.3)),[0.25, 0.75],1.05,1.0,3.0)
    W(((-11.9,-1.3),(-11.9,-8.2)),[0.167, 0.5, 0.833],1.05,1.0,3.0)
    W(((-8.5,-8.2),(-8.5,-1.3)),[0.167, 0.5, 0.833],1.05,1.0,3.0)
    W(((-11.9,-8.2),(-8.5,-8.2)),[0.25, 0.75],1.05,4.0,5.8)
    W(((-8.5,-1.3),(-11.9,-1.3)),[0.25, 0.75],1.05,4.0,5.8)
    W(((-11.9,-1.3),(-11.9,-8.2)),[0.167, 0.5, 0.833],1.05,4.0,5.8)
    W(((-8.5,-8.2),(-8.5,-1.3)),[0.167, 0.5, 0.833],1.05,4.0,5.8)
    s.win(((-8.5,-8.2),(12.4,-8.2)),0.5,1.25,0.25,2.85,'door')
    s.box(-3,3,-9.8,-8.2,3.3,3.6,mat='roof')
    for u in (-2.8,-1,1,2.8): s.column(u,-9.6,0,3.3,r=0.11)
    s.box(-3,3,-9.8,-8.2,6.2,6.5,mat='roof')
    for u in (-2.8,2.8): s.column(u,-9.6,3.6,6.2,r=0.1)
    # materials / refinement
    s.band(-8.5,12.4,-8.2,6.0,6.1,6.6,mat='trim',off=0.1); s.chimney(2,-1,9.2,10.8,w=0.8,mat='accent')

    # stage-5 fix: partition house from east volume; balustrade, pilastered
    # doorway, Doric portico on the addition
    for v in (-8.2,6.0): s.box(3.35,3.65,v-0.18,v+0.18,0,6.6,mat='trim')
    s.rail(((-3.0,-9.7),(3.0,-9.7)),0.15,1.05,n=13)
    s.rail(((-3.0,-9.7),(3.0,-9.7)),3.6,4.5,n=13)
    s.rail(((-3.0,-9.7),(-3.0,-8.2)),3.6,4.5,n=4); s.rail(((3.0,-9.7),(3.0,-8.2)),3.6,4.5,n=4)
    s.brackets(((-3.0,-9.75),(3.0,-9.75)),3.3,n=9)
    for u in (-1.0,1.0): s.box(u-0.16,u+0.16,-8.48,-8.14,0,3.45,mat='trim')
    s.box(-1.35,1.35,-8.52,-8.1,3.45,3.8,mat='trim')
    for u in (-1.75,1.75): s.box(u-0.3,u+0.3,-8.42,-8.16,0.4,3.2,mat='accent')
    s.steps(((-3.0,-9.9),(3.0,-9.9)),0.5,w=2.2,top=0.45,n=3)
    for u in (-11.5,-10.2,-8.9): s.column(u,-9.45,0,3.2,r=0.14)
    s.box(-11.95,-8.45,-9.75,-8.2,3.2,3.55,mat='trim')
    s.roof_gable(-11.95,-8.45,-9.75,-8.2,3.55,4.55,axis='v',gable='trim',over=0.12)
    s.rail(((-11.7,-9.6),(-8.7,-9.6)),0.15,1.0,n=7)
    s.band(-8.5,12.4,-8.2,6.0,0,0.55,mat='accent',off=0.08)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.6m/ridge 9.8m; Overture height 6.9m under-read.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
