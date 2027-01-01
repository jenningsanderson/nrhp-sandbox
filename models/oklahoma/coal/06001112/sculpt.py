#!/usr/bin/env python3
"""Merchants National Bank Building (06001112), SW corner of Main and Railway Sts., Lehigh.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-ok2-1). 1907 Merchants National Bank, Lehigh: 2-story red brick, 70x34ft, short side N to Main, long side E to Railway, recessed NE corner entry on polished red granite column, round-arch openings, cream/buff brick highlights, flat asphalt roof behind parapet (36ft N parapet, 30ft S), pyramidal corner tower with pressed-tin shingles + rounded spire/finial, corbelled parapet pilasters. Photos 1-4 viewed: N front 2 arched bays, E side 5 arched bays both floors, tower behind NE corner, plain W party wall, rear 3 bays.
MATCH: nearest 7.9m score 32.1 margin 22.6, SW corner Main/Railway convergence; area smaller than nomination = truncated, identity_held. Frame u=N-S long axis, front=+u end, east=-v side. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 106deg from east; model rect u[-8.1,8.1] v[-5.15,5.15] m about anchor.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="06001112"; NAME='Merchants National Bank Building'; GERS="0b415383-9003-43c3-9380-1de482fdc7c1"
ANG=106; EAVE=10.4; TOTAL=15.2
U0,U1,V0,V1=-8.1,8.1,-5.15,5.15
WALL=[0.58, 0.3, 0.24, 1]; ROOF=[0.16, 0.16, 0.17, 1]; ACCENT=[0.85, 0.78, 0.62, 1]; TEXTURE="brick"  # stage5 roof: flat asphalt
ANCHOR=(-96.22505233,34.46412586)
FOOTPRINTS=[
 {'gersId': '0b415383-9003-43c3-9380-1de482fdc7c1', 'version': 4, 'outline': [[-96.2250501, 34.4640963], [-96.2250458, 34.4640841], [-96.2249347, 34.464111], [-96.2249666, 34.4642005], [-96.2251013, 34.4641679], [-96.22509, 34.4641363], [-96.2251232, 34.4641283], [-96.2251069, 34.4640825], [-96.2250501, 34.4640963]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000090000008add8838670e58c0e958ef81673b41408ac67f26670e58c0fb0b981b673b4140140f8354650e58c0605b3ffd673b41404f6c4fda650e58c0b72407ec6a3b41406072480f680e58c02f2d8fda693b4140062ae3df670e58c077b17ad1683b41408964236b680e58c0f4d25e8e683b4140a766c526680e58c0ae122c0e673b41408add8838670e58c0e958ef81673b4140",-96.22505233,34.46412586)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V1),(U0,V0)); Rt=((U1,V0),(U1,V1))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing / Stage 2: openings / Stage 3: materials+features
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.box(U0,U1,V0,V1,EAVE-0.5,EAVE-0.15,mat='roof')  # flat roof behind parapet
    s.walls(U1-3.4,U1,V0,V0+3.4,0,11.6)  # NE corner tower
    [s.win(Rt,t,1.9,0.6,4.6,'arch') for t in (0.28,0.72)]  # north end ground arches
    [s.win(Rt,t,1.5,5.6,9.2,'arch') for t in (0.28,0.55,0.8)]
    [s.win(Bk,t,1.5,0.8,4.4,'arch') for t in (0.14,0.32,0.5,0.68,0.86)]  # east long side ground
    [s.win(Bk,t,1.35,5.6,9.2,'arch') for t in (0.14,0.32,0.5,0.68,0.86)]  # east upper
    [s.win(Lf,t,1.3,h,h+2.6,'arch') for t in (0.25,0.5,0.75) for h in (0.8,5.6)]  # rear/south end
    s.pyramid(U1-1.7,V0+1.7,2.0,2.0,11.6,TOTAL)  # pyramidal tin tower roof
    s.cone(U1-1.7,V0+1.7,0.28,TOTAL-0.2,TOTAL+0.9,mat='trim')  # spire finial
    s.column(U1+0.15,V0-0.15,0,5.0,0.24,mat='accent')  # granite corner column
    s.band(U0,U1,V0,V1,9.9,10.4,mat='accent',off=0.1); s.band(U0,U1,V0,V1,4.95,5.3,mat='accent',off=0.08)
    [s.box(u-0.3,u+0.3,V0-0.18,V0+0.1,EAVE,EAVE+0.75,mat='wall') for u in (-8,-4,0,4,8)]  # parapet pilasters E
    s.box(U1-0.25,U1+0.15,V0,V1,EAVE,EAVE+0.75,mat='wall')  # stage5: 36ft N parapet above 30ft S
    s.steps(Rt,0.85,w=2.0,top=0.4,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 10.4m/total 15.2m from nomination dimensions/storeys + photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
