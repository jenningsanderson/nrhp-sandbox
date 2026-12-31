#!/usr/bin/env python3
"""Anadarko Armory (94000479), 700 W. Oklahoma St., Anadarko.
Evidence read/viewed: 1935-37 WPA Anadarko Armory, one story red brick, 230ft N-S x 145ft E-W, T-plan: central barrel-roof drill hall, flat-roofed north/south wings and west garage/training wing, stepped parapets over north/south/east entries, projecting piers/pilasters with square cast-concrete caps, vertical brick panels above tall steel windows, east drill-hall vehicle door flanked by pier doors and window pairs, overhead doors in south/east/west-wing facades, flagpole over east entry, cornerstone/inscription panel. Photos 1-5 viewed.
MATCH: score 90.0 point-in-footprint; T-shaped outline 47.5x70.5m matches documented 145x230ft with narrower west wing, east block u-11.9..17.2. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 0.0deg from east, u -30.3..17.2m, v -35.5..35.0m.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="94000479"; NAME="Anadarko Armory"; GERS="4d3879f8-2734-4c20-9326-5b08823f9171"
ANG=0.0; EAVE=5.2; TOTAL=8.8; U0,U1=-30.3,17.2; V0,V1=-35.5,35.0
WALL=[0.52, 0.27, 0.21, 1]; ROOF=[0.42, 0.42, 0.44, 1]; ACCENT=[0.18, 0.2, 0.22, 1]; TEXTURE="brick"
ANCHOR=(-98.25402402,35.07317638)
FOOTPRINTS=[{'gersId': '4d3879f8-2734-4c20-9326-5b08823f9171', 'version': 4, 'outline': [[-98.2541002, 35.0734924], [-98.2540995, 35.0733475], [-98.2543569, 35.0733467], [-98.2543553, 35.0730196], [-98.2541542, 35.0730202], [-98.2541533, 35.0728556], [-98.2538357, 35.0728567], [-98.2538366, 35.0730335], [-98.2538619, 35.0730334], [-98.2538632, 35.0733088], [-98.2538353, 35.0733089], [-98.2538362, 35.0734933], [-98.2541002, 35.0734924]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000d0000000d3a7c2d439058c09540ef3268894140849b8c2a439058c026df6c7363894140c4c02962479058c080e2b66c638941401dc4735b479058c0c7fbccb4588941400749fa0f449058c04479d5b958894140e9ea330c449058c04caa115553894140aa8317d83e9058c0b2e54b5e53894140c8e1dddb3e9058c09701672959894140d48cfb453f9058c002429028598941401b6a6f4b3f9058c02741c92e6289414081046ad63e9058c0bc00a02f628941409e6230da3e9058c0d1fc7b3a688941400d3a7c2d439058c09540ef3268894140",-98.25402402,35.07317638)
T,_th=uv_transform(ANG)
N=((U0,V1),(U1,V1)); S=((U1,V0),(U0,V0)); E=((U1,V0),(U1,V1)); Wd=((U0,V1),(U0,V0))

def barrel(s,u0,u1,v0,v1,eave,top):
    # barrel vault, ridge along u, arc across v (explicit strips)
    import math as _m
    n=14
    for i in range(n):
        a=v0+(v1-v0)*i/n; b=v0+(v1-v0)*(i+1)/n
        ha=eave+(top-eave)*_m.sin(_m.pi*(a-v0)/(v1-v0))**0.7
        hb=eave+(top-eave)*_m.sin(_m.pi*(b-v0)/(v1-v0))**0.7
        s.B.roof_quad("roof",(s.T(u0,a),ha),(s.T(u1,a),ha),(s.T(u1,b),hb),(s.T(u0,b),hb))

def build():
    s=UVSculptor(PTS,T,_th)

    # Stage 1: massing - T plan: north/south flat wings, central barrel drill hall, west wing
    s.walls(-11.9,U1,18.0,V1,0,5.2)
    s.walls(-11.9,U1,V0,-18.0,0,5.2)
    s.walls(-11.9,U1,-18.0,18.0,0,5.6)
    s.walls(U0,-11.9,-17.3,18.8,0,5.0)
    s.box(-11.9,U1,18.0,V1,5.2,5.35,mat='roof')
    s.box(-11.9,U1,V0,-18.0,5.2,5.35,mat='roof')
    s.box(U0,-11.9,-17.3,18.8,5.0,5.15,mat='roof')
    barrel(s,-11.9,U1,-18.0,18.0,5.6,8.8)
    # Stage 2: openings
    NS=((U1,V1),(-11.9,V1)); SS=((-11.9,V0),(U1,V0))
    s.win(NS,0.5,1.8,0.2,3.4,'door'); s.win(SS,0.5,1.8,0.2,3.4,'door')
    for t in (0.14,0.26,0.36,0.64,0.74,0.86):
        s.win(NS,t,1.1,1.2,4.4); s.win(SS,t,1.1,1.2,4.4)
    EN=((U1,18.0),(U1,V1)); EC=((U1,-18.0),(U1,18.0)); ES=((U1,V0),(U1,-18.0))
    s.win(EC,0.5,3.6,0.1,3.9)                            # east drill hall vehicle door
    for t in (0.16,0.26,0.74,0.84):
        s.win(EC,t,1.1,1.4,4.7)
    s.win(EC,0.06,1.1,0.2,3.2,'door'); s.win(EC,0.94,1.1,0.2,3.2,'door')
    s.win(ES,0.35,3.2,0.1,3.6); s.win(ES,0.65,3.2,0.1,3.6)
    s.win(ES,0.12,1.1,1.2,4.4); s.win(ES,0.88,1.1,1.2,4.4)
    s.win(EN,0.3,3.2,0.1,3.6); s.win(EN,0.6,1.1,1.2,4.4); s.win(EN,0.85,1.1,1.2,4.4)
    WW=((U0,-17.3),(U0,18.8))
    for t in (0.12,0.24,0.36,0.64,0.76,0.88):
        s.win(WW,t,1.1,1.2,4.4)
    s.win(WW,0.5,1.1,0.2,3.0,'door')
    WWS=((U0,-17.3),(-11.9,-17.3)); WWN=((-11.9,18.8),(U0,18.8))
    for t in (0.18,0.40,0.62,0.84):
        s.win(WWS,t,3.0,0.1,3.6)                         # west wing south vehicle doors
    for t in (0.25,0.55,0.85):
        s.win(WWN,t,1.6,1.2,4.4)
    # Stage 3: stepped entry parapets, piers/caps, coping, flagpole, inscription panel
    for v0,v1 in ((V1-0.7,V1),(V0,V0+0.7)):
        s.box(0.6,4.6,v0,v1,0,6.3,mat='wall')
        s.box(1.4,3.8,v0-0.15,v1+0.15,6.3,7.0,mat='trim')
    s.box(U1-0.7,U1,-2.6,2.6,0,6.6,mat='wall')           # east entry stepped parapet
    s.box(U1-0.85,U1+0.15,-1.7,1.7,6.6,7.4,mat='trim')
    s.box(U1,U1+0.18,-1.5,1.5,4.7,6.2,mat='trim')        # inscription panel (lettering not modelled)
    for u in (-11.4,-4.0,9.0,16.7):
        s.box(u-0.5,u+0.5,V1-0.35,V1+0.05,0,5.9,mat='wall')
        s.box(u-0.65,u+0.65,V1-0.45,V1+0.05,5.9,6.25,mat='trim')
        s.box(u-0.5,u+0.5,V0-0.05,V0+0.35,0,5.9,mat='wall')
        s.box(u-0.65,u+0.65,V0-0.05,V0+0.45,5.9,6.25,mat='trim')
    for v in (-34.5,-19.0,19.0,34.5):
        s.box(U1-0.35,U1+0.05,v-0.5,v+0.5,0,6.0,mat='wall')
        s.box(U1-0.45,U1+0.05,v-0.65,v+0.65,6.0,6.35,mat='trim')
    s.band(-11.9,U1,18.0,V1,5.05,5.35,mat='trim',off=0.12)
    s.band(-11.9,U1,V0,-18.0,5.05,5.35,mat='trim',off=0.12)
    s.column(U1-0.35,0,7.4,12.6,0.05,mat='trim')         # flagpole over east entry
    s.steps(NS,0.5,w=3.0,top=0.5,n=3); s.steps(SS,0.5,w=3.0,top=0.5,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 5.2m/total 8.8m from nomination description + photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
