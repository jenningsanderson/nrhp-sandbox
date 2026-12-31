#!/usr/bin/env python3
"""Greystone Castle (02000875), 970 Joaquin Miller Dr., Reno.
Evidence read/viewed: 1930 Greystone Castle, 1,220sqft, cross gable single dominant front gable, medium pitch flared eaves no overhang, wood shake, rough-cut stone walls, lapped boards gable ends except stone front, tapering stone chimney east wall, large multi-pane Gothic front window, metal casements. Photo1 stone cottage big arched window left.
MATCH: Top d8f41a61 score32.4 dist7.6m area113m2 assumptive <=25m; area matches 1,220sqft=113m2 exactly.
Frame: u at 5deg from east, u -6.5..6.5m, v -5.5..5.5m, front +v unless body notes otherwise.
Anchor = footprint ring vertex-mean (-119.82067480666666, 39.513024019999996), never the NRHP point.
No arguments; writes candidate.gltf beside itself. No generator, no photo textures.
Stage-5 fix round applied against independent judge HELD verdict (stage-3 mean 3.40); pending independent re-judge. Fix agent ce97b4f7-250e-442e-b7aa-ee16cf143927.
"""
import math, sys
from pathlib import Path
REF="02000875"; NAME='Greystone Castle'; GERS="d8f41a61-d014-4f1d-8c2f-8dfa33b2d5a6"
ANG=5; EAVE=3.3; TOTAL=6.6
U0,U1,V0,V1=-6.5,6.5,-5.5,5.5
WALL=[0.56, 0.48, 0.39, 1]; ROOF=[0.4, 0.32, 0.24, 1]; ACCENT=[0.66, 0.57, 0.46, 1]; TEXTURE="stone"
ANCHOR=(-119.82067480666666,39.513024019999996)
FOOTPRINTS=[
 {'gersId': 'd8f41a61-d014-4f1d-8c2f-8dfa33b2d5a6', 'version': 3, 'outline': [[-119.8206593, 39.5130368], [-119.8206811, 39.5130366], [-119.8206813, 39.513068], [-119.820724, 39.5130678], [-119.8207238, 39.5130361], [-119.8207137, 39.5130086], [-119.8207254, 39.5130086], [-119.8207253, 39.5129971], [-119.8207161, 39.5129971], [-119.8207159, 39.512967], [-119.8205735, 39.5129677], [-119.8205741, 39.5130383], [-119.8206246, 39.513038], [-119.8206246, 39.5130464], [-119.8206594, 39.5130462], [-119.8206593, 39.5130368]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000001000000021aa95ae85f45dc07fd29a30abc14340803c050a86f45dc05553ed2eabc1434015fcdb0a86f45dc0e34f5436acc14340b5c2f4bd86f45dc0bad0a634acc1434020031ebd86f45dc06d95bb2aabc143404438c19286f45dc08bc80b44aac14340c7ffd3c386f45dc08bc80b44aac14340fd9f68c386f45dc0afb893e3a9c143403e33d29c86f45dc0afb893e3a9c14340a973fb9b86f45dc0b07614e7a8c14340b69db64684f45dc0c1b3f3eca8c1434075dc3a4984f45dc0370c303dabc14340c2d20a1d85f45dc079cdab3aabc14340c2d20a1d85f45dc04faa2281abc14340eb0901af85f45dc0252b757fabc1434021aa95ae85f45dc07fd29a30abc14340",*ANCHOR)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.roof_gable(U0,U1,V0,V1,EAVE,TOTAL,axis='u',over=.18,gable='trim')  # lapped-board ends
    s.walls(-6.8,-2.2,V1-2.0,V1+2.4,0,3.8)  # dominant front gable bay
    s.roof_gable(-6.8,-2.2,V1-2.0,V1+2.4,3.8,7.0,axis='v',over=.15)
    s.win(((-6.8,V1+2.4),(-2.2,V1+2.4)),.5,2.5,.8,3.5,'gothic')
    s.roof_shed_v(U0,U1,V1-1.15,V1+.4,EAVE+.8,EAVE-.12,over=.05)  # flared eaves
    s.roof_shed_v(U0,U1,V0-.4,V0+1.15,EAVE-.12,EAVE+.8,over=.05)
    s.roof_shed_v(-6.8,-2.2,V1+1.25,V1+2.75,4.55,3.68,over=.05)
    for u in (.4,1.25,3.4,4.25,5.9): s.win(F,(u-U0)/(U1-U0),.62,1.0,2.6)
    s.win(F,.38,1.1,.1,2.5,'door')
    for u in (-5.2,-4.35,-1.2,-.35,2.8,3.65): s.win(Bk,(U1-u)/(U1-U0),.62,1.0,2.6)
    for seg in (Lf,Rt):
        s.win(seg,.36,.62,1.0,2.6); s.win(seg,.64,.62,1.0,2.6)
    for h,w in ((3.95,8.6),(4.75,6.4),(5.55,4.2)):
        s.box(U0-.07,U0+.07,-w/2,w/2,h,h+.09,mat='roof'); s.box(U1-.07,U1+.07,-w/2,w/2,h,h+.09,mat='roof')
    s.box(U1+.05,U1+1.0,-1.35,.35,0,3.4,mat='accent')
    s.box(U1+.18,U1+.92,-1.15,.15,3.4,5.8,mat='accent'); s.box(U1+.3,U1+.82,-.95,-.05,5.8,7.45,mat='accent')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,
 "Eave 3.3m/total 6.6m from nomination form, photo proportion and Overture height 6.078555107116699.",
 photo_credit="NRHP nomination Photos PDF / substitute source in README")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",
          extras={"held":True,"heldReason":"stage-5 fix applied; pending independent re-judge (stage-3 HELD mean 3.40)"}))
if __name__=="__main__":
    main()
