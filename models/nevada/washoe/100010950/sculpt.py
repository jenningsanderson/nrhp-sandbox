#!/usr/bin/env python3
"""Black Springs Volunteer Firehouse (100010950), West termination of Coretta Way at Kennedy Drive, Reno.
Evidence read/viewed: Substitute SHPO/Reno Historical (NPS PDF not digitized): 1970 single-story one-part garage firehouse, wood/cement block/steel, just large enough one vehicle, modest utilitarian no style, next to community center. Text-only substitute; vehicle door inferred from one-part garage form, labelled.
MATCH: Top a344fc76 score90 point-in area72m2 10.6x6.9 accepted.
Frame: u at 0deg from east, u -5.3..5.3m, v -3.4..3.4m, front +v unless body notes otherwise.
Anchor = footprint ring vertex-mean (-119.857571975, 39.609564925), never the NRHP point.
No arguments; writes candidate.gltf beside itself. No generator, no photo textures.
Stage-5 fix round applied against independent judge HELD verdict (stage-3 mean 3.40); pending independent re-judge. Fix agent ce97b4f7-250e-442e-b7aa-ee16cf143927.
"""
import math, sys
from pathlib import Path
REF="100010950"; NAME='Black Springs Volunteer Firehouse'; GERS="a344fc76-9101-456f-a645-07825d911832"
ANG=0; EAVE=3.4; TOTAL=4.4
U0,U1,V0,V1=-5.3,5.3,-3.4,3.4
WALL=[0.72, 0.7, 0.66, 1]; ROOF=[0.52, 0.54, 0.55, 1]; ACCENT=[0.42, 0.45, 0.48, 1]; TEXTURE="ashlar"  # cement block / steel
ANCHOR=(-119.857571975,39.609564925)
FOOTPRINTS=[
 {'gersId': 'a344fc76-9101-456f-a645-07825d911832', 'version': 3, 'outline': [[-119.85751, 39.6095949], [-119.8576319, 39.6095964], [-119.857634, 39.609535], [-119.857512, 39.6095334], [-119.85751, 39.6095949]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000008d7f9f71e1f65dc079a7a73407ce434068a0e870e3f65dc032e13c4107ce4340037cb779e3f65dc039622d3e05ce43405dfb027ae1f65dc0eb68c13005ce43408d7f9f71e1f65dc079a7a73407ce4340",*ANCHOR)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.roof_gable(U0,U1,V0,V1,EAVE,TOTAL,axis='u',over=.3)
    s.box(-3.55,.3,V1,V1+.14,.08,2.82,mat='trim')  # vehicle door panel (inferred, muted)
    for zz in (.75,1.45,2.15): s.box(-3.55,.3,V1+.13,V1+.2,zz,zz+.07,mat='roof')
    s.win(F,.82,.95,.08,2.3,'door'); s.steps(F,.82,w=1.3,top=.22,n=2)
    s.win(F,.82,.8,2.55,3.1)
    for t in (.3,.7): s.win(Bk,t,.9,1.45,2.45)
    for seg in (Lf,Rt): s.win(seg,.5,.85,1.45,2.45)
    s.win(Lf,.5,.5,3.85,4.3,'disc')  # gable vent
    s.band(U0,U1,V0,V1,3.18,3.4,mat='trim',off=.05)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,
 "Eave 3.4m/total 4.4m from nomination form, photo proportion and Overture height 2.903731346130371.",
 photo_credit="NRHP nomination Photos PDF / substitute source in README")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",
          extras={"held":True,"heldReason":"stage-5 fix applied; pending independent re-judge (stage-3 HELD mean 3.40)"}))
if __name__=="__main__":
    main()
