#!/usr/bin/env python3
"""Clifton, John, House (00000608), 1803 Pecan St., Texarkana.
Evidence: 1908 single-story full-attic Prairie/Craftsman brick (American bond) house, front east; low-pitched asymmetrical hipped roof wide overhanging eaves exposed rafters, wide low dormers east+south, shed-roof wraparound porch on six massive square brick columns, beveled-glass entry+sidelights+stained transoms, ribbon of five tall 1/1 dining windows north, six chimneys (exterior north+south, four interior), 12ft ceilings. Section 7 read.
MATCH: score 39.7 dist 0.3m area 171m2, margin 5.1 over adjacent 140m2 house north; cardinal 10.4x18.8m fits front-east plan. Identity confidence moderate (close neighbour).
Frame: u width 10.4m at -90deg, v depth 18.8m, front facade at +v (U0..U1 x V0..V1 extents from footprint outline in metres, offset from vertex-mean anchor).
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="00000608"; NAME="Clifton, John, House"; GERS="119617fb-09e2-4ecd-9fd6-d47f513e0176"
ANG=-90; EAVE=4.3; TOTAL=7.0; W=10.4; D=18.8
U0=-4.1; U1=6.3; V0=-9.0; V1=9.8
WALL=[0.55, 0.32, 0.25, 1]; ROOF=[0.35, 0.3, 0.28, 1]; ACCENT=[0.85, 0.82, 0.75, 1]; TEXTURE="brick"
ANCHOR=(-94.03753318,33.43988665)
FOOTPRINTS=[
 {'gersId': '119617fb-09e2-4ecd-9fd6-d47f513e0176', 'version': 5, 'outline': [[-94.0375987, 33.4398719], [-94.0376002, 33.4398342], [-94.0374312, 33.4398294], [-94.0374275, 33.4399204], [-94.0374753, 33.4399217], [-94.0374754, 33.439919], [-94.0376275, 33.4399236], [-94.0376296, 33.439873], [-94.0375987, 33.4398719]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000009000000d1b76004688257c0f676f0b84db84040ad54ab0a688257c0c754b07c4cb8404067f6d445658257c0df686c544cb84040261e5036658257c0ef6bc94f4fb8404019faccfe658257c07e26b15a4fb84040e45938ff658257c0ccf10a444fb84040897b2c7d688257c08a5ea16a4fb840402457fb85688257c05bb22ac24db84040d1b76004688257c0f676f0b84db84040",-94.03753318,33.43988665)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); B=((U1,V0),(U0,V0)); L=((U0,V0),(U0,V1)); R=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)

    s.walls(U0,U1,V0,V1,0,4.3)
    s.roof_hip(U0,U1,V0,V1,4.3,7.0,3.2,over=0.7)
    s.box(U0,U1,7.2,9.8,0,0.5,mat='trim')  # porch deck
# STAGE2
    s.win(F,0.5,1.4,0.5,3.2,'door')
    s.win(F,0.22,1.1,1.2,3.4); s.win(F,0.78,1.1,1.2,3.4)
    for t in (0.18,0.32,0.46,0.60,0.74): s.win(L,t,1.0,1.0,3.6)  # north ribbon
    s.win(L,0.9,1.0,1.2,3.4); s.win(R,0.3,1.1,1.2,3.4); s.win(R,0.65,1.1,1.2,3.4)
    s.win(B,0.35,1.0,1.2,3.2); s.win(B,0.65,1.0,1.2,3.2)
    s.dormer(1.1,8.6,'S',4.6,w=3.2,h=1.3,depth=1.6)
    s.dormer(5.6,1.0,'E',4.6,w=3.0,h=1.3,depth=1.6)
# STAGE3
    s.roof_shed_v(U0-0.3,U1+0.3,7.0,10.1,4.5,3.7,over=0.2)
    for u in (-3.6,-1.4,0.8,3.0,5.2): s.box(u-0.35,u+0.35,9.25,9.95,0.5,3.7,mat='wall')
    s.box(5.9,6.6,5.5,9.95,0.5,3.7,mat='wall')  # wraparound corner column mass
    s.chimney(U0+0.2,-2,3.5,7.6,0.9); s.chimney(U1-0.2,2,3.5,7.6,0.9)
    for u,v in ((-2,-6),(2,-6),(-2,3),(3,5)): s.chimney(u,v,5.0,7.8,0.7)
    s.band(U0,U1,V0,V1,4.0,4.3,mat='trim',off=0.1)
    s.steps(F,0.5,w=2.6,top=0.5,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.3m/total 7.0m from nomination form, storey count and photo proportion; Overture height 4.27m.",photo_credit="NRHP nomination Text PDF photo sheets / Section 7")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
