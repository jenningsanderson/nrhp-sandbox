#!/usr/bin/env python3
"""Ahern, Patrick J., House (04001508), 403 Laurel st., Texarkana.
Evidence: 1906 Classical Revival concrete-block house, front NE Laurel St; hipped slate roof boxed dentil eave, two-story Ionic columns + concrete balustrade wraparound porch front+SE, five columns front, dormers front/SE/NW (2 windows) + SW (1), upper balcony front, enclosed sleeping porch SE with ribbon 4/4 windows over two concrete bays, five concrete chimneys, retaining wall/steps. Section 7 read. Garage (contributing, c1925) not in chosen footprint, not modelled.
MATCH: Rejected nearest UAMS Southwest 1629m2 (score27.3, wrong institution); chosen named 'P. J. Ahern Home' 370m2 dist 81.6m name-sim 0.51 - name/address convergence, NRHP point offset. Identity confidence high by name, distance flagged.
Frame: u width 17.5m at -60deg, v depth 24.5m, front facade at +v (U0..U1 x V0..V1 extents from footprint outline in metres, offset from vertex-mean anchor).
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="04001508"; NAME="Ahern, Patrick J., House"; GERS="89ca7f2b-63b9-47bf-95d4-d478142a9ed4"
ANG=-60; EAVE=7.6; TOTAL=10.6; W=17.5; D=24.5
U0=-10.0; U1=7.5; V0=-11.7; V1=12.8
WALL=[0.8, 0.77, 0.7, 1]; ROOF=[0.32, 0.34, 0.38, 1]; ACCENT=[0.92, 0.9, 0.85, 1]; TEXTURE="ashlar"
ANCHOR=(-94.03922325,33.42582509)
FOOTPRINTS=[
 {'gersId': '89ca7f2b-63b9-47bf-95d4-d478142a9ed4', 'version': 3, 'outline': [[-94.0391138, 33.4258967], [-94.039155, 33.4259582], [-94.0393853, 33.425851], [-94.0393346, 33.4257751], [-94.0392731, 33.4258037], [-94.0392336, 33.4257446], [-94.0392259, 33.4257482], [-94.0390647, 33.4258232], [-94.0391138, 33.4258967]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000009000000a0f42ad7808257c0b7fc76c883b64040641ef983818257c0443b5dcc85b640405ddceb49858257c005fc1a4982b640407b264575848257c0bff968cc7fb6404034075273838257c0060253bc80b64040e139a5cd828257c06cb98ecc7eb64040ff6959ad828257c05aaac1ea7eb64040653b3a09808257c065f0e65f81b64040a0f42ad7808257c0b7fc76c883b64040",-94.03922325,33.42582509)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); B=((U1,V0),(U0,V0)); L=((U0,V0),(U0,V1)); R=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)

    s.walls(U0,U1,V0,V1,0,7.6)
    s.roof_hip(U0,U1,V0,V1,7.6,10.6,4.2,over=0.55)
    s.box(U0,U1,10.2,12.8,0,0.6,mat='trim')
    s.box(5.0,7.5,V0,12.8,0,0.6,mat='trim')
# STAGE2
    s.win(F,0.5,1.6,0.6,3.6,'door'); s.win(F,0.5,1.5,4.4,7.2,'door')
    for t in (0.2,0.8): s.win(F,t,1.5,1.2,3.8); s.win(F,t,1.5,4.6,7.2)
    for t in (0.25,0.45,0.65,0.85): s.win(R,t,1.2,4.8,7.0)
    for t in (0.35,0.7): s.win(R,t,1.6,1.2,3.6)
    for t in (0.2,0.4,0.6,0.8): s.win(L,t,1.1,1.2,3.6); s.win(L,t,1.1,4.6,7.0)
    for t in (0.35,0.65): s.win(B,t,1.1,1.2,3.6); s.win(B,t,1.1,4.6,7.0)
    s.dormer(-1.2,11.2,'S',8.0,w=2.2,h=1.5,depth=1.7)
    s.dormer(6.2,0.5,'E',8.0,w=2.2,h=1.5,depth=1.7)
    s.dormer(-8.7,0.5,'W',8.0,w=2.2,h=1.5,depth=1.7)
# STAGE3
    s.roof_shed_v(U0-0.3,U1+0.3,10.0,13.1,7.9,7.2,over=0.2)
    for u in (-9.3,-5.0,-1.2,2.6,6.8): s.column(u,12.45,0.6,7.3,0.28,mat='trim')
    for v in (-8,-3,2,7): s.column(7.15,v,0.6,7.3,0.28,mat='trim')
    s.box(U0,U1,12.55,12.85,3.9,4.25,mat='trim')
    s.band(U0,U1,V0,V1,7.25,7.6,mat='trim',off=0.14)
    for u,v in ((-7,-8),(4,-8),(-7,6),(4,6),(0,-2)): s.chimney(u,v,8.5,11.2,0.85)
    s.steps(F,0.5,w=3,top=0.6,n=4)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.6m/total 10.6m from nomination form, storey count and photo proportion; Overture height 8.07m.",photo_credit="NRHP nomination Text PDF photo sheets / Section 7")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
