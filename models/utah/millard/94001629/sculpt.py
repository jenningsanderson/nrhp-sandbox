#!/usr/bin/env python3
"""Van's Hall (321 W. Main St., Delta).
Evidence: Two-story stucco-over-concrete-block two-part commercial Van's Hall, phases 1915-1930s, Spanish Colonial Revival facade reworked 1950s, eight square upper windows, belt course sill level, scored stucco/red piers below, six doors + two glass garage doors + display windows storefront, clerestoried dance hall N-S. NPS Text Sec.7 + Photos viewed.
MATCH: Point-in-footprint score 90 but 2264m2 82x49m merged Main St block row; Van's sculpted in west portion at NRHP point (21x49m strip), identity held, neighbours not modelled.
Frame u east, v north; anchor = footprint ring vertex-mean, never the NRHP point.
No procedural generator; explicit dimensions from evidence above. Unseen
elevations follow documented bay rhythm; inference labelled in README."""
import math, sys
from pathlib import Path
REF="94001629"; NAME="Van's Hall"; GERS="db5be333-d0c8-470b-91df-ab88de461ccb"
ANG=0; EAVE=7.2; TOTAL=8.8
WALL=[0.88, 0.86, 0.8, 1]; ROOF=[0.45, 0.42, 0.38, 1]; ACCENT=[0.62, 0.26, 0.18, 1]; TEXTURE="stucco"
ANCHOR=(-112.58225725833334, 39.35201661666667)
FOOTPRINTS=[
 {'gersId': 'db5be333-d0c8-470b-91df-ab88de461ccb', 'version': 2, 'outline': [[-112.5820588, 39.3520437], [-112.5816745, 39.3520399], [-112.5816714, 39.3522261], [-112.5826198, 39.3522356], [-112.5826243, 39.3519674], [-112.582546, 39.3519666], [-112.5825489, 39.3517924], [-112.5823809, 39.3517908], [-112.5823754, 39.3521264], [-112.5822618, 39.3521253], [-112.5822648, 39.3519436], [-112.5820605, 39.3519416], [-112.5820588, 39.3520437]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000d00000056968d7340255cc0a52199c40fad4340b39aae273a255cc08db1b8a40fad43403001ae1a3a255cc01926aebe15ad434022c08ea449255cc0543e5f0e16ad4340b7966eb749255cc00b218c440dad4340999a046f48255cc06424d63d0dad434088742e7b48255cc09d7d8a8807ad43402ad489ba45255cc050841e7b07ad4340ad3f78a345255cc07407567a12ad4340722dffc643255cc00ecc1b7112ad43402b6794d343255cc0ac04e67c0cad4340c7f2ae7a40255cc00c0d1f6c0cad434056968d7340255cc0a52199c40fad4340",-112.58225725833334,39.35201661666667)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    a,b,c,d=-31.6,50.4,-25.0,24.2  # footprint bbox in u/v metres about anchor
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)

    s.walls(a,a+21,c,d,0,7.2); s.box(a-0.3,a+21.3,c-0.3,d+0.3,7.2,7.55,mat='roof')
    s.walls(a+6,a+15,c+6,d-6,7.2,8.8); s.box(a+5.7,a+15.3,c+5.7,d-5.7,8.8,9.05,mat='roof')
    # identity: openings/features

    W(((a,c),(a+21,c)),[.1,.22,.34,.46,.58,.7,.82,.93],1.15,4.6,6.5)
    W(((a,c),(a+21,c)),[.14,.38,.62,.86],1.5,0,3.2,'door'); W(((a,c),(a+21,c)),[.26,.5,.74],2.2,0.5,3.4)
    for seg in [((a,d),(a,c)),((a+21,c),(a+21,d))]:
        W(seg,[.18,.42,.66,.88],1.1,1.4,3.8); W(seg,[.18,.42,.66,.88],1.1,4.6,6.5)
    W(((a+6,d-6),(a+15,d-6)),[.25,.5,.75],1.0,7.5,8.5)
    # materials/refinement

    s.band(a,a+21,c,d,4.25,4.65,mat='accent',off=0.14); s.band(a,a+21,c,d,6.85,7.25,off=0.18)
    for t in [.04,.2,.36,.52,.68,.84,.98]:
        u=a+21*t; s.box(u-0.4,u+0.4,c-0.3,c+0.2,0,4.3,mat='accent')
    s.steps(((a,c),(a+21,c)),0.5,w=2.2,top=0.4,n=3)
    # Stage 5: two-part Spanish Colonial facade - 8 square uppers, belt, 6 doors, storefront, clerestory
    W(((a,c),(a+21,c)),[.16,.28,.4,.52,.64,.76,.88],1.2,4.65,6.45)
    s.band(a,a+21,c,d,4.2,4.62,mat='accent',off=0.2); s.seg((a,c-0.12),(a+21,c-0.12),6.5,6.85,'accent',0.08)
    for t in [.08,.24,.4,.56,.72,.88]:
        u=a+21*t; s.box(u-0.75,u+0.75,c-0.28,c+0.05,0,3.25,mat='accent')
    W(((a,c),(a+21,c)),[.16,.32,.48,.64,.8,.94],1.35,0.45,3.3)
    for seg in [((a+6,c+6),(a+15,c+6)),((a+15,d-6),(a+6,d-6))]: W(seg,[.18,.38,.62,.82],0.95,7.5,8.55)
    for t in [.04,.2,.36,.52,.68,.84,.98]:
        u=a+21*t; s.box(u-0.45,u+0.45,c-0.38,c+0.18,0,4.25,mat='accent')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 7.2m two stories, clerestory 8.8 from photos; Overture ML 4.4 rejected.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
