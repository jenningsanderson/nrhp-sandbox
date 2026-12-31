#!/usr/bin/env python3
"""Parish House (93000688), 109 S. F St., Virginia City.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF. 1876 Italianate two floors over full basement, facing west SE corner S F/Taylor, redwood tongue-groove walls paint near original, gentle-slope roof to center rectangular flat top rise ~6ft, scroll brackets under eaves, porch scrolled brackets decorative panels, arched windows floral molding ~3x7ft two glass sections, bay windows column moldings (photo: two-story front bay), ceilings 11ft/10ft, floors ~1000sqft each, length 38ft, red brick chimney east rear flat roof, 1982 south addition+garage NOT modelled as historic mass. Photo 1 viewed looking east.
MATCH: Stage-5 rematch check: c0aa916f 90.1m2 11.6x7.7m dist20.7m score19.3 matches 38ft/~1000sqft text but is 20.7m away with no name/address evidence vs chosen ebd0dba5 ML 60.2m2 6.6x9.1m dist3.4m score36.6; kept GERS and documented ML fragment, model shrunk 8x11.6m -> 7.2x10.6m total (main 7.2x9.9m, bay/porch inside front line). Rejected 191m2 west neighbour (includes other/addition mass). Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 7.2m at 80.6deg, v total depth 10.6m, front facade at +v.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="93000688"; NAME="Parish House"; GERS="ebd0dba5-506b-4791-9d6a-c3a71e21008d"
ANG=80.6; EAVE=7.4; TOTAL=9.4; W=7.2; D=10.6
WALL=[0.9, 0.87, 0.8, 1]; ROOF=[0.3, 0.29, 0.3, 1]; ACCENT=[0.5, 0.45, 0.4, 1]; TEXTURE="clapboard"
ANCHOR=(-119.64787005,39.3089649)
FOOTPRINTS=[
 {'gersId': 'ebd0dba5-506b-4791-9d6a-c3a71e21008d', 'version': 1, 'outline': [[-119.6479285, 39.3089423], [-119.6478241, 39.3089289], [-119.6478116, 39.3089875], [-119.647916, 39.3090009], [-119.6479285, 39.3089423]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000005e6919a977e95dc0ee6cd96b8ba74340e1c336f375e95dc0062571fb8aa743400bfec8be75e95dc0b8af03e78ca7434087a3ab7477e95dc0a0f76b578da743405e6919a977e95dc0ee6cd96b8ba74340",-119.64787005,39.3089649)
T,_th=uv_transform(ANG)
W2=W/2; V0,V1=-5.3,4.6  # main; bay/porch to v=5.3
F=((-W2,V1),(W2,V1)); Bk=((W2,V0),(-W2,V0)); Lf=((-W2,V0),(-W2,V1)); Rt=((W2,V1),(W2,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 5 (largest first): shrunk toward ML footprint, three-sided bay,
    # paired front window, expressed full basement.
    s.walls(-W2,W2,V0,V1,0,EAVE)
    s.roof_hip(-W2,W2,V0,V1,EAVE,9.0,2.6,over=0.4)
    s.box(-2.0,2.0,-2.9,2.9,8.95,9.25,mat='roof')  # center flat roof portion
    s.band(-W2,W2,V0,V1,0,0.9,mat='trim',off=0.08)  # full basement level
    # Three-sided two-story front bay (trapezoid prism, inside front line)
    bay=[(-3.05,V1),(-2.65,5.3),(-0.95,5.3),(-0.55,V1)]
    s.prism(bay,0.9,7.0,mat='wall',cap='trim')
    s.prism(bay,0,0.9,mat='trim')
    for h0,h1 in ((1.3,3.6),(4.6,6.9)):
        s.win(((-2.65,5.3),(-0.95,5.3)),0.5,0.95,h0,h1,'arch')
        s.win(((-3.05,V1),(-2.65,5.3)),0.5,0.5,h0,h1,'arch')
        s.win(((-0.95,5.3),(-0.55,V1)),0.5,0.5,h0,h1,'arch')
    # Paired front window above entry porch; door below
    s.win(F,(2.15+W2)/W,1.15,1.0,3.5,'door')
    for u in (1.55,2.75): s.win(F,(u+W2)/W,0.82,4.6,6.9,'arch')
    for t in (0.15,0.38,0.62,0.85):
        s.win(Lf,t,0.85,1.3,3.7,'arch'); s.win(Lf,t,0.85,4.7,7.0,'arch')
        s.win(Rt,t,0.85,1.3,3.7,'arch'); s.win(Rt,t,0.85,4.7,7.0,'arch')
        s.win(Lf,t,0.6,0.22,0.72); s.win(Rt,t,0.6,0.22,0.72)  # basement windows
    s.win(Bk,0.35,0.85,1.3,3.7,'arch'); s.win(Bk,0.65,0.85,4.7,7.0,'arch')
    # Porch inside front line, scroll-bracket approximation
    s.box(0.95,3.55,V1,5.3,3.85,4.05,mat='trim')
    s.column(1.15,5.12,0.9,3.85,0.09); s.column(3.35,5.12,0.9,3.85,0.09)
    s.brackets(((0.95,5.32),(3.55,5.32)),3.85,n=5)
    s.band(-W2,W2,V0,V1,6.95,7.4,mat='trim',off=0.1)
    s.brackets(((-W2,V1+0.4),(W2,V1+0.4)),7.35,n=8)
    s.chimney(0.7,-3.4,8.6,10.1,0.65,mat='wall')
    s.steps(F,(2.15+W2)/W,w=1.8,top=0.95,n=4)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.4m/total 9.4m from nomination form + photo proportion; no Overture height used.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
