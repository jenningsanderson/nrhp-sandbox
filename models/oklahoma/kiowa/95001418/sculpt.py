#!/usr/bin/env python3
"""Hobart Rock Island Depot (95001418), 518 S. Main, Hobart.
Evidence read/viewed: NPS nomination Section 7 text + Photos PDF (cache-ok1-2). 1909 Prairie School depot, one story, 146 ft E-W x 26.5-34 ft N-S, brick veneer to 6 ft capped wood/copper moulding, stucco above, double-hipped brown shingle roof higher over central waiting rooms, wide overhang exposed rafter tails, short square copper-detailed towers breaking eave at centre N+S, half-hexagonal awning over south ticket bay, 4/1 windows, recessed doors sidelights/transoms, single brick chimney; photo viewed.
MATCH: score 37.5 dist 2.5 but footprint 1983 m2/75x55 m is MERGED depot+platform+adjacent; modelled documented 44.5x9.5 m depot strip within it; identity_held merged. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u east width 44.5m, v north depth 9.5m, centre offset (0.0,-5.0) from anchor; front facade at -v (south) unless noted in build().
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="95001418"; NAME="Hobart Rock Island Depot"; GERS="71c160dd-b390-40f8-948f-5315f063dd0f"
ANG=0.0; EAVE=4.6; TOTAL=7.4; W=44.5; D=9.5; CU=0.0; CV=-5.0
WALL=[0.72, 0.64, 0.52, 1]; ROOF=[0.38, 0.3, 0.24, 1]; ACCENT=[0.45, 0.3, 0.18, 1]; TEXTURE="stucco"
ANCHOR=(-99.09259090,35.02281045)
FOOTPRINTS=[
 {'gersId': '71c160dd-b390-40f8-948f-5315f063dd0f', 'version': 4, 'outline': [[-99.0924916, 35.0230681], [-99.0929578, 35.0230712], [-99.0929586, 35.0227214], [-99.0928384, 35.022724], [-99.0926899, 35.022754], [-99.0926397, 35.0225701], [-99.0921342, 35.0226651], [-99.0921621, 35.0227638], [-99.0926186, 35.0226762], [-99.0926435, 35.0227633], [-99.0924878, 35.0227948], [-99.0924855, 35.0228625], [-99.0926256, 35.0228656], [-99.0926355, 35.0229258], [-99.0924947, 35.0229308], [-99.0924916, 35.0230681]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000010000000e749e361ebc558c05a8a3fe5f38241401eba4505f3c558c05fbd40fff382414072b8a008f3c558c0adf5ea88e882414008f47810f1c558c0ca6aba9ee8824140d94a9ea1eec558c035ed629ae9824140ec7310cfedc558c009afb893e3824140f6f5d786e5c558c05aa1a3b0e6824140905bddfbe5c558c02f4498ece982414015809076edc558c0e3b2c00de7824140f7ab00dfedc558c0478666e8e9824140db11f351ebc558c06a42a4f0ea824140ab764d48ebc558c004e78c28ed8241406fb1ec93edc558c00a1a8e42ed824140b6bc72bdedc558c0099e8c3bef8241406ae3e36eebc558c01a097e65ef824140e749e361ebc558c05a8a3fe5f3824140",-99.09259090,35.02281045)
T,_th=uv_transform(ANG)
U0,U1,V0,V1=CU-W/2,CU+W/2,CV-D/2,CV+D/2
F=((U0,V0),(U1,V0)); Bk=((U1,V1),(U0,V1)); Lf=((U0,V1),(U0,V0)); Rt=((U1,V0),(U1,V1))
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.roof_hip(CU-13,CU+13,V0,V1,EAVE,TOTAL,4.0,over=0.7)
    s.roof_hip(U0,CU-11,V0,V1,EAVE,6.2,3.0,over=0.7)
    s.roof_hip(CU+11,U1,V0,V1,EAVE,6.2,3.0,over=0.7)
    for t in (0.06,0.14,0.24,0.34,0.66,0.76,0.86,0.94):
     s.win(F,t,1.5,1.1,3.5); s.win(Bk,t,1.5,1.1,3.5)
    for t in (0.44,0.56): s.win(F,t,1.8,0.15,3.5,'door'); s.win(Bk,t,1.8,0.15,3.5,'door')
    s.win(Lf,0.5,1.4,0.15,3.2,'door'); s.win(Rt,0.5,1.4,1.1,3.5)
    s.band(U0,U1,V0,V1,0,1.85,mat='accent',off=0.05)
    s.band(U0,U1,V0,V1,1.85,2.05,mat='trim',off=0.09)
    for v in (V0-0.4,V1+0.4):
     s.box(CU-1.1,CU+1.1,v-0.7,v+0.7,0,5.9,mat='wall')
     s.pyramid(CU,v,1.35,0.95,5.9,6.9,mat='accent')
    s.box(CU-2.4,CU+2.4,V0-1.15,V0,3.55,3.8,mat='accent')
    s.chimney(CU+5,CV,6.4,8.1,0.75)
    s.brackets(F,4.45,n=18); s.brackets(Bk,4.45,n=18)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.6m/total 7.4m from nomination dimensions/form + photo proportion; Overture height not used as truth.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
