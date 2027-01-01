#!/usr/bin/env python3
"""Steele, John, House (263 N. Toquerville Blvd., Toquerville).
Evidence: c.1862 one-story double-parlor vernacular, gable roof, stuccoed adobe walls, roughly symmetrical facade three windows + two doors, original 6/6 sash and front doors, early adobe lean-to left third rear + frame lean-to right two-thirds rear, former full-width porch gone. Photo p.1 viewed (stucco facade, shingle gable roof).
MATCH: Nearest footprint 13.3 m, score 26.7, 131 m2 at 263 N Toquerville Blvd; next candidates 27 m+. Assumptive address convergence - identity held.
Frame u at ANG from east; anchor = footprint ring vertex-mean, never NRHP
point [-113.28547780599996, 37.25567248900006]. No procedural generator; explicit dimensions above.
Unseen elevations follow documented bay rhythm. Photos p.1 viewed."""
import math, sys
from pathlib import Path
REF="88000401"; NAME='Steele, John, House'; GERS="a3c95c36-c4bc-483f-b4ca-a198c918d251"
ANG=102.16; EAVE=3.4; TOTAL=6.2
WALL=[0.84, 0.76, 0.64, 1]; ROOF=[0.45, 0.4, 0.34, 1]; ACCENT=[0.08,0.12,0.16,1]; TEXTURE="stucco"
ANCHOR=(-113.28566355, 37.25566655)
FOOTPRINTS=[
 {'gersId': 'a3c95c36-c4bc-483f-b4ca-a198c918d251', 'version': 2, 'outline': [[-113.2857382, 37.2557092], [-113.2857094, 37.2556032], [-113.2855889, 37.2556239], [-113.2856177, 37.2557299], [-113.2857382, 37.2557092]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, Builder, install_panelization, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000f20de08849525cc0a6a43d14bba042403a4a141049525cc061600c9bb7a042407066aa1647525cc0ba49b148b8a04240292a768f47525cc0ff8de2c1bba04240f20de08849525cc0a6a43d14bba04240",-113.28566355,37.25566655)
T,_th=uv_transform(ANG)
_loc=[(x*math.cos(math.radians(ANG))+y*math.sin(math.radians(ANG)),-x*math.sin(math.radians(ANG))+y*math.cos(math.radians(ANG))) for x,y in PTS]
U0=min(q[0] for q in _loc); U1=max(q[0] for q in _loc); V0=min(q[1] for q in _loc); V1=max(q[1] for q in _loc)
CU=(U0+U1)/2; CV=(V0+V1)/2; Wd=U1-U0; Dp=V1-V0
# documented building within trace (shrink fractions 0.92,0.92)
A0=U0+Wd*0.08; A1=U0+Wd*0.92; B0=V0+Dp*0.22; B1=V0+Dp*0.95
def build():
    # Stage 5 fix round (judge largest discrepancy addressed; identity-held stays identity-held).
    if not getattr(Builder,'_wa2_panelized',False):
        install_panelization(Builder,[True,0.9]); Builder._wa2_panelized=True
    s=UVSculptor(PTS,T,_th,gable_panel_step=1.6)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    # Double-parlor house inside trace; identity still held. No undocumented chimney.
    s.box(A0-0.15,A1+0.15,B0-0.15,B1+0.15,0,0.4,mat='trim')
    s.walls(A0,A1,B0,B1,0.4,3.4)
    s.roof_gable(A0,A1,B0,B1,3.4,5.35,axis='u',over=0.45)
    # Signature symmetrical facade: three windows alternating with two doors.
    W(((A0,B0),(A1,B0)),[0.14,0.5,0.86],0.9,1.0,2.7)
    W(((A0,B0),(A1,B0)),[0.32,0.68],0.95,0.4,2.45,'door')
    # Remaining elevations regular.
    W(((A1,B1),(A0,B1)),[0.2,0.5,0.8],0.9,1.0,2.7)
    W(((A0,B1),(A0,B0)),[0.3,0.7],0.9,1.0,2.7)
    W(((A1,B0),(A1,B1)),[0.3,0.7],0.9,1.0,2.7)
    # Rear lean-tos as two distinct shed-roof volumes: adobe left third, frame right two-thirds.
    _sp=A0+(A1-A0)/3
    s.walls(A0,_sp,V0+Dp*0.05,B0,0.4,2.35)
    s.roof_shed_v(A0,_sp,V0+Dp*0.05,B0,2.5,3.0,over=0.25)
    s.walls(_sp+0.12,A1,V0+Dp*0.05,B0,0.4,2.5)
    s.roof_shed_v(_sp+0.12,A1,V0+Dp*0.05,B0,2.65,3.15,over=0.25)
    W(((A0,V0+Dp*0.05),(_sp,V0+Dp*0.05)),[0.5],0.85,0.95,2.1)
    W(((_sp+0.12,V0+Dp*0.05),(A1,V0+Dp*0.05)),[0.22,0.78],0.85,0.95,2.2)
    W(((_sp+0.12,V0+Dp*0.05),(A1,V0+Dp*0.05)),[0.5],0.95,0.4,2.25,'door')
    s.band(A0,A1,B0,B1,3.12,3.4,mat='trim',off=0.08)
    s.band(A0,A1,B0,B1,0.4,0.66,mat='trim',off=0.07)
    s.steps(((A0,B0),(A1,B0)),0.32,w=1.6,top=0.4,n=2)
    s.steps(((A0,B0),(A1,B0)),0.68,w=1.6,top=0.4,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 3.4 m ridge 5.6 m from documented stories/photo proportions; Overture height 3.8095033168792725.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=3,texture_from_stage=3,wall_color_from_stage=3))
if __name__=="__main__":
    main()
