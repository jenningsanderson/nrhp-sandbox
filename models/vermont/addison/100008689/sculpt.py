#!/usr/bin/env python3
"""East Monkton Church (100008689), Monkton, Addison County, VT.
Evidence: 1867 East Monkton Church: 46x35ft timber-frame late Greek Revival Methodist church seating 250 at 405 Church Rd (substitute VT nomination summary).
Evidence: Rectangular gable-front church form in footprint 15.5x11.7m, named East Monkton Church; tall side windows and front belfry/steeple modelled from church type/photos substitute, flagged.
Evidence: Community building since 2006 association purchase; National Register listed 2023 under Religious Buildings MPS.
Match: confident (point-in-footprint, named East Monkton Church, score 115). Chosen 7e9e3ffd-6ae2-4aac-a788-f9fec959f0c1 score 115.0 dist 0.0m.
Footprint problem: none for footprint; nomination PDF via VT SHPO substitute
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at -78.9 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials/refinement (candidate)."""
import sys
from pathlib import Path
REF="100008689"; NAME='East Monkton Church'; GERS="7e9e3ffd-6ae2-4aac-a788-f9fec959f0c1"
ANG=-78.9; EAVE=5.6; TOTAL=16.4
WALL=[0.97, 0.97, 0.95]; ROOF=[0.38, 0.38, 0.39]; ACCENT=[0.32, 0.44, 0.52]; TEXTURE="clapboard"
ANCHOR=(-73.10970855, 44.20463785)
FOOTPRINTS=[
 {'gersId': '7e9e3ffd-6ae2-4aac-a788-f9fec959f0c1', 'version': 1, 'outline': [[-73.1096517, 44.20471], [-73.1097973, 44.2046972], [-73.1097614, 44.2045657], [-73.1096238, 44.2045785], [-73.1096517, 44.20471]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000da5c9088044752c00395f1ef331a46401a2c41eb064752c098ca9184331a46403ed7ad54064752c012b177352f1a46403ff78a13044752c07c7bd7a02f1a4640da5c9088044752c00395f1ef331a4640",-73.10970855,44.20463785)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    # massing/footprint lock
    s.walls(-7.8,7.7,-5.7,6.0,0,5.6)
    s.roof_gable(-7.8,7.7,-5.7,6.0,5.6,9.0,axis='u')
    # identity/openings
    W(((-7.8,-5.7),(7.7,-5.7)),[0.125, 0.375, 0.625, 0.875],1.35,1.0,5.0,'rect')
    W(((7.7,6.0),(-7.8,6.0)),[0.125, 0.375, 0.625, 0.875],1.22,1.3,4.6,'rect')
    W(((-7.8,6.0),(-7.8,-5.7)),[0.167, 0.5, 0.833],1.22,1.3,4.6,'rect')
    W(((7.7,-5.7),(7.7,6.0)),[0.18, 0.82],1.25,1.0,5.0,'rect')
    s.win(((7.7,-5.7),(7.7,6.0)),0.5,1.35,0.2,2.9,'door')
    s.box(5.2,7.7,-1.5,1.5,8.5,11.0,mat='wall'); s.box(5.5,7.5,-1.2,1.2,11.0,13.2,mat='wall')
    for seg in [((7.5,-1.2),(7.5,1.2)),((5.5,1.2),(5.5,-1.2)),((5.5,-1.2),(7.5,-1.2)),((7.5,1.2),(5.5,1.2))]: s.win(seg,0.5,1.05,11.4,12.9,'arch')
    s.band(5.4,7.6,-1.3,1.3,13.0,13.35,mat='trim',off=0.10); s.cone(6.5,0,1.25,13.35,16.4,mat='roof',seg=8)
    # materials/refinement + stage-5 fix round (judge-addison-a HELD)
    s.band(-7.8,7.7,-5.7,6.0,5.05,5.6,mat='trim',off=0.16); s.band(-7.8,7.7,-5.7,6.0,0,0.5,mat='trim',off=0.07)
    s.steps(((7.7,-5.7),(7.7,6.0)),0.5,w=2.2,top=0.5,n=2)
    for v in (-5.5,5.8):
        for u in (-7.6,7.5): s.box(u-0.3,u+0.3,v-0.3,v+0.3,0,5.6,mat='trim')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 5.6m/ridge 9.0m/steeple 14.2m; Overture height 14.7m.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
