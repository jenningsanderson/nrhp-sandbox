#!/usr/bin/env python3
"""Texarkana, Arkansas, Municipal Building (03001456), Walnut and third Sts., Texarkana.
Evidence: 1927-30 Collegiate Gothic/Art Deco municipal building, gray stone, metal mansard roof (replacing tile), three parts: fire station wing (3 roll-up bays, medallions), central auditorium (fanlight entries, French doors with iron balconies A.M.A., casements, CIVIC DUTY/JUSTICE/PROSPERITY panels, stained glass top floor), city hall wing; SW city-hall facade seven bays central entrance; NE fire side eight bays. Section 7 read.
MATCH: Chosen candidate 1 'Texarkana Arkansas City Hall' score 54.3 dist 4.2m area 1057m2; rejected top candidate fire-station-only 384m2 rectangle as partial wing of same complex (overlaps chosen footprint). Identity confidence high for complex, footprint merged/complex flagged.
Frame: u width 28.3m at 30deg, v depth 42.8m, front facade at +v (U0..U1 x V0..V1 extents from footprint outline in metres, offset from vertex-mean anchor).
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="03001456"; NAME="Texarkana, Arkansas, Municipal Building"; GERS="4039d017-dd73-4adc-870f-6f176e1feca0"
ANG=30; EAVE=9.0; TOTAL=14.0; W=28.3; D=42.8
U0=-14.5; U1=13.8; V0=-22.5; V1=20.3
WALL=[0.62, 0.6, 0.57, 1]; ROOF=[0.3, 0.33, 0.35, 1]; ACCENT=[0.25, 0.27, 0.3, 1]; TEXTURE="ashlar"
ANCHOR=(-94.03987387,33.42370959)
FOOTPRINTS=[
 {'gersId': '4039d017-dd73-4adc-870f-6f176e1feca0', 'version': 3, 'outline': [[-94.0399758, 33.4238014], [-94.0400788, 33.4237538], [-94.0399137, 33.4235049], [-94.0398051, 33.4235551], [-94.0397834, 33.4235224], [-94.0396299, 33.4235933], [-94.0398146, 33.4238719], [-94.0398522, 33.4239285], [-94.0400113, 33.423855], [-94.0399758, 33.4238014]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000a0000006968a8f68e8257c0e07fd01f3fb64040d4d0aba6908257c0224784903db64040640a31f28d8257c00e99976835b64040b2adb02a8c8257c0ea46b30d37b640401e7baccf8b8257c0cd8f64fb35b64040661cd94b898257c00127254e38b64040d03989528c8257c0c118366f41b640401deb3df08c8257c0d2ab014a43b640401c3e8e8b8f8257c0809f71e140b640406968a8f68e8257c0e07fd01f3fb64040",-94.03987387,33.42370959)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); B=((U1,V0),(U0,V0)); L=((U0,V0),(U0,V1)); R=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)

    s.walls(U0,-5,V0,V1,0,8.0); s.walls(5,U1,V0,V1,0,8.0)
    s.walls(-5,5,V0,V1,0,12.0)
    s.roof_hip(U0,-5,V0,V1,8.0,10.2,4.0,over=0.3)
    s.roof_hip(5,U1,V0,V1,8.0,10.2,4.0,over=0.3)
    s.roof_hip(-5,5,V0,V1,12.0,14.0,4.5,over=0.3)
# STAGE2
    for u in (-12,-9.5,-7):
        t=(u-U0)/(U1-U0); s.win(F,t,2.0,0.2,3.6,'door'); s.win(F,t,1.6,4.6,7.2)
    for u in (7,9.5,12):
        t=(u-U0)/(U1-U0); s.win(F,t,1.6,1.0,3.4); s.win(F,t,1.6,4.4,7.4)
    s.win(F,0.5,2.4,0.2,3.8,'arch')
    for t in (0.40,0.60): s.win(F,t,1.6,0.4,3.6,'arch')
    for t in (0.40,0.5,0.60):
        s.win(F,t,1.7,4.4,7.6,'arch'); s.win(F,t,1.5,8.4,10.6); s.win(F,t,1.5,11.0,12.4)
    for t in (0.12,0.26,0.40,0.54,0.68,0.82):
        s.win(L,t,1.5,1.0,3.4); s.win(L,t,1.5,4.4,7.4)
        s.win(R,t,1.3,1.2,3.4); s.win(R,t,1.3,4.6,7.2)
    s.win(L,0.47,2.0,0.2,3.8,'arch')
    for t in (0.25,0.5,0.75): s.win(B,t,1.4,1.2,3.6); s.win(B,t,1.4,4.6,7.2)
# STAGE3
    s.band(U0,U1,V0,V1,7.7,8.05,mat='trim',off=0.12)
    s.band(-5,5,V0,V1,11.7,12.05,mat='trim',off=0.12)
    for u in (-2.8,0,2.8):
        s.box(u-1.0,u+1.0,V1,V1+0.7,4.2,4.4,mat='accent')
        s.rail(((u-1.0,V1+0.65),(u+1.0,V1+0.65)),4.4,5.3,n=7)
    for u in (-11,-8,8,11): s.win(F,(u-U0)/(U1-U0),0.7,3.9,4.5,'disc')
    s.box(-4,4,V1,V1+0.18,10.7,11.2,mat='trim')  # inscription panels, lettering not modelled
    s.steps(F,0.5,w=4,top=0.5,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 9.0m/total 14.0m from nomination form, storey count and photo proportion; Overture height 10.62m.",photo_credit="NRHP nomination Text PDF photo sheets / Section 7")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
