#!/usr/bin/env python3
"""Union Church (00000829), New Haven, Addison County, VT.
Evidence: 1851 Greek Revival Union Church, 1-story 4-bay-deep rectangular clapboard, front gable pediment, full entablature, square Doric corner pilasters, marble/limestone slab foundation (Sec.7).
Evidence: 7ft 20/20 double-hung side windows meeting entablature; centred double door with entablature and Doric pilasters; rear solid clapboard wall.
Evidence: Two-tier belfry over entrance: flush-board square base, 1880 Queen Anne open belfry with paired half-round arches, green metal pyramid roof with triangular dormers.
Match: confident (point-in-footprint, score 115, named Union Church). Chosen 6f424378-bd74-44cb-aac5-facf880f7d63 score 115.0 dist 0.0m.
Footprint problem: none; footprint 18.2x12.9m vs documented 51x36ft plan, model rooted in footprint
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at -44.9 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials/refinement (candidate)."""
import sys
from pathlib import Path
REF="00000829"; NAME='Union Church'; GERS="6f424378-bd74-44cb-aac5-facf880f7d63"
ANG=-44.9; EAVE=5.2; TOTAL=13.6
WALL=[0.97, 0.97, 0.95]; ROOF=[0.36, 0.37, 0.36]; ACCENT=[0.28, 0.50, 0.38]; TEXTURE="clapboard"
ANCHOR=(-73.1090464, 44.09264965)
FOOTPRINTS=[
 {'gersId': '6f424378-bd74-44cb-aac5-facf880f7d63', 'version': 1, 'outline': [[-73.1089644, 44.0925139], [-73.1088504, 44.0925959], [-73.1090035, 44.0927063], [-73.1090114, 44.0927119], [-73.109013, 44.0927108], [-73.1090167, 44.0927081], [-73.109071, 44.0926691], [-73.1090763, 44.0926653], [-73.1090785, 44.0926636], [-73.1091027, 44.0926463], [-73.1091164, 44.0926364], [-73.1091254, 44.0926299], [-73.1091194, 44.0926256], [-73.1091005, 44.092612], [-73.1089644, 44.0925139]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000f000000699bd145f94652c07476d77ed70b4640040aab67f74652c0311fb52eda0b464092e9d0e9f94652c00c51cfccdd0b46400979f30afa4652c09a39c9fbdd0b4640b075a911fa4652c035fe8ef2dd0b4640f14d2e21fa4652c083c9e8dbdd0b46404a7cee04fb4652c0c5ecc094dc0b46403251291bfb4652c0ad7ce074dc0b4640978c6324fb4652c0cbc39d66dc0b4640f019e489fb4652c0364c7ed5db0b4640445d5ac3fb4652c0a8357282db0b46406d0a1ae9fb4652c0dd90eb4bdb0b4640fc96efcffb4652c0dd62d927db0b46408bdea980fb4652c0cc9bc3b5da0b4640699bd145f94652c07476d77ed70b4640",-73.1090464,44.09264965)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    # massing/footprint lock
    s.walls(-2.9,15.3,-5.5,5.5,0,5.2)
    s.roof_gable(-2.9,15.3,-5.5,5.5,5.2,8.4,axis='u')
    # identity/openings
    W(((-2.9,-5.5),(15.3,-5.5)),[0.125, 0.375, 0.625, 0.875],1.30,0.9,4.75,'rect')
    W(((15.3,5.5),(-2.9,5.5)),[0.125, 0.375, 0.625, 0.875],1.22,1.1,4.5,'rect')
    s.win(((15.3,-5.5),(15.3,5.5)),0.5,1.35,0.2,2.9,'door')
    s.box(13.2,15.3,-1.4,1.4,7.8,10.0,mat='wall'); s.box(13.5,15.1,-1.1,1.1,10.0,11.8,mat='wall')
    for seg in [((15.1,-1.1),(15.1,1.1)),((13.5,1.1),(13.5,-1.1)),((13.5,-1.1),(15.1,-1.1)),((15.1,1.1),(13.5,1.1))]:
        for t in (0.28,0.72): s.win(seg,t,0.62,10.25,11.55,'arch')
    s.band(13.4,15.2,-1.2,1.2,11.55,11.85,mat='trim',off=0.10); s.pyramid(14.3,0,1.35,1.35,11.85,13.6,mat='accent')
    for du,dv in [(0,-1.15),(0,1.15),(-1.15,0),(1.15,0)]: s.pyramid(14.3+du,dv,0.34,0.34,11.9,12.55,mat='trim')
    for v in (-5.5,5.5):
        for u in (-2.9,15.3): s.box(u-0.34,u+0.34,v-0.34,v+0.34,0,5.2,mat='trim')
    # materials/refinement + stage-5 fix round (judge-addison-a HELD)
    s.band(-2.9,15.3,-5.5,5.5,4.55,5.2,mat='trim',off=0.18); s.band(-2.9,15.3,-5.5,5.5,0,0.5,mat='trim',off=0.06)
    s.steps(((15.3,-5.5),(15.3,5.5)),0.5,w=2.2,top=0.4,n=2)
    for v in (-1.15,1.15): s.box(15.25,15.55,v-0.22,v+0.22,0,3.6,mat='trim')
    s.box(15.25,15.6,-1.5,1.5,3.6,4.05,mat='trim')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 5.2m/ridge 8.4m/belfry 12.4m from 1 story + photos; Overture height 9.5m.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
