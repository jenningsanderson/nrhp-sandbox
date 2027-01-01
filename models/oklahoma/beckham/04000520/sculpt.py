#!/usr/bin/env python3
"""West Winds Motel (04000520), 623 Roger Miller, Erick.
Evidence read/viewed: 1948 Mission Revival West Winds Motel, white stucco, red tile-shaped metal mansard parapet with low stepped flat peaks above each unit and red vertical diamond at peak centre, flat decorative stone wainscoting below windows rising around garage bays. North building: four motel units separated by four open garage bays, gently arched garage entrances, no south doorways (access via garages), two double-hung windows with shutters/awnings centred in each unit. East building (4 units, canopy) and neon bronco sign not modelled. Photos 1-3 viewed.
MATCH: north building candidate score 29.2, dist 10.8m, area 318.8m2, 38.8x8.2m E-W rectangle north of courtyard; nearer fragments/east building rejected for this model as east wing/canopy pieces; nearest <=25m on Roger Miller/Route 66 frontage, assumptive, identity_held, complex flagged.
Frame: u at -1.19deg from east, u -19.39..19.39m, v -4.11..4.12m about footprint ring vertex-mean anchor; never NRHP point.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="04000520"; NAME="West Winds Motel"; GERS="3fe23086-4696-4f9b-bb7e-e0e7c4166405"
ANG=-1.19; EAVE=3.4; TOTAL=4.65; U0=-19.39; U1=19.39; V0=-4.11; V1=4.12; W=U1-U0; D=V1-V0
WALL=[0.94, 0.92, 0.88, 1]; ROOF=[0.62, 0.24, 0.18, 1]; ACCENT=[0.45, 0.38, 0.32, 1]; TEXTURE="stucco"
ANCHOR=(-99.873652,35.21540322)
FOOTPRINTS=[
 {'gersId': '3fe23086-4696-4f9b-bb7e-e0e7c4166405', 'version': 2, 'outline': [[-99.8738661, 35.2153697], [-99.8734398, 35.2153624], [-99.8734379, 35.2154368], [-99.8738642, 35.215444], [-99.8738661, 35.2153697]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000005125146cedf758c05006fd3b919b414096010c70e6f758c0df64c0fe909b414090e51368e6f758c06d2ddd6e939b41404b091c64edf758c0490f43ab939b41405125146cedf758c05006fd3b919b4140",-99.873652,35.21540322)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.box(U0,U1,V0,V1,EAVE-0.15,EAVE,mat='roof')
    # Stage 2: openings/features
    for i in range(4):
        cu=U0+(i+0.5)*(U1-U0)/4
        seg=((cu-4.6,V0),(cu+4.6,V0))
        s.win(seg,0.30,1.05,1.05,2.55); s.win(seg,0.52,1.05,1.05,2.55)
        s.win(seg,0.82,3.1,0.05,2.85,'arch')
    for t in (0.15,0.38,0.62,0.85): s.win(F,t,1.0,1.05,2.55)
    # Stage 3: materials/refinement
    s.band(U0,U1,V0,V1,0,0.95,mat='accent',off=0.07)
    s.box(U0-0.15,U1+0.15,V0-0.55,V0+0.35,3.35,4.15,mat='roof')
    for i in range(4):
        cu=U0+(i+0.5)*(U1-U0)/4
        s.box(cu-2.5,cu+2.5,V0-0.62,V0+0.30,4.12,4.62,mat='wall')
        s.box(cu-0.32,cu+0.32,V0-0.72,V0-0.60,3.95,4.55,mat='roof')
        s.box(cu-3.6,cu-1.4,V0-0.85,V0-0.05,2.72,2.86,mat='roof')
# Stage 5 fix: red tile mansard reads as full red roof; neon bronco sign absent (east building not in footprint, identity_held)
    s.box(U0+0.3,U1-0.3,V0+0.5,V1-0.2,EAVE+0.02,EAVE+0.3,mat='wall')
    s.box(U0-0.2,U1+0.2,V0-0.75,V0+0.1,3.3,4.35,mat='roof')
    for i in range(4):
        cu=U0+(i+0.5)*(U1-U0)/4; s.box(cu-2.7,cu+2.7,V0-0.82,V0-0.68,4.3,4.85,mat='wall')
    s.column(U1-1.2,V0-2.6,0,6.4,0.14,mat='accent')
    s.box(U1-3.6,U1+1.2,V0-2.85,V0-2.35,4.6,6.5,mat='accent')
    s.box(U1-3.2,U1+0.8,V0-2.92,V0-2.84,4.95,6.15,mat='roof')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.4m/total 4.65m from nomination dimensions/storeys + photo proportion; Overture height not used as truth.",photo_credit="NRHP nomination Text/Photos PDF (cache-ok4-0)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
