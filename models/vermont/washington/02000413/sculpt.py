#!/usr/bin/env python3
"""Jones Brothers Granite Shed (02000413), Barre, Washington County, VT.
Evidence: 1895 straight granite shed, 290x75ft, 25-bay, clapboard, gable roof with 4 ventilating cupolas, shed-roof wings along eavesides, clerestory windows above wing roofs (Section 7).
Evidence: Paired 6/6 and 9/9 windows with 9-light transoms; oversized sliding double doors on three sides for rail movement of granite blocks; east gable front with sliding door and 5 upper windows.
Evidence: 1923 one-story gable-on-hip ell (recreation room/office) projecting south, 9x2 bays, square 9-light windows; blacksmith shop and demolished Building No.3 not modelled. Photos viewed.
Match: reassigned within NRHP polygon: 520a2dc4 (2493m2) is the long straight shed; smaller polygon footprints are blacksmith shop/appendages, rejected. Chosen 520a2dc4-81ee-475c-b733-c6b7e668a1d8 score 30.0 dist 179.8m.
Footprint problem: merged/complex footprint (91x54m bounding) includes wings/ell and later appendages; main shed modelled at documented 290ft length inside footprint, wings/ell as sub-blocks
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 18.7 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials/refinement, stage-5 judge fix (candidate)."""
import sys
from pathlib import Path
REF="02000413"; NAME='Jones Brothers Granite Shed'; GERS="520a2dc4-81ee-475c-b733-c6b7e668a1d8"
ANG=18.7; EAVE=5.5; TOTAL=9.5
WALL=[0.84, 0.82, 0.76]; ROOF=[0.4, 0.4, 0.4]; ACCENT=[0.14, 0.18, 0.2]; TEXTURE="clapboard"
ANCHOR=(-72.521111905, 44.211654440000004)
FOOTPRINTS=[
 {'gersId': '520a2dc4-81ee-475c-b733-c6b7e668a1d8', 'version': 1, 'outline': [[-72.5212524, 44.2115058], [-72.5210161, 44.2115635], [-72.5209394, 44.211402], [-72.5208486, 44.2114241], [-72.5209254, 44.2115856], [-72.5208757, 44.2115978], [-72.5209029, 44.2116551], [-72.5205568, 44.2117396], [-72.5206321, 44.2118982], [-72.5206734, 44.2118881], [-72.5206934, 44.2119302], [-72.5212265, 44.2118001], [-72.521245, 44.2118391], [-72.5213935, 44.2118029], [-72.5213703, 44.2117541], [-72.5217277, 44.2116669], [-72.5216247, 44.2114501], [-72.5215114, 44.2114778], [-72.5215334, 44.2115241], [-72.5212894, 44.2115837], [-72.5212524, 44.2115058]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000001500000089bd06335c2152c008f53e9f121b4640208ce953582152c07ec34483141b4640aa8c3512572152c08d2782380f1b4640b6ca5d95552152c00a8be5f10f1b4640f7297dd7562152c0fb26a83c151b4640fe310807562152c0e973ffa2151b46400ff91d79562152c00c44aa83171b464077ed77cd502152c052a280481a1b4640dcaf4c09522152c0678aef7a1f1b46406b3986b6522152c0aff435261f1b46408e0f690a532152c072045f87201b4640bfd364c65b2152c00f6503441c1b4640060dfd135c2152c0cd412b8b1d1b464035b6d7825e2152c05759805b1c1b4640c4e688215e2152c09f2523c21a1b4640b53a94fc632152c0a692a6e6171b46404bd2904c622152c0331e00cc101b46406fdf5971602152c03e6a5db4111b46406331a0cd602152c06de8c138131b4640183037ce5c2152c0efeeb72c151b464089bd06335c2152c008f53e9f121b4640",-72.521111905,44.211654440000004)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def BX(u0,u1,v0,v1,h0,h1,mat='trim'):
        s.prism([(u0,v0),(u1,v0),(u1,v1),(u0,v1)],h0,h1,mat=mat,cap=mat)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    # stage-1 massing/footprint lock
    s.walls(-46,45,-5,14,0,5.5)
    s.roof_gable(-46,45,-5,14,5.5,9.5,axis='u')
    s.walls(-46,42,14,19,0,3.2)
    BX(-46,42,14,19,3.2,3.9,mat='roof')
    s.walls(-36,16,-9,-5,0,3.2)
    BX(-36,16,-9,-5,3.2,3.9,mat='roof')
    s.walls(4,12,-31,-12,0,3.4)
    s.roof_gable(4,12,-31,-12,3.4,5.6,axis='v')
    # stage-2 identity/openings
    W(((-46,-5),(45,-5)),[0.025, 0.075, 0.125, 0.175, 0.225, 0.275, 0.325, 0.375, 0.425, 0.475, 0.525, 0.575, 0.625, 0.675, 0.725, 0.775, 0.825, 0.875, 0.925, 0.975],1.5,1.0,3.4)
    W(((45,14),(-46,14)),[0.025, 0.075, 0.125, 0.175, 0.225, 0.275, 0.325, 0.375, 0.425, 0.475, 0.525, 0.575, 0.625, 0.675, 0.725, 0.775, 0.825, 0.875, 0.925, 0.975],1.5,1.0,3.4)
    W(((-46,14),(-46,-5)),[0.167, 0.5, 0.833],1.5,1.0,3.4)
    W(((45,-5),(45,14)),[0.167, 0.5, 0.833],1.5,1.0,3.4)
    W(((-46,14),(42,14)),[0.028, 0.083, 0.139, 0.194, 0.25, 0.306, 0.361, 0.417, 0.472, 0.528, 0.583, 0.639, 0.694, 0.75, 0.806, 0.861, 0.917, 0.972],1.5,0.8,2.6)
    W(((42,19),(-46,19)),[0.028, 0.083, 0.139, 0.194, 0.25, 0.306, 0.361, 0.417, 0.472, 0.528, 0.583, 0.639, 0.694, 0.75, 0.806, 0.861, 0.917, 0.972],1.5,0.8,2.6)
    W(((-36,-9),(16,-9)),[0.042, 0.125, 0.208, 0.292, 0.375, 0.458, 0.542, 0.625, 0.708, 0.792, 0.875, 0.958],1.5,0.8,2.6)
    W(((16,-5),(-36,-5)),[0.042, 0.125, 0.208, 0.292, 0.375, 0.458, 0.542, 0.625, 0.708, 0.792, 0.875, 0.958],1.5,0.8,2.6)
    W(((4,-31),(12,-31)),[0.25, 0.75],1.5,0.9,2.6)
    W(((12,-12),(4,-12)),[0.25, 0.75],1.5,0.9,2.6)
    W(((4,-12),(4,-31)),[0.125, 0.375, 0.625, 0.875],1.5,0.9,2.6)
    W(((12,-31),(12,-12)),[0.125, 0.375, 0.625, 0.875],1.5,0.9,2.6)
    s.win(((-46,-5),(45,-5)),0.5,1.25,0.25,2.85,'door')
    for u in (-30,-10,10,30): BX(u-2.2,u+2.2,0.2,8.8,8.7,10.9,mat='wall'); s.roof_gable(u-2.2,u+2.2,0.2,8.8,10.9,12.1,axis='u',over=0.18)
    for t in (0.18,0.5,0.82): s.win(((-46,-5),(45,-5)),t,4.6,0.15,4.3,'door')
    for i in range(18): s.win(((-44,14.2),(40,14.2)),(i+0.5)/18,1.6,4.0,5.2)
    # stage-3 materials/refinement
    s.band(-46,45,-5,14,5.1,5.5,mat='trim',off=0.09)
    for u in (-38,0,38): s.chimney(u,4.5,8.6,10.2,w=0.8,mat='roof')
    # stage-5 judge fix: connect detached 1923 ell to shed wing, legible
    # clerestory both eavesides, cupola louvres, east gable door + 5 windows
    s.walls(4,12,-12.5,-4.5,0,3.4); s.roof_gable(4,12,-12.5,-4.5,3.4,5.6,axis='v')
    for i in range(20):
        s.win(((-44,-5.15),(40,-5.15)),(i+0.5)/20,2.0,4.05,5.3)
        s.win(((-44,14.15),(40,14.15)),(i+0.5)/20,2.0,4.05,5.3)
    for u in (-30,-10,10,30):
        for vv in (0.1,8.9):
            for du in (-1.3,0,1.3): s.win(((u-2.2,vv),(u+2.2,vv)),0.5+du/4.4,0.95,9.15,10.55)
    s.win(((45,-5),(45,14)),0.5,4.4,0.15,4.4,'door')
    for t in (0.3,0.4,0.5,0.6,0.7): s.win(((45,-5),(45,14)),t,1.15,5.9,7.7)
    for t in (0.3,0.7): s.win(((-46,19),(42,19)),t,4.2,0.15,3.2,'door')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 5.5m/ridge 9.5m from lofty single-story shed + photos; cupolas to 11.4m; Overture height 6.8m.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
