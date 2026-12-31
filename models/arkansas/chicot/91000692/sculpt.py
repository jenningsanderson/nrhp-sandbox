#!/usr/bin/env python3
"""Carlton House (91000692), 434 S. Lakeshore Dr., Lake Village.
Evidence: 1906 two-story wood-frame vernacular Colonial Revival, weatherboard, composition-shingled gable-hip combination roof, irregular plan, brick foundation, no chimney (original interior chimney removed), east front full-facade hipped-roof porch wrapping southern elevation on nine simple Colonial Revival columns, central two-story three-sided bay projection capped by eyelid window in gable end, diamond multiple-pane-over-one windows north of door, 1/1 sash elsewhere, single-leaf entry off porch, rear shed section with randomly placed sash and central rear door.
MATCH: Chosen score 90.0 point-in-footprint, area 205.2m2 (20.2x10.2m incl. porch), margin 58.4; modelled 10.2m front width x 16m depth + wraparound porch within footprint.
Frame: u along front facade at -90deg, front at +v, W=10.2m D=16m.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="91000692"; NAME="Carlton House"; GERS="af366b99-9cef-40f6-b196-fd5d8d3ae6b1"
ANG=-90; EAVE=6.3; TOTAL=8.9; W=10.2; D=16
U0=-5.1; U1=5.1; V0=-8; V1=8
WALL=[0.84, 0.81, 0.74, 1]; ROOF=[0.32, 0.3, 0.29, 1]; ACCENT=[0.28, 0.34, 0.32, 1]; TEXTURE="clapboard"
ANCHOR=(-91.28312015,33.32603137)
FOOTPRINTS=[
 {'gersId': 'af366b99-9cef-40f6-b196-fd5d8d3ae6b1', 'version': 4, 'outline': [[-91.2832302, 33.3259879], [-91.2830131, 33.325983], [-91.2830101, 33.3260748], [-91.2832272, 33.3260798], [-91.2832302, 33.3259879]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000558f8f7120d256c024b2b4f8b9a94040bc35fae21cd256c0a7069acfb9a9404003fc64d61cd256c05e06add1bca940409c55fa6420d256c070719efbbca94040558f8f7120d256c024b2b4f8b9a94040",-91.28312015,33.32603137)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Massing

    s.walls(U0,U1,V0,V1,0,EAVE)
    s.roof_hip(U0,U1,V0,V1,EAVE,TOTAL,inset=3.4,over=0.35)
    s.prism([(-2.2,V1),(2.2,V1),(1.4,V1+1.6),(-1.4,V1+1.6)],0,6.3)  # three-sided front bay
    s.roof_gable(-2.6,2.6,V1-0.5,V1+1.7,6.3,8.7,axis='v',over=0.25)  # bay gable
    s.box(U0,U1+2.2,V1,V1+2.4,0,0.35,mat='trim')  # porch deck wrapping south (u+ side)
    s.box(U1,U1+2.2,V0+3,V1+2.4,0,0.35,mat='trim')
    # Openings/features

    s.win(((-1.4,V1+1.6),(1.4,V1+1.6)),0.5,1.1,0.9,3.0); s.win(((-1.4,V1+1.6),(1.4,V1+1.6)),0.5,1.1,3.9,5.9)
    s.win(F,0.82,1.2,0.25,2.7,'door')
    for t in (0.08,0.2): s.win(F,t,0.8,1.0,2.8)
    for seg in (Lf,Rt):
        for t in (0.3,0.65):
            s.win(seg,t,1.0,1.0,2.9); s.win(seg,t,1.0,4.0,5.9)
    s.win(Bk,0.5,1.1,0.25,2.6,'door')
    for t in (0.25,0.75): s.win(Bk,t,1.0,1.0,2.9); s.win(Bk,t,1.0,4.0,5.9)
    # Materials/refinement

    for u in (-4.9,-2.5,0,2.5,4.9): s.column(u,V1+2.25,0.35,3.3,0.13)
    for v in (V1-1.5,V1-4.5,V1-7.5): s.column(U1+2.05,v,0.35,3.3,0.13)
    s.roof_hip(U0,U1+2.2,V1,V1+2.4,3.3,4.15,inset=2.2,over=0.25)  # porch hip roof front
    s.roof_shed_u(U1,U1+2.2,V0+3,V1,3.9,3.3,over=0.2)  # porch wrap south, simplified
    s.win(F,0.5,1.6,7.0,7.55)  # eyelid window in gable, simplified as low wide sash
    s.band(U0,U1,V0,V1,6.05,6.3,mat='trim',off=0.08)
    s.steps(F,0.82,w=2.0,top=0.35,n=2)

    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.3m/total 8.9m from nomination form, story count and photo proportion; Overture height used only as sanity check where noted.",photo_credit="NRHP nomination Text PDF (Photos PDF placeholder/not separately digitized)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
