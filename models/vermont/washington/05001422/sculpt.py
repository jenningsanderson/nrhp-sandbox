#!/usr/bin/env python3
"""National Clothespin Factory (05001422), Montpelier, Washington County, VT.
Evidence: c.1918 three-story 2x12-bay wood-frame factory, flat overhanging roof, grey clapboard, granite foundation, elevator shaft past roofline at east corner (Section 7).
Evidence: Two-story shed addition north facade; one-story c.1925 addition west facade raised to three stories at southwest end; associated 1-story office/storage by river not modelled.
Evidence: East primary facade two entrances, regular industrial sash. Photos PDF placeholder; text only.
Match: confident (point-in-footprint, score 90). Chosen ed041d31-d7d1-4032-9db5-8724899ea4c0 score 90.0 dist 0.0m.
Footprint problem: footprint merges main block and additions; modelled as one 3-story mass with elevator tower, addition heights simplified
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 36.2 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials/refinement, stage-5 judge fix (candidate)."""
import sys
from pathlib import Path
REF="05001422"; NAME='National Clothespin Factory'; GERS="ed041d31-d7d1-4032-9db5-8724899ea4c0"
ANG=36.2; EAVE=9.6; TOTAL=10.0
WALL=[0.5, 0.52, 0.52]; ROOF=[0.32, 0.31, 0.3]; ACCENT=[0.13, 0.17, 0.2]; TEXTURE="clapboard"
ANCHOR=(-72.57075400000001, 44.25228625)
FOOTPRINTS=[
 {'gersId': 'ed041d31-d7d1-4032-9db5-8724899ea4c0', 'version': 1, 'outline': [[-72.5707656, 44.2523557], [-72.5710244, 44.2522192], [-72.5709188, 44.2521165], [-72.5705175, 44.2523281], [-72.5705776, 44.2523866], [-72.5707201, 44.2523114], [-72.5707656, 44.2523557]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000007000000a36b706c872452c0c73a0b314d204640f4cdeca98b2452c02eb6ffb748204640fbaa01ef892452c018247d5a45204640ec12d55b832452c050ae84494c20464021f5e857842452c06d7940344e204640df2a99ad862452c039b46dbd4b204640a36b706c872452c0c73a0b314d204640",-72.57075400000001,44.25228625)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def BX(u0,u1,v0,v1,h0,h1,mat='trim'):
        s.prism([(u0,v0),(u1,v0),(u1,v1),(u0,v1)],h0,h1,mat=mat,cap=mat)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    # stage-1 massing/footprint lock
    s.walls(-21.8,18,-7.4,6.7,0,9.6)
    BX(-21.8,18,-7.4,6.7,9.6,10.0,mat='roof')
    # stage-2 identity/openings
    W(((-21.8,-7.4),(18,-7.4)),[0.042, 0.125, 0.208, 0.292, 0.375, 0.458, 0.542, 0.625, 0.708, 0.792, 0.875, 0.958],1.7,1.0,3.2)
    W(((18,6.7),(-21.8,6.7)),[0.042, 0.125, 0.208, 0.292, 0.375, 0.458, 0.542, 0.625, 0.708, 0.792, 0.875, 0.958],1.7,1.0,3.2)
    W(((-21.8,6.7),(-21.8,-7.4)),[0.25, 0.75],1.7,1.0,3.2)
    W(((18,-7.4),(18,6.7)),[0.25, 0.75],1.7,1.0,3.2)
    W(((-21.8,-7.4),(18,-7.4)),[0.042, 0.125, 0.208, 0.292, 0.375, 0.458, 0.542, 0.625, 0.708, 0.792, 0.875, 0.958],1.7,4.2,6.4)
    W(((18,6.7),(-21.8,6.7)),[0.042, 0.125, 0.208, 0.292, 0.375, 0.458, 0.542, 0.625, 0.708, 0.792, 0.875, 0.958],1.7,4.2,6.4)
    W(((-21.8,6.7),(-21.8,-7.4)),[0.25, 0.75],1.7,4.2,6.4)
    W(((18,-7.4),(18,6.7)),[0.25, 0.75],1.7,4.2,6.4)
    W(((-21.8,-7.4),(18,-7.4)),[0.042, 0.125, 0.208, 0.292, 0.375, 0.458, 0.542, 0.625, 0.708, 0.792, 0.875, 0.958],1.7,7.4,9.2)
    W(((18,6.7),(-21.8,6.7)),[0.042, 0.125, 0.208, 0.292, 0.375, 0.458, 0.542, 0.625, 0.708, 0.792, 0.875, 0.958],1.7,7.4,9.2)
    W(((-21.8,6.7),(-21.8,-7.4)),[0.25, 0.75],1.7,7.4,9.2)
    W(((18,-7.4),(18,6.7)),[0.25, 0.75],1.7,7.4,9.2)
    s.win(((18,-7.4),(18,6.7)),0.5,1.25,0.25,2.85,'door')
    BX(14.5,18,3.5,6.7,0,12.2,mat='wall'); BX(14.3,18.2,3.3,6.9,12.2,12.6,mat='roof')
    BX(-21.8,-14,-7.4,6.7,0,6.4,mat='wall')
    for t in (0.15,0.85): s.win(((-21.8,-7.4),(18,-7.4)),t,1.4,0.2,3.0,'door')
    # stage-3 materials/refinement
    s.band(-21.8,18,-7.4,6.7,9.2,9.6,mat='trim',off=0.12); s.chimney(-8,0,9.6,11.4,w=0.9,mat='roof')
    # stage-5 judge fix: distinguish north shed + west additions, regular
    # industrial sash across the long facade, two east entrances
    s.walls(-14,14,6.7,9.3,0,6.2); s.roof_shed_v(-14,14,6.7,9.3,6.2,5.35)
    for i in range(8): s.win(((-14,9.3),(14,9.3)),(i+0.5)/8,1.7,1.1,3.3)
    for i in range(8): s.win(((-14,9.3),(14,9.3)),(i+0.5)/8,1.7,3.9,5.5)
    BX(-22.0,-13.9,-7.6,6.9,6.35,6.72,mat='roof')
    s.seg((-14,-7.55),(-14,6.85),0,9.6,'trim',off=0.1)
    s.seg((14.4,-7.55),(14.4,6.85),0,9.6,'trim',off=0.1)
    for t in (0.24,0.76):
        s.win(((18,-7.4),(18,6.7)),t,1.55,0.2,3.15,'door')
        s.steps(((18,-7.4),(18,6.7)),t,w=2.2,top=0.4,n=2)
    for h0 in (1.2,4.4,7.6): s.win(((18,3.5),(18,6.7)),0.5,1.25,h0,h0+2.1)
    s.band(-21.8,18,-7.4,6.7,0,0.8,mat='trim',off=0.09)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 9.6m flat roof from 3 stories; elevator shaft to 12.6m; no Overture height.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
