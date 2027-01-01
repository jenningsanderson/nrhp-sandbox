#!/usr/bin/env python3
"""Louisburg School (86001348), First St. at Third Ave., Louisburg, Minnesota.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (see README for text-only/not-digitized labels). 1911 two-story Victorian public school, soft brown brick, concrete trim, symmetrical main facade, rectangular woodframe bell tower at southeast corner with fishscale shingles, hipped roof, flagpole, rounded-arch belfry openings with balustrades, double-leaf entrance under fanlight in rounded arch with Public School panel, tall narrow segmental-arched 1/1 sash on main and six-bay sidewalls, dentilled cornice. Front south.
MATCH: score 23.1 dist 16.9m nearest by far (next 152.8m), 15.8x16.3m square school; assumptive nearest<=25m at First/Third, identity_held. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u east width 15.8m, v north depth 16.3m, rooted in Overture footprint bbox 15.8x16.3m.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="86001348"; NAME='Louisburg School'; GERS="a8b2cd54-766b-432c-bd5b-4ee2d39fd613"
ANG=0.0; EAVE=7.4; TOTAL=9.6; W=15.78; D=16.27
U0=-7.89; U1=7.89; V0=-8.14; V1=8.14
WALL=[0.62, 0.48, 0.36, 1]; ROOF=[0.35, 0.36, 0.38, 1]; ACCENT=[0.18, 0.2, 0.24, 1]; TEXTURE="brick"
ANCHOR=(-96.17132690,45.16836980)
FOOTPRINTS=[
 {'gersId': 'a8b2cd54-766b-432c-bd5b-4ee2d39fd613', 'version': 4, 'outline': [[-96.1712317, 45.1684434], [-96.1714274, 45.1684398], [-96.1714221, 45.1682962], [-96.1712264, 45.1682998], [-96.1712317, 45.1684434]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000500000077e2cd75f50a58c0101da78d8f954640da28a1aaf80a58c0222c746f8f954640f2536694f80a58c04285d9ba8a9546408e0d935ff50a58c030760cd98a95464077e2cd75f50a58c0101da78d8f954640",-96.17132690,45.16836980)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(U0,U1,V0,V1,0,EAVE); s.roof_hip(U0,U1,V0,V1,EAVE,TOTAL,5.5,over=0.4)
    s.box(U1-3.4,U1,V0,V0+3.4,0,11.2,mat='wall'); s.pyramid(U1-1.7,V0+1.7,2.05,2.05,11.2,13.4)
    # STAGE2 openings/features
    Sf=((U0,V0),(U1,V0)); Nf=((U1,V1),(U0,V1)); Ef=((U1,V0),(U1,V1)); Wf=((U0,V1),(U0,V0))
    s.win(Sf,0.42,2.2,0.5,3.6,'arch')
    for t in (0.14,0.28,0.58,0.72): s.win(Sf,t,0.95,1.2,3.5,'arch'); s.win(Sf,t,0.95,4.6,6.9,'arch')
    for f in (Ef,Wf):
     for i in range(6):
      t=(i+0.5)/6; s.win(f,t,0.9,1.2,3.5,'arch'); s.win(f,t,0.9,4.6,6.9,'arch')
    for t in (0.2,0.4,0.6,0.8): s.win(Nf,t,0.95,1.2,3.5,'arch'); s.win(Nf,t,0.95,4.6,6.9,'arch')
    s.win(((U1-3.4,V0),(U1,V0)),0.5,1.5,8.6,10.8,'arch')
    # STAGE3 materials/refinement
    s.band(U0,U1,V0,V1,7.0,7.35,mat='trim',off=0.09)
    s.box(U0+W*0.42-1.6,U0+W*0.42+1.6,V0-0.12,V0+0.05,3.75,4.15,mat='trim')
    s.column(U1-1.7,V0+1.7,13.4,15.0,0.05,mat='trim')
    s.steps(((U0,V0),(U1,V0)),0.42,w=3.0,top=0.55,n=4)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.4m/total 9.6m from nomination form, photo proportion and footprint scale.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
