#!/usr/bin/env python3
"""Johnson House (84003121), 503 Marvel Ave., Chandler.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-ok6-5). Two-story three-bay white clapboard Colonial Revival Johnson House 45x40ft, low hipped roof, gable over SE bay, veranda front+south five Tuscan columns, two-tier portico square balcony, two-story bays front-left and SW (photo).
MATCH: score 35.8 dist 4.2m; GERS 1f15a429-af7a-4c1c-a3e1-26e99cfaaf6c v2. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 0.0deg, rect u -9.61..7.8 v -6.82..8.27, front E.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="84003121"; NAME="Johnson House"; GERS="1f15a429-af7a-4c1c-a3e1-26e99cfaaf6c"
ANG=0.00; EAVE=6.8; TOTAL=9.2
U0=-9.61; U1=7.8; V0=-6.82; V1=8.27
WALL=[0.9, 0.87, 0.8, 1]; ROOF=[0.4, 0.38, 0.35, 1]; ACCENT=[0.32, 0.38, 0.42, 1]; TEXTURE="clapboard"
ANCHOR=(-96.88103204,35.70549688)
FOOTPRINTS=[{'gersId': '1f15a429-af7a-4c1c-a3e1-26e99cfaaf6c', 'version': 2, 'outline': [[-96.8809628, 35.7055717], [-96.8811383, 35.7055663], [-96.8811329, 35.705451], [-96.8810832, 35.7054526], [-96.8810824, 35.7054352], [-96.8809458, 35.7054394], [-96.8809501, 35.7055296], [-96.8809608, 35.7055292], [-96.8809628, 35.7055717]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000900000087bfcbb1613858c0d73d682c50da41403270e591643858c072d41bff4fda41407f3b3f7b643858c01af7e6374cda41408643caaa633858c068f052454cda414032456fa7633858c03eb95cb34bda41401c237e6a613858c0aa2798d64bda41401c3a877c613858c0132e3fcb4eda4140b64368a9613858c0c02fe4c74eda414087bfcbb1613858c0d73d682c50da4140",-96.88103204,35.70549688)
T,_th=uv_transform(ANG)
N=((U0,V1),(U1,V1)); S=((U1,V0),(U0,V0)); W=((U0,V1),(U0,V0)); E=((U1,V0),(U1,V1))
F,Bk,Lf,Rt=E,W,N,S
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.roof_hip(U0,U1,V0,V1,EAVE,TOTAL,min(U1-U0,V1-V0)*0.34,over=0.45)
    s.win(Lf,0.167,1.0,1.05,2.95); s.win(Lf,0.167,1.0,4.15,6.25)
    s.win(Lf,0.500,1.0,1.05,2.95); s.win(Lf,0.500,1.0,4.15,6.25)
    s.win(Lf,0.833,1.0,1.05,2.95); s.win(Lf,0.833,1.0,4.15,6.25)
    s.win(Rt,0.167,1.0,1.05,2.95); s.win(Rt,0.167,1.0,4.15,6.25)
    s.win(Rt,0.500,1.0,1.05,2.95); s.win(Rt,0.500,1.0,4.15,6.25)
    s.win(Rt,0.833,1.0,1.05,2.95); s.win(Rt,0.833,1.0,4.15,6.25)
    s.win(Bk,0.167,1.0,1.05,2.95); s.win(Bk,0.167,1.0,4.15,6.25)
    s.win(Bk,0.500,1.0,1.05,2.95); s.win(Bk,0.500,1.0,4.15,6.25)
    s.win(Bk,0.833,1.0,1.05,2.95); s.win(Bk,0.833,1.0,4.15,6.25)
    s.box(U1,U1+2.6,V0,V1,3.2,3.45,mat='roof'); s.box(U0,U1,V0-2.6,V0,3.2,3.45,mat='roof')
    for i in range(5):
     v=V0+0.8+i*(V1-V0-1.6)/4; s.column(U1+2.35,v,0,3.2,0.15,mat='trim')
    s.box(U1,U1+2.6,-2.3,2.3,6.45,6.72,mat='roof')
    for v in (-2.05,2.05): s.column(U1+2.35,v,3.45,6.45,0.16,mat='trim')
    s.rail(((U1+2.5,-2.3),(U1+2.5,2.3)),3.45,4.35,n=11)
    s.win(F,0.5,1.3,0.25,3.05,'door'); s.win(F,0.5,1.15,3.65,6.3,'door')
    s.box(U1-0.2,U1+1.7,V1-4.6,V1-0.8,0,6.5,mat='wall'); s.roof_gable(U1-0.2,U1+1.7,V1-4.6,V1-0.8,6.5,8.0,axis='u',over=0.25)
    s.chimney(-3.0,3.0,7.2,9.7,0.7,mat='wall')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.8m/total 9.2m from nomination form, photo proportion and footprint height 4.928104400634766.",photo_credit="NRHP nomination Text/Photos PDF (cache-ok6-5)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
