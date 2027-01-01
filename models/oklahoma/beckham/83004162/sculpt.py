#!/usr/bin/env python3
"""Storm House (83004162), 721 W. Broadway, Elk City.
Evidence read/viewed: 1930 two-story Spanish Colonial Revival Storm House, tan stucco, red clay tile roof, arcaded porch, decorative wood brackets/balusters, garden walls, unusual oriel window: second-floor library in protrusion resembling stern of Spanish sailing vessel with round porthole windows (interior photos), eight bedrooms, five fireplaces, Philippine mahogany main entrance wrought iron hardware, maid quarters same style now guest house. Photos PDF viewed: interior ship-dormer/fireplace only, no exterior photo - exterior text-only.
MATCH: nearest candidate 48.5m2 rejected as maid quarters/guest house; chosen score 33.7, dist 6.3m, area 264.0m2, 19.9x13.3m two-story house footprint; size convergence, identity confident, orientation of porch/oriel inferred (flagged).
Frame: u at -89.03deg from east, u -9.96..9.96m, v -6.63..6.63m about footprint ring vertex-mean anchor; never NRHP point.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="83004162"; NAME="Storm House"; GERS="bbf7141a-5f31-4194-90e2-e6b2f72cd0ae"
ANG=-89.03; EAVE=6.4; TOTAL=9.1; U0=-9.96; U1=9.96; V0=-6.63; V1=6.63; W=U1-U0; D=V1-V0
WALL=[0.74,0.62,0.44,1]; ROOF=[0.6, 0.25, 0.17, 1]; ACCENT=[0.35, 0.24, 0.16, 1]; TEXTURE="stucco"
ANCHOR=(-99.4126931,35.41099745)
FOOTPRINTS=[
 {'gersId': 'bbf7141a-5f31-4194-90e2-e6b2f72cd0ae', 'version': 4, 'outline': [[-99.4127643, 35.4109064], [-99.4126182, 35.4109084], [-99.4126219, 35.4110885], [-99.412768, 35.4110865], [-99.4127643, 35.4109064]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000355df4ba6ada58c0cadbb69498b4414000af2a5668da58c06ad37da598b441404287af6568da58c07fa1478c9eb44140763579ca6ada58c0dfa9807b9eb44140355df4ba6ada58c0cadbb69498b44140",-99.4126931,35.41099745)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(U0+1.8,U1-1.8,V0,V1,0,EAVE)
    s.roof_hip(U0+1.8,U1-1.8,V0,V1,EAVE,TOTAL,3.4,over=0.45)
    # Stage 2: openings/features
    for t in (0.22,0.5,0.78):
        s.win(F,t,1.0,1.0,2.7); s.win(F,t,1.0,4.0,5.7)
        s.win(Bk,t,1.0,1.0,2.7); s.win(Bk,t,1.0,4.0,5.7)
    s.win(Lf,0.5,1.35,0.15,2.85,'door')
    s.win(Lf,0.22,1.0,4.0,5.7); s.win(Lf,0.78,1.0,4.0,5.7)
    # Stage 3: materials/refinement
    s.box(U0-0.2,U0+1.9,V0+1.2,V1-1.2,0,3.05,mat='wall')
    for vv in (V0+2.0,(V0+V1)/2,V1-2.0):
        s.win(((U0-0.21,vv-1.35),(U0-0.21,vv+1.35)),0.5,1.85,0.35,2.75,'arch')
    s.box(U0-0.45,U0+2.0,V0+0.9,V1-0.9,3.05,3.32,mat='roof')
    s.box(U1-1.9,U1+0.55,(V0+V1)/2-2.3,(V0+V1)/2+2.3,3.15,6.35,mat='wall')
    s.win(((U1+0.56,(V0+V1)/2-2.3),(U1+0.56,(V0+V1)/2+2.3)),0.5,1.15,4.15,5.75)
    s.win(((U1+0.56,(V0+V1)/2-2.3),(U1+0.56,(V0+V1)/2+2.3)),0.5,0.72,5.78,6.28,'disc')
    s.roof_hip(U1-1.9,U1+0.55,(V0+V1)/2-2.3,(V0+V1)/2+2.3,6.35,7.65,1.15,over=0.3)
    for uu,vv in ((U0+4.5,V0+1.4),(U1-4.5,V1-1.4)): s.chimney(uu,vv,7.4,9.0,0.75,mat='wall')
# Stage 5 fix: ship-stern oriel/portholes and arcaded porch do not read; walls blank (text-only exterior)
    s.box(U1-2.1,U1+0.95,(V0+V1)/2-2.7,(V0+V1)/2+2.7,3.0,6.55,mat='wall')
    segO=((U1+0.96,(V0+V1)/2-2.7),(U1+0.96,(V0+V1)/2+2.7))
    for t in (0.22,0.5,0.78): s.win(segO,t,0.95,5.35,6.3,'disc')
    s.win(segO,0.5,1.7,3.7,5.2,'arch')
    s.roof_hip(U1-2.1,U1+0.95,(V0+V1)/2-2.7,(V0+V1)/2+2.7,6.55,7.95,1.3,over=0.35)
    for vv in (V0+2.0,(V0+V1)/2,V1-2.0):
        s.win(((U0-0.55,vv-1.6),(U0-0.55,vv+1.6)),0.5,2.3,0.3,2.95,'arch')
    for seg in (F,Bk,Rt):
        for t in (0.22,0.5,0.78): s.win(seg,t,1.25,1.0,2.85); s.win(seg,t,1.25,4.0,5.85)
    s.brackets(F,6.25,n=10); s.brackets(Bk,6.25,n=10)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.4m/total 9.1m from nomination dimensions/storeys + photo proportion; Overture height not used as truth.",photo_credit="NRHP nomination Text/Photos PDF (cache-ok4-0)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
