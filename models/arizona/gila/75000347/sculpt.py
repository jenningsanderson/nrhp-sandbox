#!/usr/bin/env python3
"""Gila County Courthouse (75000347), Oak and Broad Sts., Globe.
Evidence: Massive coursed cut-stone courthouse approx 80x80 ft, central four-story portion flanked by three-story wings, truncated hipped roof (formerly crenellated), pilasters to ornate frieze/cornice, classical pressed-metal details, third-floor balconies in recesses. Photos viewed.
MATCH: Score 36.3 dist 3.7m area 731.8m2, now Cobre Valley Center for the Arts (former courthouse); margin 15.0. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 32.7m at 22.1deg, v depth 24.7m, front facade at +v.
Stage-5 fix applied (see README). No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="75000347"; NAME="Gila County Courthouse"; GERS="0f00162d-54d3-49e3-8062-4446eb5fba64"
ANG=22.1; EAVE=11.4; TOTAL=15.25; W=32.7; D=24.7
WALL=[0.68, 0.6, 0.5, 1]; ROOF=[0.45, 0.42, 0.4, 1]; ACCENT=[0.3, 0.26, 0.2, 1]; TEXTURE="stone"
ANCHOR=(-110.7870103,33.39623822)
FOOTPRINTS=[{'gersId':'0f00162d-54d3-49e3-8062-4446eb5fba64','version':2,'outline':[[-110.7870362, 33.3961692], [-110.7870105, 33.3961167], [-110.7867458, 33.396207], [-110.7868471, 33.3964139], [-110.7871118, 33.3963236], [-110.7870873, 33.3962736], [-110.7871474, 33.3962531], [-110.7870963, 33.3961487], [-110.7870362, 33.3961692]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000900000029f114cd5eb25bc05cd71eacb5b24040f3c649615eb25bc021f3b7f3b3b24040fc500e0b5ab25bc01fb935e9b6b24040f55cf0b35bb25bc00417d0b0bdb24040edd22b0a60b25bc0065152bbbab24040342669a35fb25bc05422e417b9b2404069087d9f60b25bc025b8ec6bb8b240405ed328c95fb25bc02c6d2700b5b2404029f114cd5eb25bc05cd71eacb5b24040",-110.7870103,33.39623822)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage-5 fix: 4-storey centre + 3-storey wings, ~24.4 m square documented plan
    for u0,u1 in ((-12.2,-6),(6,12.2)):
        s.walls(u0,u1,-11,11,0,11.4)
        s.roof_hip(u0,u1,-11,11,11.4,13.2,inset=3.2,over=0.35)
        s.band(u0,u1,-11,11,10.75,11.4,mat='trim',off=0.1)  # frieze/cornice
    s.walls(-6,6,-11.6,11.6,0,14.2)  # central four-storey portion, slight projection
    s.roof_hip(-6,6,-11.6,11.6,14.2,TOTAL,inset=4.6,over=0.3)  # truncated hip
    s.box(-2.2,2.2,-3,3,TOTAL-0.05,TOTAL+0.25,mat='roof')      # flat truncation
    s.band(-6,6,-11.6,11.6,13.55,14.2,mat='trim',off=0.1)
    for u in range(-11,12,2):  # parapet blocks recalling crenellation, front only
        if abs(u)>6:
            s.box(u-0.45,u+0.45,10.85,11.15,11.4,11.95,mat='wall')
    F=((-12.2,11),(12.2,11)); Fc=((-6,11.6),(6,11.6))
    for u in (-12.2,-9.1,-6,6,9.1,12.2):  # pilasters
        s.box(u-0.3,u+0.3,10.9,11.22,0,11.4,mat='trim')
    for u in (-6,-3,0,3,6):
        s.box(u-0.3,u+0.3,11.5,11.82,0,14.2,mat='trim')
    s.win(Fc,0.5,2.2,0.12,3.4,'door')
    for fl,(h0,h1) in enumerate(((0.95,3.3),(4.4,6.9),(7.9,10.5))):
        for t in (0.1,0.23,0.77,0.9):
            s.win(F,t,1.15,h0,h1,'rect')
        for t in (0.2,0.8):
            s.win(Fc,t,1.15,h0,h1,'rect')
    for t in (0.2,0.5,0.8):  # fourth floor, centre only
        s.win(Fc,t,1.15,11.3,13.3,'rect')
    for cu in (-9.1,0,9.1):  # recessed third-floor balconies
        v=11.6 if cu==0 else 11.0
        s.box(cu-1.5,cu+1.5,v,v+0.95,7.65,7.85,mat='trim')
        s.rail(((cu-1.5,v+0.9),(cu+1.5,v+0.9)),7.85,8.7,n=7)
        s.win(((cu-1.5,v),(cu+1.5,v)),0.5,1.1,7.85,10.5,'door')
    for seg in (((-12.2,-11),(-12.2,11)),((12.2,11),(12.2,-11))):
        for t in (0.2,0.5,0.8):
            for h0,h1 in ((0.95,3.3),(4.4,6.9),(7.9,10.5)):
                s.win(seg,t,1.1,h0,h1,'rect')
    s.steps(Fc,0.5,w=3.6,top=0.45,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 11.4m/total 15.25m after stage-5 fix; nomination description + photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
