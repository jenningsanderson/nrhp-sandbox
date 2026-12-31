#!/usr/bin/env python3
"""Sullivan, Roger, House (04000150), 168 Walnut St., Manshester.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (photo 1 viewed).
1892 2.5-story Queen Anne, east facade to Walnut St, steeply hipped slate roof with cross gables and 3-story circular north tower with conical roof/finial, clapboard + patterned shingle walls with belt courses, full east porch with pediments/square posts on shingled bases, 2-story 3-sided south-east bay, varied 1/1 + stained glass, exterior brick chimney north. Photo 1 viewed (south/east).
MATCH: confident: score 38.8, 1.2m, 254m2 with north tower notch in outline; second candidate 114.4m2 south at 6.2m is carriage house, rejected for main house. City spelled Manshester in source props, Manchester in nomination.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 7.5deg from east.
Heights eave 7.5m/total 13.0m estimated from story count + photo proportion.
No procedural generator; explicit dimensions from evidence above."""
import sys
from pathlib import Path
REF="04000150"; NAME="Sullivan, Roger, House"; GERS="d642de75-e47d-46cc-90c9-c61d58761af8"
ANG=7.5; EAVE=7.5; TOTAL=13.0
WALL=[0.85, 0.8, 0.72, 1]; ROOF=[0.3, 0.32, 0.36, 1]; ACCENT=[0.45, 0.38, 0.32, 1]; TEXTURE="clapboard"
ANCHOR=(-71.45757010416666,42.998410129166665)
FOOTPRINTS=[
 {'gersId': 'd642de75-e47d-46cc-90c9-c61d58761af8', 'version': 2, 'outline': [[-71.4577168, 42.9984327], [-71.4576985, 42.9983321], [-71.4576438, 42.9983374], [-71.4576429, 42.9983326], [-71.4575296, 42.9983436], [-71.4575305, 42.9983485], [-71.4575073, 42.9983508], [-71.4575048, 42.998337], [-71.4574411, 42.9983433], [-71.4574526, 42.9984066], [-71.4574406, 42.9984078], [-71.4574466, 42.9984407], [-71.457473, 42.9984381], [-71.4574763, 42.9984562], [-71.457586, 42.9984454], [-71.4575898, 42.9984521], [-71.4575965, 42.9984576], [-71.4576054, 42.9984611], [-71.4576153, 42.9984622], [-71.4576251, 42.9984609], [-71.4576331, 42.9984575], [-71.4576394, 42.9984526], [-71.4576432, 42.9984465], [-71.4576443, 42.9984398], [-71.4577168, 42.9984327]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000190000001bb5673b4bdd51c0e5e088a4cc7f4540693ba6ee4add51c00406a458c97f4540e68d38094add51c0d4af1985c97f4540c82f72054add51c0ecc3d55cc97f4540ed3c3b2a48dd51c0e0151cb9c97f45400b9b012e48dd51c05dc136e2c97f45409acbb2cc47dd51c0bcf781f5c97f4540d57036c247dd51c081b1be81c97f4540291609b746dd51c022d797b6c97f4540171e45e746dd51c0278e97c9cb7f45403537f0b446dd51c02189a8d3cb7f4540a6aa1ace46dd51c068bfa4e7cc7f45406473d53c47dd51c04a4ad5d1cc7f45407cccac4a47dd51c085beaa69cd7f4540e146ca1649dd51c0bbeb110fcd7f4540ec7eba2649dd51c0af0f4647cd7f4540e690d44249dd51c0a9386975cd7f454046de286849dd51c0026ac592cd7f45408de9ae9149dd51c067a5ff9bcd7f45400a95c9ba49dd51c0d8ea1791cd7f45404b8457dc49dd51c014799274cd7f45401c17c4f649dd51c097cd774bcd7f4540284fb4064add51c020274c18cd7f4540da6c510b4add51c02c0318e0cc7f45401bb5673b4bdd51c0e5e088a4cc7f4540",-71.45757010416666,42.998410129166665)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-8.0,8.5,-7.2,4.0,0,7.5); s.roof_hip(-8.0,8.5,-7.2,4.0,7.5,11.0,4.2,over=0.4)
    s.cyl(-3.2,4.4,2.3,0,9.5); s.cone(-3.2,4.4,2.65,9.5,13.0,seg=14)
    s.box(8.5,10.4,-6.5,3.5,3.35,3.7,mat='roof')
    # two-story three-sided south-east bay (was a flat-topped rectangle)
    s.prism([(4.2,-7.2),(5.0,-8.9),(7.7,-8.9),(8.5,-7.2)],0,6.0,mat='wall')
    s.prism([(4.1,-7.15),(4.95,-9.05),(7.75,-9.05),(8.6,-7.15)],6.0,6.35,mat='roof',cap='roof')
    for h0,h1 in ((1.1,3.0),(4.3,5.7)):
        s.win(((5.0,-8.9),(7.7,-8.9)),0.5,1.2,h0,h1)
        s.win(((4.2,-7.2),(5.0,-8.9)),0.5,0.7,h0,h1); s.win(((7.7,-8.9),(8.5,-7.2)),0.5,0.7,h0,h1)
    E=((8.5,-7.2),(8.5,4.0)); So=((8.5,-7.2),(-8.0,-7.2)); N=((-8.0,4.0),(8.5,4.0)); W=((-8.0,4.0),(-8.0,-7.2))
    s.win(E,0.55,1.4,0.15,3.0,'door')
    for t in (0.18,0.38,0.75,0.9):
        s.win(E,t,1.05,1.1,3.0); s.win(E,t,1.05,4.3,6.4)
    for seg in (So,N,W):
        for t in (0.2,0.45,0.7,0.9):
            s.win(seg,t,1.0,1.1,3.0); s.win(seg,t,1.0,4.3,6.4)
    TS=((-5.2,6.55),(-1.2,6.55))
    for h0,h1 in ((1.1,3.0),(4.3,6.4),(7.6,9.2)): s.win(TS,0.5,1.1,h0,h1)
    s.band(-8.0,8.5,-7.2,4.0,3.55,3.85,mat='trim',off=0.08)
    s.band(-8.0,8.5,-7.2,4.0,6.7,7.05,mat='trim',off=0.08)
    for v in (-6.0,-3.6,-1.2,1.2,3.2): s.column(10.1,v,0,3.35,0.13)
    s.rail(((10.1,-6.2),(10.1,3.4)),0.15,1.0,n=14)
    # documented cross gables through the steep hip (dormers removed: not a substitute)
    s.roof_gable(3.8,8.6,-3.6,0.4,7.5,10.9,axis='u',over=0.3)  # east cross gable
    s.win(((8.35,-3.6),(8.35,0.4)),0.5,0.9,8.0,9.6)
    s.roof_gable(-2.2,1.8,-7.3,-2.0,7.5,10.9,axis='v',over=0.3)  # south cross gable
    s.win(((1.8,-7.35),(-2.2,-7.35)),0.5,0.9,8.0,9.6)
    s.band(-8.0,8.5,-7.2,4.0,5.9,6.7,mat='accent',off=0.03)  # patterned-shingle course
    # porch pediment over the east entrance + finial on the tower cone
    s.roof_gable(8.4,10.7,-2.7,0.7,3.7,5.0,axis='u',over=0.15)
    s.win(((10.6,-2.7),(10.6,0.7)),0.5,0.8,4.0,4.7,'disc')
    s.column(-3.2,4.4,12.9,13.8,0.06,mat='accent'); s.cone(-3.2,4.4,0.22,13.5,13.9,mat='accent',seg=8)
    s.chimney(5.8,3.2,7.5,11.6,w=0.95,mat='accent')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.5m/total 13.0m from nomination story count + photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
