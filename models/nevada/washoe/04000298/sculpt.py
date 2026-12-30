#!/usr/bin/env python3
"""Wadsworth Union Church (04000298), Jct. of Lincoln Hwy and Railroad Ave., Wadsworth.
Evidence read/viewed: 1888 Gothic Revival church 1,120sqft, front-gabled clapboard, composition roof, three Gothic windows north+south, tiny front vestibule west with belfry+steeple, double doors Gothic tracery window above, amber glass. Photo1 white church tall steeple front.
MATCH: Top c9bb253f score30.5 dist9.5m area547m2 ML merged/oversize vs 104m2 church; church modelled inside footprint, footprint-fit flagged.
Frame: u at 90deg from east, u -6.5..6.5m, v -4.2..4.2m, front +v unless body notes otherwise.
Anchor = footprint ring vertex-mean (-119.28462950000001, 39.635067125), never the NRHP point.
No arguments; writes candidate.gltf beside itself. No generator, no photo textures.
Stage-5 fix round applied against independent judge HELD verdict (stage-3 mean 3.00); pending independent re-judge. Fix agent ce97b4f7-250e-442e-b7aa-ee16cf143927.
"""
import math, sys
from pathlib import Path
REF="04000298"; NAME='Wadsworth Union Church'; GERS="c9bb253f-2e6b-4c9d-978a-8ee1b969ca2d"
ANG=90; EAVE=4.4; TOTAL=14.2
U0,U1,V0,V1=-5.8,5.8,-3.6,3.6
WALL=[0.93, 0.91, 0.86, 1]; ROOF=[0.3, 0.28, 0.26, 1]; ACCENT=[0.55, 0.48, 0.4, 1]; TEXTURE="clapboard"
ANCHOR=(-119.28462950000001,39.635067125)
FOOTPRINTS=[
 {'gersId': 'c9bb253f-2e6b-4c9d-978a-8ee1b969ca2d', 'version': 4, 'outline': [[-119.284699, 39.635041], [-119.284699, 39.634948], [-119.284451, 39.634948], [-119.284452, 39.635186], [-119.284704, 39.635185], [-119.284703, 39.635094], [-119.284664, 39.635094], [-119.284664, 39.635041], [-119.284699, 39.635041]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000090000000d8d278238d25dc0404f030649d143400d8d278238d25dc08f54dff945d143402194f77134d25dc08f54dff945d143400952297634d25dc043705cc64dd143409642209738d25dc073f4f8bd4dd14340ad84ee9238d25dc063f19bc24ad143404f965aef37d25dc063f19bc24ad143404f965aef37d25dc0404f030649d143400d8d278238d25dc0404f030649d14340",*ANCHOR)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.roof_gable(U0,U1,V0,V1,EAVE,TOTAL,axis='u',over=.4)
    s.walls(U1,U1+2.3,-1.45,1.45,0,3.8)  # tiny vestibule front +u
    s.roof_gable(U1,U1+2.3,-1.45,1.45,3.8,5.15,axis='u',over=.28)
    s.walls(U1+.35,U1+1.95,-.82,.82,4.9,9.0)  # slender belfry
    s.box(U1+.22,U1+2.08,-.95,.95,4.78,5.02,mat='trim'); s.box(U1+.2,U1+2.1,-.97,.97,8.82,9.08,mat='trim')
    for seg in (((U1+1.95,-.82),(U1+1.95,.82)),((U1+.35,.82),(U1+.35,-.82)),
                ((U1+.35,.82),(U1+1.95,.82)),((U1+1.95,-.82),(U1+.35,-.82))):
        s.win(seg,.5,.72,5.6,8.55,'gothic')
    s.pyramid(U1+1.15,0,1.12,1.12,9.0,14.2)  # tall spire
    s.box(U1+1.08,U1+1.22,-.06,.06,14.2,15.05,mat='trim'); s.box(U1+.82,U1+1.48,-.06,.06,14.62,14.76,mat='trim')
    for t in (.22,.5,.78):
        s.win(F,t,1.05,1.5,4.0,'gothic'); s.win(Bk,t,1.05,1.5,4.0,'gothic')
    s.win(((U1+2.3,-1.45),(U1+2.3,1.45)),.5,1.4,.1,2.8,'door')
    s.win(((U1+2.3,-1.45),(U1+2.3,1.45)),.5,1.05,2.95,4.35,'gothic')
    s.win(((U1+2.3,-1.45),(U1+2.3,1.45)),.5,.5,4.45,4.95,'disc')
    for seg in (Lf,):
        s.win(seg,.5,1.0,1.6,3.9,'gothic')
    s.steps(((U1+2.3,-1.45),(U1+2.3,1.45)),.5,w=1.9,top=.3,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,
 "Eave 4.4m/total 7.6m from nomination form, photo proportion and Overture height None.",
 photo_credit="NRHP nomination Photos PDF / substitute source in README")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",
          extras={"held":True,"heldReason":"stage-5 fix applied; pending independent re-judge (stage-3 HELD mean 3.00)"}))
if __name__=="__main__":
    main()
