#!/usr/bin/env python3
"""East Calais General Store (100005618), Calais, Washington County, VT.
Evidence: Nomination PDFs placeholders; substitute VT SHPO success-story summary via web search 2026-12-30.
Evidence: c.1850 Greek Revival general store (Clarence Dwinnell Store), two-story gable porch with chamfered posts, deep stylized cornice returns, large storefront windows, central entry, three-bay main block; store below, dwelling above.
Evidence: Front addition formerly milliner/library with lodge hall above and horse sheds below; east ell. Footprint plan shows main block + long ell + side wing.
Match: confident (point-in-footprint, score 90). Chosen 7e062e86-3719-43d0-bff4-f3e7c2978027 score 90.0 dist 0.0m.
Footprint problem: complex merged footprint (55x22m bounding) includes ells/garage additions; main store + ell modelled, garage wing simplified
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 38.9 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials/refinement, stage-5 judge fix (candidate)."""
import sys
from pathlib import Path
REF="100005618"; NAME='East Calais General Store'; GERS="7e062e86-3719-43d0-bff4-f3e7c2978027"
ANG=38.9; EAVE=6.8; TOTAL=9.8
WALL=[0.93, 0.91, 0.86]; ROOF=[0.4, 0.42, 0.44]; ACCENT=[0.14, 0.18, 0.21]; TEXTURE="clapboard"
ANCHOR=(-72.43025715, 44.3655003)
FOOTPRINTS=[
 {'gersId': '7e062e86-3719-43d0-bff4-f3e7c2978027', 'version': 1, 'outline': [[-72.4303832, 44.3654624], [-72.430452, 44.3654223], [-72.4304766, 44.365444], [-72.4305568, 44.3653974], [-72.4303837, 44.3652453], [-72.4302999, 44.3652941], [-72.4303782, 44.365363], [-72.4300286, 44.3655664], [-72.4300595, 44.3655935], [-72.429951, 44.3656567], [-72.4300056, 44.3657046], [-72.4301044, 44.3656472], [-72.4300889, 44.3656335], [-72.4302577, 44.3655352], [-72.4302815, 44.3655561], [-72.4304068, 44.3654831], [-72.4303832, 44.3654624]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000011000000dc2ffa658b1b52c076f5cf78c72e4640dc9f8b868c1b52c053dd6d28c62e46405facb9ed8c1b52c07c4276dec62e464082c41b3e8e1b52c08f858d57c52e4640d00e13688b1b52c04442a55bc02e4640367e97088a1b52c0fc7502f5c12e4640547a01518b1b52c09015fc36c42e46400f56ad96851b52c01b423ae1ca2e464062f54718861b52c0aa108fc4cb2e46407bf83251841b52c01a08b8d6cd2e464033463536851b52c0967f8868cf2e464068f79ad4861b52c0deef0687cd2e4640d9f79793861b52c038691a14cd2e46408a969757891b52c0b6c480dbc92e4640baa46abb891b52c0392dd38aca2e4640777ef6c88b1b52c0cfde7426c82e4640dc2ffa658b1b52c076f5cf78c72e4640",-72.43025715,44.3655003)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def BX(u0,u1,v0,v1,h0,h1,mat='trim'):
        s.prism([(u0,v0),(u1,v0),(u1,v1),(u0,v1)],h0,h1,mat=mat,cap=mat)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    # stage-1 massing/footprint lock
    s.walls(-17.5,2.4,-5.7,6.1,0,6.8)
    s.roof_gable(-17.5,2.4,-5.7,6.1,6.8,9.8,axis='v')
    s.walls(2.4,19.7,-5.7,5,0,5.4)
    s.roof_gable(2.4,19.7,-5.7,5,5.4,8.0,axis='u')
    s.walls(-25.7,-17,-15.6,6.1,0,3.6)
    s.roof_gable(-25.7,-17,-15.6,6.1,3.6,5.4,axis='v')
    # stage-2 identity/openings
    W(((-17.5,-5.7),(2.4,-5.7)),[0.167, 0.5, 0.833],1.3,0.7,3.4)
    W(((2.4,6.1),(-17.5,6.1)),[0.167, 0.5, 0.833],1.3,0.7,3.4)
    W(((-17.5,6.1),(-17.5,-5.7)),[0.1, 0.3, 0.5, 0.7, 0.9],1.3,0.7,3.4)
    W(((2.4,-5.7),(2.4,6.1)),[0.1, 0.3, 0.5, 0.7, 0.9],1.3,0.7,3.4)
    W(((-17.5,-5.7),(2.4,-5.7)),[0.167, 0.5, 0.833],1.3,4.3,6.3)
    W(((2.4,6.1),(-17.5,6.1)),[0.167, 0.5, 0.833],1.3,4.3,6.3)
    W(((-17.5,6.1),(-17.5,-5.7)),[0.1, 0.3, 0.5, 0.7, 0.9],1.3,4.3,6.3)
    W(((2.4,-5.7),(2.4,6.1)),[0.1, 0.3, 0.5, 0.7, 0.9],1.3,4.3,6.3)
    W(((2.4,-5.7),(19.7,-5.7)),[0.083, 0.25, 0.417, 0.583, 0.75, 0.917],1.3,1.0,3.0)
    W(((19.7,5),(2.4,5)),[0.083, 0.25, 0.417, 0.583, 0.75, 0.917],1.3,1.0,3.0)
    W(((2.4,5),(2.4,-5.7)),[0.167, 0.5, 0.833],1.3,1.0,3.0)
    W(((19.7,-5.7),(19.7,5)),[0.167, 0.5, 0.833],1.3,1.0,3.0)
    W(((2.4,-5.7),(19.7,-5.7)),[0.083, 0.25, 0.417, 0.583, 0.75, 0.917],1.3,3.9,5.2)
    W(((19.7,5),(2.4,5)),[0.083, 0.25, 0.417, 0.583, 0.75, 0.917],1.3,3.9,5.2)
    W(((2.4,5),(2.4,-5.7)),[0.167, 0.5, 0.833],1.3,3.9,5.2)
    W(((19.7,-5.7),(19.7,5)),[0.167, 0.5, 0.833],1.3,3.9,5.2)
    W(((-25.7,-15.6),(-17,-15.6)),[0.25, 0.75],1.3,0.8,2.8)
    W(((-17,6.1),(-25.7,6.1)),[0.25, 0.75],1.3,0.8,2.8)
    W(((-25.7,6.1),(-25.7,-15.6)),[0.125, 0.375, 0.625, 0.875],1.3,0.8,2.8)
    W(((-17,-15.6),(-17,6.1)),[0.125, 0.375, 0.625, 0.875],1.3,0.8,2.8)
    s.win(((-17.5,6.1),(-17.5,-5.7)),0.5,1.25,0.25,2.85,'door')
    for lv in (0,1):
        ph=0.35+lv*3.4; BX(-19.6,-17.5,-5.7,6.1,ph+2.9,ph+3.2,mat='roof')
        for v in (-5.2,-1.8,1.8,5.6): s.column(-19.4,v,ph,ph+2.9,r=0.12)
    for t in (0.25,0.75): s.win(((-17.5,6.1),(-17.5,-5.7)),t,2.9,0.5,3.45)
    # stage-3 materials/refinement
    s.band(-17.5,2.4,-5.7,6.1,6.4,6.8,mat='trim',off=0.1); s.chimney(-7,0,9.0,10.6,w=0.8,mat='roof')
    # stage-5 judge fix: two-story gable porch with chamfered posts and rails,
    # large storefront windows + central entry, deep cornice returns
    BX(-20.1,-17.35,-6.05,6.45,0,0.36,mat='trim')
    BX(-20.1,-17.35,-6.05,6.45,3.72,4.02,mat='trim')
    s.roof_gable(-20.1,-17.35,-6.05,6.45,7.05,8.75,axis='u',over=0.22)
    for v in (-5.7,-2.9,0,2.9,6.1):
        s.column(-19.85,v,0.36,3.72,r=0.17); s.column(-19.85,v,4.02,7.05,r=0.17)
    s.rail(((-19.85,-5.7),(-19.85,6.1)),0.4,1.15,n=34)
    s.rail(((-19.85,-5.7),(-19.85,6.1)),4.06,4.85,n=34)
    s.win(((-17.5,6.1),(-17.5,-5.7)),0.5,1.7,0.25,3.45,'door')
    BX(-17.72,-17.42,-5.9,6.3,3.5,3.95,mat='trim')
    for v in (-6.0,6.4): BX(-18.1,-17.3,v-0.3,v+0.3,6.0,6.85,mat='trim')
    for t in (0.28,0.72): s.win(((-25.7,6.1),(-25.7,-15.6)),t,3.0,0.15,3.1,'door')
    s.band(2.4,19.7,-5.7,5,0,0.55,mat='trim',off=0.08)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.8m/ridge 9.8m from 2 stories + porch; Overture height 8.5m.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
