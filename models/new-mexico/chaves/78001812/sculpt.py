#!/usr/bin/env python3
"""White, James Phelps, House (78001812), 200 N. Lea Ave., Roswell.
Evidence read/viewed: NPS nomination Section 7 read; Photos PDF viewed (east front c.1911). James Phelps White House 1910-12, 2.5-story yellow brick, NW corner Second/Lea, single-story porch square piers east+south, square carriage porch NE, south wing SW, red Spanish tile hip/valley roof, hipped dormer over front balcony + west dormer, 30in bracketed eaves, four brick chimneys, wide glass door leaded sidelights/transom, east facade near-symmetrical projecting rooms.
MATCH: Score 90.0 point-in-footprint, 544m2 named Historical Center for Southeast New Mexico (museum in the house) — identity convergence. Footprint merged with porches/carriage porch; model main block centred, porches as masses. Anchor verified by name+point-in.
Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u along front facade at -90deg, v outward to front (+v = front);
model envelope 21.0x19.0m centred at offset (0.0,0.0) from anchor.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="78001812"; NAME='White, James Phelps, House'; GERS="96f0ddb0-aa81-4f51-b6df-c02557fe4890"
ANG=-90; EAVE=7.6; TOTAL=12.6; W=21.0; D=19.0
OU=0.0; OV=0.0
WALL=[0.78, 0.64, 0.42, 1]; ROOF=[0.62, 0.3, 0.22, 1]; ACCENT=[0.15, 0.19, 0.23, 1]; TEXTURE="brick"
ANCHOR=(-104.529359175,33.39452915)
FOOTPRINTS=[
 {'gersId': '96f0ddb0-aa81-4f51-b6df-c02557fe4890', 'version': 3, 'outline': [[-104.5294359, 33.3945405], [-104.5294921, 33.3945404], [-104.5294919, 33.3943872], [-104.5292122, 33.3943875], [-104.5292125, 33.3946236], [-104.5292965, 33.3946235], [-104.5292964, 33.3945653], [-104.5294359, 33.3945652]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000900000003f51c47e2215ac04739984d80b24040623fd532e3215ac0b279c14c80b24040cd7ffe31e3215ac002fb9e477bb240403be9d89cde215ac0c139234a7bb240409a081b9ede215ac06a1db00683b24040c9586dfedf215ac0d55dd90583b24040fff801fedf215ac076d1a11d81b2404003f51c47e2215ac0e211cb1c81b2404003f51c47e2215ac04739984d80b24040",-104.529359175,33.39452915)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2; U0=OU-W2; U1=OU+W2; V0=OV-D2; V1=OV+D2
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(U0+2,U1-2,V0+2.5,V1-2.5,0,EAVE)
    s.roof_hip(U0+1.1,U1-1.1,V0+1.6,V1-1.6,EAVE-0.65,EAVE+0.6,1.5,over=0.25)  # flared pagoda eave skirt
    s.roof_hip(U0+2,U1-2,V0+2.5,V1-2.5,EAVE,TOTAL,5.8,over=0.95)  # steepened tile hip, 30in bracketed eaves
    s.box(U0,U1,V1-2.5,V1,0,0.4,mat='trim')  # open east porch floor (was solid)
    s.box(U1-2.5,U1,V0,V1-2.5,0,0.4,mat='trim')  # open south/carriage porch floor
    CF=((U0+2,V1-2.5),(U1-2,V1-2.5))
    for t in (0.18,0.34,0.66,0.82):
        s.win(CF,t,1.55,4.35,6.95)  # wide upper openings
        s.win(CF,t,1.55,0.95,3.2)  # ground-floor east sash, restored
    s.win(CF,0.5,1.6,0.2,3.1,'door'); s.win(CF,0.5,1.3,4.2,6.6,'door')
    Lf=((U0+2,V0+2.5),(U0+2,V1-2.5)); Rt=((U1-2,V1-2.5),(U1-2,V0+2.5)); Bk=((U1-2,V0+2.5),(U0+2,V0+2.5))
    for t in (0.25,0.5,0.75):
        s.win(Lf,t,1.5,1.0,3.2); s.win(Lf,t,1.5,4.35,6.95)
        s.win(Rt,t,1.5,1.0,3.2); s.win(Rt,t,1.5,4.35,6.95)
        s.win(Bk,t,1.5,1.0,3.2); s.win(Bk,t,1.5,4.35,6.95)
    for i in range(6): s.box(U0+0.6+i*(W-1.2)/5-0.3,U0+0.6+i*(W-1.2)/5+0.3,V1-0.62,V1-0.02,0.4,3.6,mat='trim')  # square porch piers
    for i in range(5): s.box(U1-0.62,U1-0.02,V0+0.6+i*(D-3.5)/4-0.3,V0+0.6+i*(D-3.5)/4+0.3,0.4,3.6,mat='trim')
    s.box(U0-0.2,U1+0.2,V1-2.7,V1+0.2,3.6,3.95,mat='roof')  # porch roof / balcony deck
    s.box(U1-2.7,U1+0.2,V0-0.2,V1-2.3,3.6,3.95,mat='roof')  # south porch roof
    s.rail(((U0+0.4,V1-0.25),(U1-0.4,V1-0.25)),4.0,4.9,n=17)  # second-floor balcony rail
    s.dormer(OU,V1-3.6,'N',8.5,w=3.7,h=2.15,depth=2.1)  # hipped dormer over balcony, photo scale
    s.band(U0+2,U1-2,V0+2.5,V1-2.5,7.15,7.6,mat='trim',off=0.14)
    for cu,cv in ((OU-5,OV-3),(OU+5,OV-3),(OU-5,OV+3.5),(OU+5,OV+3.5)):
        s.chimney(cu,cv,10.6,13.2,0.8,mat='wall')  # four brick chimneys clear the steeper hip
    s.steps(F,0.5,w=3.0,top=0.45,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'2.5 stories + tile hip from Section 7/photo; Overture height 7.09m is eave-scale, not total.',photo_credit='NRHP nomination Photos PDF')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=6,texture_from_stage=6,wall_color_from_stage=6))  # explicit baseColorFactor on every material
if __name__=="__main__":
    main()
