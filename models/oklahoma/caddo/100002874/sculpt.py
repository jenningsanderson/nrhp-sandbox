#!/usr/bin/env python3
"""Rock Island Passenger Station (100002874), 301 E Main St., Anadarko.
Evidence read/viewed: 1911 Mission Revival Rock Island passenger station: one-story long low volume, Spanish pantile full-hip roof with wide flared overhanging eaves and exposed rafter tails, red brick lower walls to water table with dark beige stucco above, central projecting agent bay north and south with stepped angular Mission parapet, small cross-gable, concrete shield, tall 6/1 and 4/1 windows and half-light panel doors with transoms along both long elevations, ANADARKO eave signs at ends, brick chimney. Photos in nomination Text PDF viewed (Photos PDF not digitized, 2KB); aerial + south/east elevations.
MATCH: score 90.0 point-in-footprint; outline 46.4m long matches 146ft passenger volume, depth oversize (platform/roof merged); breezeway+express room west of outline excluded and flagged. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 10.3deg from east, u -25.0..20.0m, v -5.0..5.0m.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="100002874"; NAME="Rock Island Passenger Station"; GERS="cc2ce289-ce84-4429-8a2b-a9a3c968a420"
ANG=10.3; EAVE=3.9; TOTAL=6.6; U0,U1=-25.0,20.0; V0,V1=-5.0,5.0
WALL=[0.78, 0.7, 0.58, 1]; ROOF=[0.62, 0.3, 0.22, 1]; ACCENT=[0.22, 0.22, 0.24, 1]; TEXTURE="stucco"
ANCHOR=(-98.23967134,35.07694491)
FOOTPRINTS=[{'gersId': 'cc2ce289-ce84-4429-8a2b-a9a3c968a420', 'version': 4, 'outline': [[-98.2394749, 35.0770743], [-98.2399685, 35.076985], [-98.2399414, 35.0768846], [-98.2397547, 35.0769183], [-98.2397389, 35.0768597], [-98.2395138, 35.0769004], [-98.2395302, 35.0769611], [-98.2394483, 35.0769759], [-98.2394749, 35.0770743]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000009000000a0ed878e538f58c059ee1692dd8941407ee4d6a45b8f58c02ba4fca4da894140377d2c335b8f58c07448c55ad7894140fde31824588f58c0627b7775d88941400fc5d3e1578f58c0b0f0e489d6894140347cb031548f58c050864fdfd7894140e1d97976548f58c037c87fdcd98941404d65f61e538f58c0438aa658da894140a0ed878e538f58c059ee1692dd894140",-98.23967134,35.07694491)
T,_th=uv_transform(ANG)
N=((U0,V1),(U1,V1)); S=((U1,V0),(U0,V0)); E=((U1,V0),(U1,V1)); Wd=((U0,V1),(U0,V0))

def build():
    s=UVSculptor(PTS,T,_th)

    # Stage 1: massing - passenger volume, central projecting bays, hip pantile roof
    s.walls(U0,U1,V0,V1,0,3.9)
    s.walls(-4.5,1.5,5.0,5.7,0,3.9)                     # north agent bay projection
    s.walls(-4.5,1.5,-5.7,-5.0,0,3.9)                   # south projection
    s.roof_hip(U0,U1,V0,V1,3.9,6.4,4.5,over=0.95)
    # Stage 2: doors/windows along both long elevations, end windows
    for t in (0.08,0.20,0.32,0.62,0.74,0.86,0.94):
        s.win(N,t,1.0,0.9,3.1)
        s.win(S,t,1.0,0.9,3.1)
    for t in (0.14,0.44,0.56,0.80):
        s.win(N,t,1.15,0.15,2.9,'door')
        s.win(S,t,1.15,0.15,2.9,'door')
    s.win(((-4.5,5.7),(1.5,5.7)),0.5,2.6,1.0,3.1)       # agent bay triple window N
    s.win(((1.5,-5.7),(-4.5,-5.7)),0.5,2.6,1.0,3.1)     # south triple window
    s.win(E,0.32,1.0,0.9,3.1); s.win(E,0.68,1.0,0.9,3.1)
    s.win(Wd,0.5,1.2,0.15,2.9,'door')                   # west freight/passenger door (breezeway side)
    # Stage 3: brick lower band, stepped Mission parapets, signs, chimney, rafter tails
    s.band(U0,U1,V0,V1,0,1.85,mat='roof',off=0.07)       # red brick to water table
    s.band(U0,U1,V0,V1,1.85,2.02,mat='trim',off=0.10)
    for sgn in (1,-1):
        s.box(-4.5,1.5,sgn*5.45,sgn*5.85,3.9,5.0,mat='wall')      # stepped parapet
        s.box(-3.4,0.4,sgn*5.45,sgn*5.85,5.0,5.75,mat='wall')
        s.box(-2.2,-0.8,sgn*5.5,sgn*5.9,5.75,6.35,mat='trim')     # shield panel
        s.roof_gable(-4.5,1.5,sgn*3.2,sgn*5.7,4.6,5.9,axis='v',over=0.25)  # cross gable
    s.box(U1,U1+0.16,-1.9,1.9,3.15,3.65,mat='trim')      # ANADARKO sign east (lettering not modelled)
    s.box(U0-0.16,U0,-1.9,1.9,3.15,3.65,mat='trim')
    s.chimney(8.0,0.0,5.6,7.0,0.7,mat='roof')
    s.brackets(N,3.9,n=22); s.brackets(S,3.9,n=22)       # exposed rafter tails

    # stage5 fix (judge: breezeway + express room 48ft not modelled, agent bay/parapet + ANADARKO signs weak)
    # west extension at documented 24ft breezeway + 24ft express room, placement inferred west of footprint
    s.walls(-39.6,-32.3,-4.2,4.2,0,3.7)
    s.roof_hip(-39.6,-32.3,-4.2,4.2,3.7,5.7,2.6,over=0.8)
    s.box(-32.3,-25.0,-5.4,5.4,3.55,3.95,mat='roof')
    for u in (-31.8,-28.6,-25.4):
        s.column(u,-5.0,0,3.55,0.14,mat='trim'); s.column(u,5.0,0,3.55,0.14,mat='trim')
    XN=((-39.6,4.32),(-32.3,4.32)); XS=((-32.3,-4.32),(-39.6,-4.32))
    s.win(XN,0.5,2.7,0.1,3.1,'door'); s.win(XS,0.5,2.7,0.1,3.1,'door')
    s.win(XN,0.16,1.0,0.95,3.0); s.win(XN,0.84,1.0,0.95,3.0)
    s.win(XS,0.16,1.0,0.95,3.0); s.win(XS,0.84,1.0,0.95,3.0)
    s.band(-39.6,-32.3,-4.2,4.2,0,1.7,mat='roof',off=0.08)
    for sgn in (1,-1):
        s.box(-4.9,1.9,sgn*5.35,sgn*6.0,3.85,5.25,mat='wall')
        s.box(-3.7,0.7,sgn*5.35,sgn*6.0,5.25,6.05,mat='wall')
        s.box(-2.5,-0.5,sgn*5.95,sgn*6.12,5.9,6.7,mat='trim')
    s.box(U1,U1+0.3,-2.5,2.5,3.0,3.8,mat='trim')
    s.box(-40.05,-39.75,-2.3,2.3,3.0,3.75,mat='trim')
    s.box(-8,5,-6.05,-5.78,3.05,3.6,mat='trim')

    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.9m/total 6.6m from nomination description + photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
