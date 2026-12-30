#!/usr/bin/env python3
"""Barnard, W.E., House (02000874), 950 Joaquin Miller Dr., Reno.
Evidence read/viewed: 1930 Tudor/Cotswold cottage, 1,118sqft cross plan, multi-colour rough-cut stone walls, large stone beehive chimney NE front corner, high-pitched gabled entry Tudor arch SW corner, central cross gable + rear kitchen gable, no eave overhang, composition shingle, metal multi-light casements. Photo1 stone cottage, beehive chimney left, arched entry gable right.
MATCH: Top 17630729 score31.3 dist8.7m area256m2 assumptive <=25m; footprint includes garage/merged mass, 104m2 house modelled inside, flagged.
Frame: u at 7deg from east, u -7..7m, v -5.5..5.5m, front +v unless body notes otherwise.
Anchor = footprint ring vertex-mean (-119.820413555, 39.512967950000004), never the NRHP point.
No arguments; writes candidate.gltf beside itself. No generator, no photo textures.
Stage-5 fix round applied against independent judge HELD verdict (stage-3 mean 3.20); pending independent re-judge. Fix agent ce97b4f7-250e-442e-b7aa-ee16cf143927.
"""
import math, sys
from pathlib import Path
REF="02000874"; NAME='Barnard, W.E., House'; GERS="17630729-cb07-4ff1-ae02-757e79d3776f"
ANG=7; EAVE=3.2; TOTAL=6.4
U0,U1,V0,V1=-5.6,5.6,-4.4,4.4
WALL=[0.55, 0.47, 0.38, 1]; ROOF=[0.32, 0.28, 0.24, 1]; ACCENT=[0.62, 0.54, 0.44, 1]; TEXTURE="stone"
ANCHOR=(-119.820413555,39.512967950000004)
FOOTPRINTS=[
 {'gersId': '17630729-cb07-4ff1-ae02-757e79d3776f', 'version': 3, 'outline': [[-119.8203308, 39.5129827], [-119.8202718, 39.5130297], [-119.8203235, 39.5130661], [-119.820392, 39.5130073], [-119.8204024, 39.5130159], [-119.8204363, 39.5129874], [-119.8204848, 39.5129867], [-119.8204857, 39.5130189], [-119.8205437, 39.513018], [-119.8205425, 39.5129709], [-119.8205537, 39.5129707], [-119.8205522, 39.5129096], [-119.8204659, 39.5129109], [-119.8204655, 39.5128985], [-119.820399, 39.5128995], [-119.82036, 39.5129265], [-119.8203325, 39.5129028], [-119.8202929, 39.512932], [-119.8203177, 39.5129513], [-119.8203182, 39.5129736], [-119.8203308, 39.5129827]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000015000000b279c14c80f45dc0f7f4c76aa9c1434030b54a557ff45dc037b00bf5aac14340fa28232e80f45dc0d8176426acc143409a79724d81f45dc0fc0d2439aac14340d663117981f45dc0fc694881aac14340e13c410782f45dc04a213592a9c143405eb7add282f45dc038e4558ca9c143407c1574d682f45dc06ddd729aaac14340161cb9c983f45dc03221e692aac14340999eb0c483f45dc05ca6cb07a9c143402887aaf383f45dc032271e06a9c143404bea5fed83f45dc0f8e69205a7c14340edfe678382f45dc087a17a10a7c14340c37fba8182f45dc06fd575a8a6c14340f3aace6a81f45dc04051d9b0a6c1434094bc3ac780f45dc039605793a7c1434024d6e25380f45dc06f0388cca6c1434006a9caad7ff45dc033897ac1a7c143401e75cf1580f45dc068f86063a8c143401254e81780f45dc00fdb711ea9c14340b279c14c80f45dc0f7f4c76aa9c14340",*ANCHOR)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.roof_gable(U0,U1,V0,V1,EAVE,TOTAL,axis='u',over=.15)
    s.walls(-2.2,2.2,V0-1.5,V1+1.5,0,EAVE-.2,sides='NESW')
    s.roof_gable(-2.2,2.2,V0-1.5,V1+1.5,EAVE-.2,TOTAL-.8,axis='v',over=.15)
    s.walls(3.1,5.9,V1-.8,V1+2.0,0,3.9)  # high front entry gable, inside cottage plan
    s.roof_gable(3.1,5.9,V1-.8,V1+2.0,3.9,6.7,axis='v',over=.12)
    s.win(((3.1,V1+2.0),(5.9,V1+2.0)),.5,1.25,.1,2.7,'arch')
    for u in (-4.7,-3.85,-1.6,-.75,1.4): s.win(F,(u-U0)/(U1-U0),.62,1.0,2.6)
    for u in (-4.2,-3.35,0,.85,3.9): s.win(Bk,(U1-u)/(U1-U0),.62,1.0,2.6)
    for seg in (Lf,Rt):
        s.win(seg,.38,.62,1.0,2.6); s.win(seg,.62,.62,1.0,2.6)
    s.cyl(-5.25,V1+.05,.82,0,1.9,mat='accent',seg=12); s.cyl(-5.25,V1+.05,.68,1.9,3.6,mat='accent',seg=12)
    s.cyl(-5.25,V1+.05,.54,3.6,5.15,mat='accent',seg=12); s.cone(-5.25,V1+.05,.58,5.15,5.9,mat='roof',seg=12)
    s.chimney(3.5,-3,4.2,6.9,.65,mat='accent')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,
 "Eave 3.2m/total 6.4m from nomination form, photo proportion and Overture height 5.524906635284424.",
 photo_credit="NRHP nomination Photos PDF / substitute source in README")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",
          extras={"held":True,"heldReason":"stage-5 fix applied; pending independent re-judge (stage-3 HELD mean 3.20)"}))
if __name__=="__main__":
    main()
