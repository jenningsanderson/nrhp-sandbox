#!/usr/bin/env python3
"""Lakeport Plantation (74000466), About 3 mi. SE of Shives, off AR 142, Shives.
Evidence: c.1850 two-story cypress-frame Classical plantation house, five-bay main block approx 60ft across x 40ft deep excluding rear ell (original double kitchens), two-story portico with triangular pediment gable and centered rose window dominating three of five bays, low-pitched hip roof, weathered clapboard, wide plain entablature with boxed cornice, floor-to-ceiling ~12ft 15-light windows on entry facade, other windows 12-light, ceiling heights ~16ft/14ft, two brick outbuildings (not modelled), former two-story side porch no longer intact.
MATCH: Chosen score 115.0 point-in-footprint, exact name 'Lakeport Plantation', area 527.9m2 complex outline including portico/rear ell; modelled documented 18.3x12.2m main block + portico + rear ell within it.
Frame: u along front facade at 201.5deg, front at +v, W=18.3m D=12.2m.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="74000466"; NAME="Lakeport Plantation"; GERS="8d0356cd-5f52-48c1-84d3-bcc6c816658b"
ANG=201.5; EAVE=10.4; TOTAL=12.4; W=18.3; D=12.2
U0=-9.15; U1=9.15; V0=-6.1; V1=6.1
WALL=[0.82, 0.79, 0.72, 1]; ROOF=[0.36, 0.34, 0.32, 1]; ACCENT=[0.3, 0.32, 0.3, 1]; TEXTURE="clapboard"
ANCHOR=(-91.1554702,33.25688777)
FOOTPRINTS=[
 {'gersId': '8d0356cd-5f52-48c1-84d3-bcc6c816658b', 'version': 4, 'outline': [[-91.1552868, 33.256915], [-91.1553142, 33.2569658], [-91.1553389, 33.2569547], [-91.1553522, 33.2569836], [-91.1554133, 33.2569614], [-91.1554248, 33.2569843], [-91.1555867, 33.2569303], [-91.1555955, 33.2569436], [-91.1556752, 33.2569185], [-91.1556619, 33.2569015], [-91.1556858, 33.2568911], [-91.1556619, 33.2568386], [-91.1556318, 33.2568482], [-91.1556185, 33.2568216], [-91.1554964, 33.2568689], [-91.155454, 33.2567846], [-91.1554239, 33.2567949], [-91.1554159, 33.2567809], [-91.1552779, 33.2568267], [-91.1552956, 33.2568585], [-91.1552629, 33.2568704], [-91.1552868, 33.256915]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000001600000008e00b38f0c956c0096d3997e2a04040af66f8aaf0c956c062985d41e4a04040fcd29112f1c956c0d98640e4e3a0404025975a4af1c956c0decdaed6e4a040404337a04af2c956c0cdaa741ce4a04040313fdc7af2c956c0f00a8edce4a04040530ceb21f5c956c0fdec9117e3a04040e8f9d346f5c956c050752387e3a0404017331d95f6c956c0629e95b4e2a04040ed6e545df6c956c08c65fa25e2a04040e7dc92c1f6c956c01591bccee1a04040ed6e545df6c956c0dbac5516e0a04040edcd14dff5c956c0ab84dd66e0a04040c4094ca7f5c956c00574ba87dfa0404054292ca7f3c956c0046e8214e1a04040138255f5f2c956c0e88e5951dea0404013e11577f2c956c0caa3c0a7dea04040d1f18755f2c956c065de4f32dea04040a992b712f0c956c0ab9e82b2dfa040409dcdf45cf0c956c08d9944bde0a040400e72cdd3efc956c0bca71721e1a0404008e00b38f0c956c0096d3997e2a04040",-91.1554702,33.25688777)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Massing

    s.walls(U0,U1,V0,V1,0,EAVE)
    s.roof_hip(U0,U1,V0,V1,EAVE,TOTAL,inset=4.5,over=0.4)
    s.box(-5.5,5.5,V1,V1+3.2,0,0.5,mat='trim')  # portico deck
    s.box(-5.5,5.5,V1,V1+3.2,5.35,5.6,mat='trim')  # portico mid entablature
    s.roof_gable(-5.5,5.5,V1,V1+3.2,10.4,12.2,axis='v',over=0.3)  # pediment gable
    s.walls(-4.5,4.5,V0-6.0,V0,0,6.4)  # rear kitchen ell
    s.roof_hip(-4.5,4.5,V0-6.0,V0,6.4,8.2,inset=3.0,over=0.3)
    # Openings/features

    s.win(F,0.5,1.8,0.3,4.2,'door'); s.win(F,0.5,1.5,5.8,9.6,'door')
    for t in (0.1,0.3,0.7,0.9):
        s.win(F,t,1.3,0.6,4.4); s.win(F,t,1.3,5.9,9.7)
    for seg in (Lf,Rt):
        for t in (0.25,0.5,0.75):
            s.win(seg,t,1.2,0.8,4.2); s.win(seg,t,1.2,6.0,9.5)
    for t in (0.3,0.7):
        s.win(Bk,t,1.2,0.8,4.2); s.win(Bk,t,1.2,6.0,9.5)
    # Materials/refinement

    for u in (-5.2,-1.75,1.75,5.2):
        s.column(u,V1+3.0,0.5,10.4,0.22)
    s.win(((-5.5,V1+3.2),(5.5,V1+3.2)),0.5,1.1,10.65,11.55,'disc')  # rose window in pediment
    s.band(U0,U1,V0,V1,9.9,10.4,mat='trim',off=0.12)  # wide entablature/boxed cornice
    s.chimney(-6.5,0,9.5,12.6,0.9); s.chimney(6.5,0,9.5,12.6,0.9)  # interior chimneys inferred, flagged
    s.steps(F,0.5,w=3.4,top=0.5,n=3)

    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 10.4m/total 12.4m from nomination form, story count and photo proportion; Overture height used only as sanity check where noted.",photo_credit="NRHP nomination Text PDF (Photos PDF placeholder/not separately digitized)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
