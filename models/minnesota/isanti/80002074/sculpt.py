#!/usr/bin/env python3
"""Isanti County Courthouse (80002074), 237 2nd Ave., SW, Cambridge, Minnesota.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (see README for text-only/not-digitized labels). 1887 two-story brick-veneered courthouse, rectangular with projecting north entrance pavilion, high steep mansard-like pavilion roof with small triangular dormers on exposed sides, dark grey slate roofs, three bays across/four deep, tall paired windows with stone sills, decorative brick belt courses between floors and under eaves, classical brick doorway with buff stone slab, lamp posts flanking entry (photo). Front north.
MATCH: score 90.0 point-in-footprint, margin 57.3; L footprint main 17.5x21.8m plus north pavilion fits. Identity confident. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u east width 17.8m, v north depth 27.4m, rooted in Overture footprint bbox 17.8x27.4m.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="80002074"; NAME='Isanti County Courthouse'; GERS="bc61d58a-6cd2-43a1-8714-18159a1cc7d4"
ANG=0.0; EAVE=7.2; TOTAL=9.4; W=17.81; D=27.45
U0=-8.75; U1=9.07; V0=-17.96; V1=9.49
WALL=[0.48, 0.26, 0.2, 1]; ROOF=[0.3, 0.32, 0.36, 1]; ACCENT=[0.18, 0.2, 0.24, 1]; TEXTURE="brick"
ANCHOR=(-93.22631915,45.57137557)
FOOTPRINTS=[
 {'gersId': 'bc61d58a-6cd2-43a1-8714-18159a1cc7d4', 'version': 2, 'outline': [[-93.2262713, 45.5714614], [-93.2263726, 45.5714598], [-93.2263712, 45.5714141], [-93.2264314, 45.5714131], [-93.2264249, 45.5712131], [-93.2262028, 45.5712166], [-93.2262092, 45.5714137], [-93.2262698, 45.5714128], [-93.2262713, 45.5714614]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000090000007f619e3a7b4e57c093f6aba525c94640796d80e37c4e57c046fd3f9825c946406730a1dd7c4e57c094fce31824c94640667220da7d4e57c0c480801024c946400120ddbe7d4e57c0fdc5c7821dc94640df104f1b7a4e57c056f723a01dc946407a0327367a4e57c041fe881524c94640a3c453347b4e57c00542fc0d24c946407f619e3a7b4e57c093f6aba525c94640",-93.22631915,45.57137557)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(U0,U1,V0,V1-5.3,0,EAVE); s.roof_hip(U0,U1,V0,V1-5.3,EAVE,TOTAL,6.0,over=0.4)
    s.walls(-4.0,4.0,V1-5.3,V1,0,EAVE); s.pyramid(0,V1-2.65,4.45,3.05,EAVE,12.6)
    # STAGE2 openings/features
    Nf=((-4.0,V1),(4.0,V1)); Ef=((U1,V0),(U1,V1-5.3)); Wf=((U0,V1-5.3),(U0,V0)); Sf=((U0,V0),(U1,V0))
    s.win(Nf,0.5,1.7,0.2,3.0,'door'); s.win(Nf,0.5,1.35,4.0,6.6)
    for f in (Ef,Wf):
     for t in (0.18,0.42,0.66,0.88): s.win(f,t,1.35,1.1,3.4); s.win(f,t,1.35,4.2,6.7)
    for t in (0.25,0.5,0.75): s.win(Sf,t,1.35,1.1,3.4); s.win(Sf,t,1.35,4.2,6.7)
    # STAGE3 materials/refinement
    s.band(U0,U1,V0,V1-5.3,3.65,3.95,mat='trim',off=0.08); s.band(U0,U1,V0,V1-5.3,6.85,7.15,mat='trim',off=0.09)
    s.box(-1.9,1.9,V1-0.05,V1+0.14,3.25,3.75,mat='trim')
    for u in (-2.8,2.8): s.column(u,V1+0.9,0,2.6,0.07,mat='accent')
    s.dormer(0,V1-0.7,'N',8.3,w=1.1,h=1.2,depth=1.2)
    s.steps(Nf,0.5,w=2.4,top=0.35,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.2m/total 9.4m from nomination form, photo proportion and footprint scale.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
