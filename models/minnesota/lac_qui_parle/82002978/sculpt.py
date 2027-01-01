#!/usr/bin/env python3
"""Commercial Bank Building (82002978), Off US 212, Dawson, Minnesota.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (see README for text-only/not-digitized labels). 1892 two-story Richardsonian Romanesque brick bank, three-bay symmetrical street facade, brownstone/granite trim, ashlar foundation, central projecting bay with granite columns/colonettes, large plate-glass first-story windows with rusticated lintels, central semicircular arched multi-paned second-story window, dentils/modillions and crenellated parapet (photo). Front west short end, deep plan east.
MATCH: score 90.0 point-in-footprint, margin 54.2; 12.0m front x 26.6m depth fits three-bay bank. Identity confident. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u east width 26.6m, v north depth 12.0m, rooted in Overture footprint bbox 26.6x12.0m.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="82002978"; NAME='Commercial Bank Building'; GERS="d42ddbdd-8d4c-4766-8243-a3cad18e2092"
ANG=0.0; EAVE=7.6; TOTAL=8.6; W=26.63; D=12.00
U0=-13.32; U1=13.32; V0=-6.00; V1=6.00
WALL=[0.38, 0.22, 0.18, 1]; ROOF=[0.35, 0.36, 0.38, 1]; ACCENT=[0.18, 0.2, 0.24, 1]; TEXTURE="brick"
ANCHOR=(-96.05431375,44.92939740)
FOOTPRINTS=[
 {'gersId': 'd42ddbdd-8d4c-4766-8243-a3cad18e2092', 'version': 1, 'outline': [[-96.0541448, 44.9294485], [-96.0544807, 44.9294517], [-96.0544827, 44.9293463], [-96.0541468, 44.9293431], [-96.0541448, 44.9294485]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000e74fc01b770358c07b681f2bf8764640d8309e9c7c0358c0165bf745f8764640a8ac01a57c0358c04d94ced1f4764640b7cb2324770358c0b2a1f6b6f4764640e74fc01b770358c07b681f2bf8764640",-96.05431375,44.92939740)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(U0,U1,V0,V1,0,EAVE); s.box(U0,U1,V0,V1,EAVE,TOTAL,mat='wall')
    # STAGE2 openings/features
    Wf=((U0,V1),(U0,V0)); Nf=((U1,V1),(U0,V1)); Sf=((U0,V0),(U1,V0))
    s.win(Wf,0.5,1.8,0.2,3.0,'door')
    for t in (0.18,0.82): s.win(Wf,t,2.0,0.8,3.4); s.win(Wf,t,1.1,4.4,6.9)
    s.win(Wf,0.5,2.2,4.2,7.1,'arch')
    for t in (0.2,0.4,0.6,0.8): s.win(Nf,t,1.0,1.2,3.2); s.win(Nf,t,1.0,4.6,6.8); s.win(Sf,t,1.0,1.2,3.2); s.win(Sf,t,1.0,4.6,6.8)
    # STAGE3 materials/refinement
    for v in (V0+1.2,V1-1.2): s.column(U0-0.45,v,0,3.6,0.28,mat='trim')
    s.band(U0,U1,V0,V1,3.7,4.0,mat='trim',off=0.08); s.band(U0,U1,V0,V1,7.25,7.6,mat='trim',off=0.1)
    for i in range(7): s.box(U0-0.15,U0+0.15,V0+0.6+i*(D-1.2)/6-0.35,V0+0.6+i*(D-1.2)/6+0.35,TOTAL,TOTAL+0.45,mat='wall')
    s.box(U0-0.5,U0+0.1,(V0+V1)/2-2.2,(V0+V1)/2+2.2,3.55,3.85,mat='trim')
    s.steps(((U0,V1),(U0,V0)),0.5,w=2.6,top=0.35,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.6m/total 8.6m from nomination form, photo proportion and footprint scale.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
