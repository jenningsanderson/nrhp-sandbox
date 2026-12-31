#!/usr/bin/env python3
"""Northfield Graded School (100010436), Northfield, Washington County, VT.
Evidence: Nomination PDFs placeholders; substitute VT SHPO nomination form summary via web search 2026-12-30.
Evidence: 1876 wood-frame graded school (Gray Building), rectangular plan, primary west facade, small single-story brick rear addition 1927; tall edifice with cupola, tall windows, high ceilings.
Evidence: Three tall stories implied by footprint height; grey painted exterior (Gray Building). Bay count inferred from 29m facade, flagged.
Match: confident (point-in-footprint, score 90). Chosen ab2c8bf2-42d9-4f70-8d99-b8879f53a086 score 90.0 dist 0.0m.
Footprint problem: rear brick addition inside footprint rectangle, not separately modelled; fenestration rhythm inferred, flagged
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 79.4 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials/refinement, stage-5 judge fix (candidate)."""
import sys
from pathlib import Path
REF="100010436"; NAME='Northfield Graded School'; GERS="ab2c8bf2-42d9-4f70-8d99-b8879f53a086"
ANG=79.4; EAVE=11.4; TOTAL=15.2
WALL=[0.48, 0.5, 0.52]; ROOF=[0.32, 0.31, 0.3]; ACCENT=[0.13, 0.16, 0.19]; TEXTURE="clapboard"
ANCHOR=(-72.65463856666666, 44.1510712)
FOOTPRINTS=[
 {'gersId': 'ab2c8bf2-42d9-4f70-8d99-b8879f53a086', 'version': 1, 'outline': [[-72.6547628, 44.15122], [-72.654829, 44.1509645], [-72.6545933, 44.1509334], [-72.6545626, 44.1510485], [-72.6545566, 44.1510719], [-72.6545271, 44.1511889], [-72.6547628, 44.15122]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000007000000cb283ba2e72952c025404d2d5b1346403cdee4b7e82952c0b22d03ce5213464091eb4bdbe42952c0e26f20c951134640d30b885ae42952c010cea78e5513464062985d41e42952c01becf252561346402036a2c5e32952c055826a285a134640cb283ba2e72952c025404d2d5b134640",-72.65463856666666,44.1510712)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def BX(u0,u1,v0,v1,h0,h1,mat='trim'):
        s.prism([(u0,v0),(u1,v0),(u1,v1),(u0,v1)],h0,h1,mat=mat,cap=mat)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    # stage-1 massing/footprint lock
    s.walls(-14.4,14.4,-6.4,12.8,0,11.4)
    s.roof_gable(-14.4,14.4,-6.4,12.8,11.4,15.2,axis='u')
    # stage-2 identity/openings
    W(((-14.4,-6.4),(14.4,-6.4)),[0.071, 0.214, 0.357, 0.5, 0.643, 0.786, 0.929],1.45,1.2,3.8)
    W(((14.4,12.8),(-14.4,12.8)),[0.071, 0.214, 0.357, 0.5, 0.643, 0.786, 0.929],1.45,1.2,3.8)
    W(((-14.4,12.8),(-14.4,-6.4)),[0.125, 0.375, 0.625, 0.875],1.45,1.2,3.8)
    W(((14.4,-6.4),(14.4,12.8)),[0.125, 0.375, 0.625, 0.875],1.45,1.2,3.8)
    W(((-14.4,-6.4),(14.4,-6.4)),[0.071, 0.214, 0.357, 0.5, 0.643, 0.786, 0.929],1.45,5.0,7.6)
    W(((14.4,12.8),(-14.4,12.8)),[0.071, 0.214, 0.357, 0.5, 0.643, 0.786, 0.929],1.45,5.0,7.6)
    W(((-14.4,12.8),(-14.4,-6.4)),[0.125, 0.375, 0.625, 0.875],1.45,5.0,7.6)
    W(((14.4,-6.4),(14.4,12.8)),[0.125, 0.375, 0.625, 0.875],1.45,5.0,7.6)
    W(((-14.4,-6.4),(14.4,-6.4)),[0.071, 0.214, 0.357, 0.5, 0.643, 0.786, 0.929],1.45,8.8,11.0)
    W(((14.4,12.8),(-14.4,12.8)),[0.071, 0.214, 0.357, 0.5, 0.643, 0.786, 0.929],1.45,8.8,11.0)
    W(((-14.4,12.8),(-14.4,-6.4)),[0.125, 0.375, 0.625, 0.875],1.45,8.8,11.0)
    W(((14.4,-6.4),(14.4,12.8)),[0.125, 0.375, 0.625, 0.875],1.45,8.8,11.0)
    s.win(((-14.4,-6.4),(14.4,-6.4)),0.5,1.25,0.25,2.85,'door')
    s.walls(-1.9,1.9,-0.4,3.4,14.7,17.7); s.pyramid(0,1.5,2.35,2.65,17.7,20.3,mat='roof')
    for t in (0.28,0.5,0.72): s.win(((-1.9,3.4),(1.9,3.4)),t,0.85,15.35,17.1,'arch')
    BX(-3.7,3.7,-8.7,-6.25,3.72,4.02,mat='roof')
    for u in (-3.25,3.25): s.column(u,-8.4,0,3.72,r=0.17)
    s.steps(((-14.4,-6.4),(14.4,-6.4)),0.5,w=2.4,top=0.6,n=3)
    # stage-3 materials/refinement
    s.band(-14.4,14.4,-6.4,12.8,11.0,11.4,mat='trim',off=0.12); s.band(-14.4,14.4,-6.4,12.8,0,0.9,mat='trim',off=0.08)
    for u in (-10,10): s.chimney(u,3.2,14.2,16.0,w=0.9,mat='roof')
    # stage-5 judge fix: tall cupola with arched lights + finial, larger
    # entrance canopy, distinguished single-story brick rear addition
    for _seg in (((-1.9,-0.4),(1.9,-0.4)),((1.9,-0.4),(1.9,3.4)),((-1.9,3.4),(-1.9,-0.4))):
        for t in (0.28,0.5,0.72): s.win(_seg,t,0.85,15.35,17.1,'arch')
    BX(-2.15,2.15,-0.65,3.65,14.55,14.85,mat='trim')
    s.cyl(0,1.5,0.16,20.15,21.35,mat='trim',seg=8)
    s.cone(0,1.5,0.42,21.35,22.05,mat='roof',seg=8)
    s.brackets(((-3.5,-8.55),(3.5,-8.55)),3.75,n=8)
    s.walls(-6.5,6.5,12.8,16.6,0,3.6,mat='roof')
    BX(-6.8,6.8,12.6,16.9,3.6,3.92,mat='trim')
    for i in range(5): s.win(((-6.5,16.6),(6.5,16.6)),(i+0.5)/5,1.35,1.0,2.95,'arch')
    s.band(-14.4,14.4,-6.4,12.8,4.55,4.85,mat='trim',off=0.08)
    s.band(-14.4,14.4,-6.4,12.8,8.35,8.65,mat='trim',off=0.08)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 11.4m/ridge 15.2m, cupola to 19.4m; Overture height 16.3m corroborates tall mass.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
