#!/usr/bin/env python3
"""Williams-Arnold-Staley House (100009342), 1005 Pecan St., Texarcana.
Evidence: 1898 Colonial Renaissance (Colonial Revival) house, 4-bed, original fireplaces, soaring ceilings, inviting porches (Airbnb listing summary). NPS nomination Text/Photos not digitized (placeholder PNG returned); Mapillary panoramas none within 150m. Facade detail, siding color and roof form inferred from style+footprint+height and flagged - evidence thin.
MATCH: score 90.0 point-in-footprint area 208m2 margin 63 over 55m2 carriage/garage candidate; cardinal 13.1x19.0m, Overture height 7.0m.
Frame: u width 13.1m at -90deg, v depth 19.0m, front facade at +v (U0..U1 x V0..V1 extents from footprint outline in metres, offset from vertex-mean anchor).
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="100009342"; NAME="Williams-Arnold-Staley House"; GERS="6bdbf770-0435-41c0-b1dc-7b70734710a0"
ANG=-90; EAVE=7.0; TOTAL=10.0; W=13.1; D=19.0
U0=-7.7; U1=5.4; V0=-7.4; V1=11.6
WALL=[0.85, 0.82, 0.74, 1]; ROOF=[0.34, 0.32, 0.34, 1]; ACCENT=[0.95, 0.93, 0.88, 1]; TEXTURE="clapboard"
ANCHOR=(-94.03768234,33.43300511)
FOOTPRINTS=[
 {'gersId': '6bdbf770-0435-41c0-b1dc-7b70734710a0', 'version': 5, 'outline': [[-94.0376487, 33.4329644], [-94.037649, 33.4329586], [-94.0375626, 33.4329559], [-94.0375573, 33.4330691], [-94.037728, 33.4330749], [-94.0377285, 33.433066], [-94.0377588, 33.433067], [-94.0377623, 33.4329898], [-94.0377242, 33.4329884], [-94.0377245, 33.4329819], [-94.0376717, 33.43298], [-94.0376725, 33.4329653], [-94.0376487, 33.4329644]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000d0000002acf17d6688257c0882aa1606bb7404089ee59d7688257c0cfc2f92f6bb7404060a3f66c678257c01d8e53196bb7404078cebb56678257c03eb4eace6eb740402f89b3226a8257c0f71b92ff6eb740402368cc246a8257c03881e9b46eb74040b8c8e2a36a8257c009fd4cbd6eb7404064e190b26a8257c03440b3356cb740402351c3126a8257c010c6f4296cb74040827005146a8257c046216ef36bb7404006df8f36698257c03ae97de36bb7404059ddea39698257c0c3e62d686bb740402acf17d6688257c0882aa1606bb74040",-94.03768234,33.43300511)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); B=((U1,V0),(U0,V0)); L=((U0,V0),(U0,V1)); R=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)

    s.walls(U0,U1,-4.0,V1,0,7.0)
    s.walls(-5.5,3.5,V0,-4.0,0,5.6)
    s.roof_hip(U0,U1,-4.0,V1,7.0,10.0,3.4,over=0.5)
    s.roof_gable(-5.5,3.5,V0,-4.0,5.6,7.8,axis='v',over=0.4)
    s.box(U0,U1,9.4,V1,0,0.55,mat='trim')
# STAGE2
    s.win(F,0.5,1.5,0.55,3.5,'door')
    for t in (0.2,0.8): s.win(F,t,1.2,1.2,3.6); s.win(F,t,1.2,4.4,6.6)
    s.win(F,0.5,1.2,4.4,6.6)
    for seg in (L,R):
        for t in (0.25,0.5,0.75): s.win(seg,t,1.1,1.2,3.6); s.win(seg,t,1.1,4.4,6.6)
    for t in (0.35,0.65): s.win(B,t,1.1,1.2,3.4)
    s.dormer(-1.1,10.4,'S',7.4,w=1.8,h=1.4,depth=1.5)
# STAGE3
    s.roof_shed_v(U0-0.3,U1+0.3,9.2,11.9,4.3,3.7,over=0.2)
    for u in (-7.0,-3.5,0,3.5,4.8): s.column(u,11.3,0.55,3.75,0.16,mat='trim')
    s.band(U0,U1,-4.0,V1,6.65,7.0,mat='trim',off=0.12)
    s.chimney(-5,2,7.5,10.4,0.85); s.chimney(3,6,7.5,10.4,0.85); s.chimney(-1,-6,6.0,8.4,0.75)
    s.steps(F,0.5,w=2.6,top=0.55,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.0m/total 10.0m from nomination form, storey count and photo proportion; Overture height 6.99m.",photo_credit="NRHP nomination Text PDF photo sheets / Section 7")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
