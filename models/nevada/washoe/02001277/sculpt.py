#!/usr/bin/env python3
"""Nichols, Mary Lee, School (02001277), 400-406 Pyramid Way, Sparks.
Evidence read/viewed: 1917+1920 school 3,634sqft, red brick painted white, sill course, entrance bay bracketed by side bays stepped parapets flat roofs behind, low hipped composition roof wide eaves, roof extensions on brackets over doors, 1/1 sash singly/triples segmental arches. Photo1 long white school, stepped parapet bays.
MATCH: Top 468977a5 score36.6 dist3.4m area234m2, score>=34 accepted; smaller than 338m2 stated (parapet bays modelled within).
Frame: u at 89deg from east, u -9.5..9.5m, v -6.5..6.5m, front +v unless body notes otherwise.
Anchor = footprint ring vertex-mean (-119.7524177, 39.5373359), never the NRHP point.
No arguments; writes candidate.gltf beside itself. No generator, no photo textures.
Stage-5 fix round applied against independent judge HELD verdict (stage-3 mean 3.10); pending independent re-judge. Fix agent ce97b4f7-250e-442e-b7aa-ee16cf143927.
"""
import math, sys
from pathlib import Path
REF="02001277"; NAME='Nichols, Mary Lee, School'; GERS="468977a5-8e9e-45cc-afe4-d170bfa3c709"
ANG=89; EAVE=3.8; TOTAL=5.35
U0,U1,V0,V1=-9.5,9.5,-6.5,6.5
WALL=[0.88, 0.85, 0.8, 1]; ROOF=[0.3, 0.27, 0.25, 1]; ACCENT=[0.42, 0.36, 0.32, 1]; TEXTURE="brick"
ANCHOR=(-119.7524177,39.5373359)
FOOTPRINTS=[
 {'gersId': '468977a5-8e9e-45cc-afe4-d170bfa3c709', 'version': 3, 'outline': [[-119.7523252, 39.5372353], [-119.7523221, 39.537396], [-119.7523218, 39.5374107], [-119.7524491, 39.5374121], [-119.7524492, 39.5374047], [-119.752451, 39.5373131], [-119.7524797, 39.5373134], [-119.75248, 39.5373006], [-119.7524812, 39.5372372], [-119.7523252, 39.5372353]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000a0000003a7d981826f05dc0dde05520c4c44340b7e3970b26f05dc028806264c9c4434058c4550a26f05dc09f82b2dfc9c44340e619452028f05dc0c2fc70ebc9c44340b079b02028f05dc0bd9b5dadc9c44340eb353d2828f05dc02f1bf8acc6c44340d9999da028f05dc0ee597cafc6c4434039b9dfa128f05dc0838f1c44c6c44340b636e8a628f05dc0e9184630c4c443403a7d981826f05dc0dde05520c4c44340",*ANCHOR)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.roof_hip(U0,U1,V0,V1,EAVE,TOTAL,3.1,over=.85)
    s.band(U0,U1,V0,V1,EAVE-.24,EAVE+.02,mat='trim',off=.58)  # wide eave fascia
    for cx in (-5.5,5.5):  # solid stepped-parapet bays, flat roof capped behind parapet
        s.walls(cx-2.2,cx+2.2,V1-1,V1+1.4,0,4.7)
        s.box(cx-2.25,cx+2.25,V1-1.05,V1+1.45,4.62,4.82,mat='roof')
        s.box(cx-2.4,cx+2.4,V1+.95,V1+1.55,4.7,5.12,mat='trim')
        s.box(cx-1.45,cx+1.45,V1+.95,V1+1.55,5.12,5.48,mat='trim')
        for t in (.25,.5,.75): s.win(((cx-2.2,V1+1.4),(cx+2.2,V1+1.4)),t,.85,1.2,3.15,'arch')
    s.walls(-2.0,2.0,V1-1,V1+1.2,0,4.3); s.box(-2.05,2.05,V1-1.05,V1+1.25,4.22,4.4,mat='roof')
    s.win(((-2,V1+1.2),(2,V1+1.2)),.5,1.5,.1,2.8,'door')
    s.roof_shed_v(-2.6,2.6,V1+.4,V1+2.2,3.6,3.25,over=.15)
    s.brackets(((-2.4,V1+2.2),(2.4,V1+2.2)),3.3,n=5)
    for t in (.06,.16,.84,.94): s.win(F,t,1.3,1.2,3.1)
    for t in (.12,.3,.5,.7,.88): s.win(Bk,t,1.3,1.2,3.1)
    for seg in (Lf,Rt):
        s.win(seg,.35,1.2,1.2,3.1); s.win(seg,.65,1.2,1.2,3.1)
    s.band(U0,U1,V0,V1,.95,1.15,mat='trim',off=.07)
    s.chimney(-8,-3,4.0,5.9,.6,mat='accent'); s.chimney(8,-3,4.0,5.9,.6,mat='accent')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,
 "Eave 3.8m/total 5.6m from nomination form, photo proportion and Overture height 3.5543181896209717.",
 photo_credit="NRHP nomination Photos PDF / substitute source in README")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",
          extras={"held":True,"heldReason":"stage-5 fix applied; pending independent re-judge (stage-3 HELD mean 3.10)"}))
if __name__=="__main__":
    main()
