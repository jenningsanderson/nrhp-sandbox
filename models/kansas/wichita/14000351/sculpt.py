#!/usr/bin/env python3
"""Washington, William B. and Julia, House (14000351), 112 N. 3rd St., Leoti.
Evidence read/viewed: NPS nomination Section 7 + photos (see README). 1892 Queen Anne house, irregular footprint, horizontal massing, clapboards with fish-scale shingles in some gable ends, complex gable-and-hip asphalt-shingle roof, plain frieze, cornice returns, jigsaw gable trim, three small corbelled brick chimneys, concrete foundation. East front: one-story gable-front porch south third (open south/east, round classical columns on plinths, square-picket balusters, finial newels, pediment fish-scale gable, east steps, door on porch north wall) and two-story gable-front projecting bay north two-thirds (chamfered first-level corners with windows, central picture window, second-floor shallow bay, tripartite tall windows under fish-scale pediment). North side three bays with central projecting gable, diamond window in east section; south large centre gable; west rear narrow gable + 1940s shed-roof enclosed porch with 3/1 windows. Ceilings 9.5 ft + 7.5 ft. Colour photos embedded in Text PDF viewed: salmon/peach clapboard, sage-green trim/corner boards, dark brown roof, red brick chimneys. Photos PDF is 1 page (log).
MATCH: Chosen GERS score 90.0 point-in-footprint, dist 0.0 m, area 148.2 m2, margin 88.7 over next (1.3). L-shaped footprint 13.1x12.3 m fits irregular Queen Anne plan; east projection = front bay/porch zone. Identity confident. Contributing outbuilding is separate and not in this footprint. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 13.1m at 0.4deg, v depth 12.3m.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="14000351"; NAME="Washington, William B. and Julia, House"; GERS="3ebcd2e2-1fb0-4978-9e88-857b207d11f1"
ANG=0.4; EAVE=5.9; TOTAL=8.6; W=13.1; D=12.3
WALL=[0.88, 0.68, 0.55, 1]; ROOF=[0.42, 0.27, 0.20, 1]; ACCENT=[0.25, 0.32, 0.27, 1]; TEXTURE="clapboard"
ANCHOR=(-101.36004545000002,38.4822665)
FOOTPRINTS=[
 {'gersId': '3ebcd2e2-1fb0-4978-9e88-857b207d11f1', 'version': 4, 'outline': [[-101.3600215, 38.4823097], [-101.3601328, 38.4823073], [-101.3601289, 38.4821982], [-101.3599827, 38.4822014], [-101.359986, 38.4822916], [-101.3600208, 38.4822908], [-101.3600215, 38.4823097]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("01030000000100000007000000d7169e970a5759c094050253bc3d4340e28d716a0c5759c0a00fe03ebc3d43400cf6155a0c5759c05498adabb83d43400de8e0f4095759c0ef8a85c6b83d43402541b8020a5759c059912cbbbb3d43404e78ae940a5759c0b29476b4bb3d4340d7169e970a5759c094050253bc3d4340",-101.36004545000002,38.4822665)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing (main block, east front bay, porch)
    s.walls(-7.5,2.2,-7.4,4.7,0,5.9)
    s.roof_hip(-7.5,2.2,-7.4,4.7,5.9,8.4,inset=3.2,over=0.35)
    s.walls(2.2,5.4,-2.8,2.8,0,5.9)
    s.roof_gable(2.2,5.4,-2.8,2.8,5.9,8.6,axis='u',over=0.35)
    s.walls(2.2,5.4,-7.4,-2.8,0,3.1,sides='SW')
    s.roof_gable(2.2,5.5,-7.5,-2.7,3.1,4.6,axis='u',over=0.3)
    s.walls(-7.5,-5.6,-7.4,0.5,0,3.0,sides='SW')
    s.roof_shed_u(-7.5,-5.5,-7.4,0.5,3.0,3.7,over=0.2)
    # Stage 2: openings/features
    E=((5.4,-2.8),(5.4,2.8)); N=((2.2,4.7),(-7.5,4.7)); S=((-7.5,-7.4),(2.2,-7.4)); Wd=((-7.5,4.7),(-7.5,-7.4))
    # stage-5: chamfered first-level bay corners + shallow second-floor bay, tripartite windows on its front
    s.prism([(5.35,-2.8),(5.85,-2.15),(5.85,2.15),(5.35,2.8)],0,3.1,mat="wall")
    s.win(((5.85,-2.15),(5.85,2.15)),0.5,1.6,1.0,3.0)
    s.win(((5.35,-2.8),(5.85,-2.15)),0.5,0.6,1.1,2.9); s.win(((5.85,2.15),(5.35,2.8)),0.5,0.6,1.1,2.9)
    s.box(5.35,5.8,-1.75,1.75,3.25,5.9,mat="wall")
    for t in (0.22,0.5,0.78): s.win(((5.8,-1.75),(5.8,1.75)),t,0.85,3.6,5.55)
    # stage-5: north + south centre gables (flush, fish-scale pediment = trim triangle, jigsaw brackets)
    for vface,sgn in ((4.7,-1),(-7.4,1)):
        v1=vface+sgn*3.0
        s.walls(-4.4,-0.9,min(vface,v1),max(vface,v1),4.3,5.9,sides="EW"+("N" if sgn<0 else "S"))
        s.roof_gable(-4.4,-0.9,min(vface,v1),max(vface,v1),5.9,8.0,axis="v",over=0.3,gable="trim")
        s.brackets(((-4.4,vface+sgn*-0.05),(-0.9,vface+sgn*-0.05)),5.85,n=7)
    s.B.g.triangle("trim",P(T(5.42,-2.6),5.9),P(T(5.42,2.6),5.9),P(T(5.42,0),8.5))  # fish-scale east pediment
    s.win(((2.2,-2.8),(5.4,-2.8)),0.5,1.1,0.2,2.5,'door')
    for t in (0.18,0.42,0.58,0.82): s.win(N,t,0.9,1.1,3.0); s.win(N,t,0.9,3.8,5.5)
    s.win(N,0.08,0.65,4.2,4.85,'disc')
    for t in (0.25,0.45,0.65,0.85): s.win(S,t,0.95,1.1,3.0)
    for t in (0.4,0.65): s.win(S,t,0.95,3.8,5.5)
    for t in (0.12,0.3): s.win(Wd,t,0.9,3.8,5.5)
    s.win(Wd,0.2,0.95,1.1,3.0)
    for t in (0.55,0.68,0.81,0.93): s.win(Wd,t,0.85,0.9,2.5)
    s.win(Wd,0.62,1.0,0.15,2.45,'door')
    # Stage 3: materials/refinement
    for v in (-7.2,-5.1,-3.0): s.column(5.25,v,0.35,3.1,r=0.11)
    s.box(2.2,5.45,-7.45,-2.75,0,0.35,mat='trim')
    s.rail(((5.35,-7.3),(5.35,-3.0)),0.35,1.15,n=10)
    s.rail(((5.35,-7.35),(2.4,-7.35)),0.35,1.15,n=7)
    s.steps(((5.4,-7.4),(5.4,-2.8)),0.5,w=1.8,top=0.35,n=3)
    s.band(-7.5,2.2,-7.4,4.7,5.55,5.9,mat='trim',off=0.07)
    s.band(-7.5,2.2,-7.4,4.7,0,0.5,mat='trim',off=0.05)
    s.band(2.2,5.4,-2.8,2.8,0,0.5,mat='trim',off=0.05)
    s.chimney(-4.5,2.8,7.2,9.3,0.65,mat='roof')  # red brick, not sage
    s.chimney(0.5,-3.5,7.4,9.4,0.65,mat='roof')
    s.chimney(-6.2,-5.5,6.4,8.5,0.6,mat='roof')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 5.9m from 9.5+7.5 ft ceilings + foundation/frieze; total 8.6m gable peak from photo proportion.",photo_credit="NRHP nomination Text/Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
