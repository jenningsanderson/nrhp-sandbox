#!/usr/bin/env python3
"""Science Hall (83002141), Northwestern Oklahoma State University, Alva.
Evidence: Section 7 read; Photos PDF viewed (south and SW views). 1906-07 three-storey red-brick Science Hall (now Fine Arts/Ryerson Hall) 72x146ft, Jacobean Revival, tower either side of main entrance, crenellation along roofline, rectangular windows in bands with continuous white-stone sills/labels, white stone stringcourses and corner quoins, recessed pointed-arch main entrance in white stone, doors at each end. Named Science Hall Building candidate 52.8m away rejected: that is the newer science building; Ryerson Hall footprint is this building renamed 2019.
MATCH: score 104.6 point-in-footprint area 789m2 name Ryerson Hall (=Science Hall renamed), margin 86.4; outline 42.8x20.5m vs documented 44.5x21.9m excellent. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 0deg, u -21.4..21.5m, v -4.0..14.2m (F=+v face, Bk=-v, Lf=-u, Rt=+u).
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="83002141"; NAME='Science Hall'; GERS="f2fa6973-fa2d-42c0-a139-883815e2d0c2"
ANG=0; EAVE=11.0; TOTAL=12.4
U0=-21.4; U1=21.5; V0=-4.0; V1=14.2
WALL=[0.45, 0.23, 0.17, 1]; ROOF=[0.34, 0.32, 0.31, 1]; ACCENT=[0.15, 0.19, 0.24, 1]; TEXTURE="brick"
ANCHOR=(-98.66853509,36.79665816)
FOOTPRINTS=[{'gersId': 'f2fa6973-fa2d-42c0-a139-883815e2d0c2', 'version': 1, 'outline': [[-98.6682944, 36.7967818], [-98.6687726, 36.7967864], [-98.668775, 36.796622], [-98.6686158, 36.7966205], [-98.6686044, 36.7966022], [-98.6684611, 36.7966008], [-98.6684607, 36.7966266], [-98.6682967, 36.796625], [-98.6682944, 36.7967818]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000090000006506e055c5aa58c025862ef2fc6542407f5d972bcdaa58c0e4f2c418fd6542407958a835cdaa58c016a3aeb5f7654240b0a5ec99caaa58c05e6919a9f76542408dfd1b6acaaa58c0f975960ff76542407cc91011c8aa58c0d5fbd703f7654240524a630fc8aa58c0d50f45dcf765424095a1855fc5aa58c08716d9cef76542406506e055c5aa58c025862ef2fc654240",-98.66853509,36.79665816)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V1),(U0,V0)); Rt=((U1,V0),(U1,V1))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.box(U0,U1,V0,V1,EAVE,EAVE+0.25,mat='roof')  # flat roof
    s.walls(-5.2,-2.6,12.2,15.4,0,13.6); s.walls(2.6,5.2,12.2,15.4,0,13.6)  # entrance towers
    s.box(-5.5,-2.3,12.0,15.7,13.6,14.3,mat='wall'); s.box(2.3,5.5,12.0,15.7,13.6,14.3,mat='wall')  # tower crenellation caps
    # Stage 2: openings/features
    # Stage 5 fix: window bands all elevations, tower windows, quoins, crenellation all round
    for z in (1.25,4.65,8.05):
        for i in range(11):
            t=(i+0.5)/11
            if not (0.4<t<0.6): s.win(F,t,1.15,z,z+2.15)
            s.win(Bk,t,1.15,z,z+2.15)
        for t in (0.18,0.38,0.62,0.82):
            s.win(Lf,t,1.15,z,z+2.15); s.win(Rt,t,1.15,z,z+2.15)
    for seg in (((-5.2,15.4),(-2.6,15.4)),((2.6,15.4),(5.2,15.4))):
        for z in (4.9,8.3,11.4): s.win(seg,0.5,1.05,z,z+1.9,'arch')  # entrance-tower windows
    for u,v in ((U0,V0),(U0,V1),(U1,V0),(U1,V1)):
        for z in range(0,11,2): s.box(u-0.42,u+0.42,v-0.42,v+0.42,z,z+0.85,mat='trim')  # quoins
    for u in range(-21,22,3): s.box(u-0.55,u+0.55,V0-0.22,V0,11.0,11.9,mat='wall')
    for v in range(-3,14,3):
        s.box(U0-0.22,U0,v-0.55,v+0.55,11.0,11.9,mat='wall')
        s.box(U1,U1+0.22,v-0.55,v+0.55,11.0,11.9,mat='wall')
    s.win(Lf,0.5,1.45,0.15,3.5,'door'); s.win(Rt,0.5,1.45,0.15,3.5,'door')  # end doors
    # Stage 3: materials/refinement
    for z in (3.9,7.3,10.7): s.band(U0,U1,V0,V1,z,z+0.35,mat='trim',off=0.09)  # stringcourses
    for u in range(-21,22,3): s.box(u-0.55,u+0.55,V1,V1+0.22,11.0,11.9,mat='wall')  # crenellation N
    s.win(F,0.5,2.2,0.2,4.4,'gothic')  # recessed pointed-arch entry
    s.steps(F,0.5,w=3.4,top=0.6,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 11.0m/total 12.4m from nomination form + photo proportion.",photo_credit="NRHP nomination Text/Photos PDF (cache-ok4-3)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
