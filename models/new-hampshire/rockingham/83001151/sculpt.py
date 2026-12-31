#!/usr/bin/env python3
"""Wiggin, Cornet Thomas, House (83001151), 249 Portsmouth Ave., Stratham.
Evidence: NPS nomination Section 7 read + Photos PDF viewed. 2.5-story Federal dwelling, post-and-beam, feather-edge clapboard (dark in photo), cornerboards, boxed cornice, gable asphalt roof, interior brick end chimneys corbelled caps, symmetrical south facade center monumental 6-panel door 5-light transom tapering pilasters/entablature, 9/6 sash both stories; 1-story west wing and 1.5-story rear ell and barn in text but outside chosen footprint, not modelled. Photo 1 viewed.
MATCH: Chosen 7d4f21e9 score36.2 dist3.8m 127.0m2 12.5x10.3m main block; next 23.3m 230m2. Confident main block; wing/ell/barn outside footprint flagged.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 22.1deg.
No procedural generator; explicit dimensions from evidence above."""
import sys
from pathlib import Path
REF="83001151"; NAME="Wiggin, Cornet Thomas, House"; GERS="7d4f21e9-956b-4f2a-96f5-78e44fbd4399"
ANG=22.1; EAVE=6.4; TOTAL=9.0
WALL=[0.42, 0.34, 0.28, 1]; ROOF=[0.4, 0.38, 0.36, 1]; ACCENT=[0.9, 0.88, 0.82, 1]; TEXTURE="clapboard"
ANCHOR=(-70.8984875,43.04106432)
FOOTPRINTS=[{'gersId': '7d4f21e9-956b-4f2a-96f5-78e44fbd4399', 'version': 4, 'outline': [[-70.8984502, 43.0411158], [-70.8985917, 43.0410736], [-70.8985434, 43.0409871], [-70.898402, 43.0410293], [-70.8984502, 43.0411158]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000006b85443580b951c0a82c54484385454040fdc28682b951c04f5d54e64185454058422dbc81b951c06907b7103f8545404e2a1a6b7fb951c0c1d6b672408545406b85443580b951c0a82c544843854540",-70.8984875,43.04106432)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)

    s.walls(-7.5,5.0,-6.2,4.1,0,EAVE)  # main block, front v=-6.2
    s.roof_gable(-7.5,5.0,-6.2,4.1,EAVE,TOTAL,axis='u',over=0.32)
#STAGE2
    F=((-7.5,-6.2),(5.0,-6.2))
    s.win(F,0.5,1.35,0.15,2.85,'door')
    for t in (0.12,0.31,0.69,0.88):
        s.win(F,t,0.92,1.3,3.1,'rect'); s.win(F,t,0.92,4.15,5.85,'rect')
    s.win(F,0.5,0.92,4.15,5.85,'rect')
    for seg in [((-7.5,4.1),(-7.5,-6.2)),((5.0,-6.2),(5.0,4.1))]:
        for t in (0.32,0.68):
            s.win(seg,t,0.88,1.3,3.1,'rect'); s.win(seg,t,0.88,4.15,5.85,'rect')
        s.win(seg,0.5,0.75,7.3,8.5,'rect')
    for t in (0.18,0.4,0.62,0.84):
        s.win(((5.0,4.1),(-7.5,4.1)),t,0.9,1.3,3.1,'rect')
        s.win(((5.0,4.1),(-7.5,4.1)),t,0.9,4.15,5.85,'rect')
#STAGE3
    s.chimney(-6.6,-1.05,TOTAL-1.3,TOTAL+1.05,0.95,mat='accent')
    s.chimney(4.1,-1.05,TOTAL-1.3,TOTAL+1.05,0.95,mat='accent')
    s.band(-7.5,5.0,-6.2,4.1,0,0.5,mat='accent',off=0.06)
    s.box(-2.3,-0.2,-6.55,-6.15,2.85,3.25,mat='trim')
    s.steps(F,0.5,w=2.0,top=0.3,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.4m/total 9.0m from nomination form, story count and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
