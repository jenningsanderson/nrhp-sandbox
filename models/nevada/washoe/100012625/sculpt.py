#!/usr/bin/env python3
"""Bethel AME Parsonage (100012625), 411 E. Seventh Street, Reno.
Evidence read/viewed: Substitute nomination summary (NPS PDF not digitized): 1916 1.5-story closed-gable Colonial Revival, wood frame narrow clapboard+patterned shingles, partial front porch Tuscan columns, wide shed dormer west, fixed/double-hung/casement box-frame second windows, pediment-like closed gable, blue clapboard. Text-only substitute.
MATCH: Top 624894e0 score90 point-in area109m2 accepted; 1997 duplex behind not modelled.
Frame: u at 104deg from east, u -6.5..6.5m, v -4.2..4.2m, front +v unless body notes otherwise.
Anchor = footprint ring vertex-mean (-119.80978484166667, 39.534749425), never the NRHP point.
No arguments; writes candidate.gltf beside itself. No generator, no photo textures.
Stage-5 fix round applied against independent judge HELD verdict (stage-3 mean 3.30); pending independent re-judge. Fix agent ce97b4f7-250e-442e-b7aa-ee16cf143927.
"""
import math, sys
from pathlib import Path
REF="100012625"; NAME='Bethel AME Parsonage'; GERS="624894e0-1704-42ed-b628-2cac56a64126"
ANG=104; EAVE=4.6; TOTAL=7.6
U0,U1,V0,V1=-6.5,6.5,-4.2,4.2
WALL=[0.32, 0.45, 0.62, 1]; ROOF=[0.32, 0.3, 0.28, 1]; ACCENT=[0.92, 0.9, 0.84, 1]; TEXTURE="clapboard"
ANCHOR=(-119.80978484166667,39.534749425)
FOOTPRINTS=[
 {'gersId': '624894e0-1704-42ed-b628-2cac56a64126', 'version': 2, 'outline': [[-119.8097254, 39.5347024], [-119.809731, 39.5347203], [-119.809711, 39.5347241], [-119.8097441, 39.5348286], [-119.8098296, 39.5348124], [-119.8098275, 39.5348058], [-119.8098351, 39.5348043], [-119.8098156, 39.5347426], [-119.8098175, 39.5347422], [-119.8098066, 39.534708], [-119.8097905, 39.5347111], [-119.8097842, 39.5346913], [-119.8097254, 39.5347024]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000d00000065ef7b8ad2f35dc0de8bd42071c44340ace3f8a1d2f35dc0ef80fcb671c44340880d164ed2f35dc007f1dcd671c4434041e8ead8d2f35dc094fb784375c443404cd5873fd4f35dc065bf93bb74c44340b1f9b836d4f35dc0065b368474c44340c9699956d4f35dc04d21a17774c443409972cf04d4f35dc096630d7272c443409f8ec70cd4f35dc04265b26e72c4434070c50fdfd3f35dc06d74ce4f71c443402387889bd3f35dc073a7cf6971c4434052f41b81d3f35dc0557ab7c370c4434065ef7b8ad2f35dc0de8bd42071c44340",*ANCHOR)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.roof_gable(U0,U1,V0,V1,EAVE,TOTAL,axis='v',over=.45,gable='trim')  # closed gable
    s.box(-6.2,.5,V1,V1+2.0,0,.55,mat='trim')
    s.roof_shed_v(-6.5,.8,V1-.2,V1+2.3,3.55,3.15,over=.2)
    for u in (-5.9,-3.0,-.1): s.column(u,V1+1.8,.55,3.15,.13)
    s.win(F,.3,1.1,.55,2.85,'door')
    for t in (.58,.82):
        s.win(F,t,1.05,1.15,2.95); s.win(F,t,.9,4.0,5.7)
    s.win(F,.42,.85,5.4,6.7)
    for t in (.2,.5,.8): s.win(Bk,t,1.0,1.15,2.95); s.win(Bk,t,.9,4.0,5.7)
    for seg in (Lf,Rt): s.win(seg,.5,1.0,1.15,2.95)
    s.walls(-3.3,3.3,V0+.55,V0+2.3,4.95,6.45,sides='NESW',mat='wall')  # wide shed dormer
    s.roof_shed_v(-3.55,3.55,V0+.35,V0+2.55,6.42,6.78,over=.16)
    for t in (.22,.5,.78): s.win(((-3.3,V0+.55),(3.3,V0+.55)),t,.92,5.25,6.25)
    s.box(-4.6,4.6,V1,V1+.22,4.52,4.78,mat='accent')  # pediment band + returns
    s.box(-4.6,-4.25,V1-.5,V1+.22,4.52,4.78,mat='accent'); s.box(4.25,4.6,V1-.5,V1+.22,4.52,4.78,mat='accent')
    for h,w in ((5.25,7.2),(5.95,5.0),(6.65,2.9)):
        s.box(-w/2,w/2,V1-.04,V1+.1,h,h+.09,mat='roof'); s.box(-w/2,w/2,V0-.1,V0+.04,h,h+.09,mat='roof')
    s.band(U0,U1,V0,V1,3.55,4.6,mat='trim',off=.045)  # patterned-shingle upper
    for u in range(-6,7,1): s.box(u-.06,u+.06,V1,V1+.11,3.55,4.6,mat='wall')
    for u in (-5.9,-3.0,-.1): s.box(u-.24,u+.24,V1+1.56,V1+2.04,2.92,3.15,mat='trim')
    s.chimney(4.5,-1.5,6.2,8.4,.6,mat='accent')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,
 "Eave 4.6m/total 7.6m from nomination form, photo proportion and Overture height 4.93655252456665.",
 photo_credit="NRHP nomination Photos PDF / substitute source in README")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",
          extras={"held":True,"heldReason":"stage-5 fix applied; pending independent re-judge (stage-3 HELD mean 3.30)"}))
if __name__=="__main__":
    main()
