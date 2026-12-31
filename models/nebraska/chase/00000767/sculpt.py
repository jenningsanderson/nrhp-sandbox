#!/usr/bin/env python3
"""Balcony House (00000767), 1006 Court St., Imperial.
Evidence: Eclectic two-story frame building: 1880s rural school moved 1921, two-story east addition, glassed-in second-floor balconies completely surrounding historic school sheltering grade-level concrete porch; gabled asphalt-shingle roof, wood walls, concrete foundation; original 2/2 double-hung windows first floor, original school doors/vestibule on south facade. Photos 1-3 viewed: east gable main facade with full-width porch columns + continuous upper glass balcony band + sign, long south side likewise, plainer rear/north side.
MATCH: score 90.0 point-in-footprint, area 183.7m2, 15.7x12.2m; margin 63.2. Outline notch at SW is porch/balcony edge.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 0.0deg; model rect u -7.8..7.8, v -6.0..6.0 metres in that frame.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="00000767"; NAME="Balcony House"; GERS="1ec40794-9a91-474e-b6e2-d34819777724"
ANG=0.0; EAVE=6.5; TOTAL=9.1
U0,U1,V0,V1=-7.8,7.8,-6.0,6.0
WALL=[0.93, 0.91, 0.86, 1]; ROOF=[0.42, 0.4, 0.38, 1]; ACCENT=[0.25, 0.27, 0.3, 1]; TEXTURE="clapboard"
ANCHOR=(-101.64496833,40.52008603)
FOOTPRINTS=[{'gersId': '1ec40794-9a91-474e-b6e2-d34819777724', 'version': 2, 'outline': [[-101.6448734, 40.5200467], [-101.6448746, 40.5201569], [-101.645059, 40.5201558], [-101.6450579, 40.5200551], [-101.6449726, 40.5200556], [-101.6449725, 40.5200461], [-101.6448734, 40.5200467]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000007000000dcc3149b456959c04572e8e39042444059411da0456959c0f624558094424440643f8ba5486959c090e91a7794424440b121eea0486959c01b4f5f2a914244403bf4273b476959c0030d912e914244407094bc3a476959c0c8f4dfde90424440dcc3149b456959c04572e8e390424440",-101.64496833,40.52008603)
T,_th=uv_transform(ANG)
S=((U0,V0),(U1,V0)); N=((U1,V1),(U0,V1)); W=((U0,V1),(U0,V0)); E=((U1,V0),(U1,V1))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.roof_gable(U0,U1,V0,V1,EAVE,TOTAL,axis='u',over=0.4)
    # Stage 2: openings/features
    for i in range(7): s.win(E,0.1+i*0.133,1.15,3.9,5.9)
    for t in (0.22,0.5,0.78): s.win(E,t,1.0,1.1,2.9)
    s.win(E,0.5,1.2,0.25,2.8,'door')
    for i in range(9): s.win(S,0.08+i*0.105,1.15,3.9,5.9)
    for t in (0.18,0.38,0.62,0.82): s.win(S,t,1.0,1.1,2.9)
    s.win(S,0.5,1.3,0.25,2.8,'door')
    for i in range(6): s.win(N,0.12+i*0.15,1.0,3.9,5.9); s.win(N,0.12+i*0.15,1.0,1.1,2.9)
    for t in (0.3,0.7): s.win(W,t,1.0,3.9,5.9); s.win(W,t,1.0,1.1,2.9)
    # Stage 3: materials/refinement
    s.box(U0,U1,V0-0.05,V0+0.18,3.55,3.8,mat='trim')
    s.box(U1-0.18,U1+0.05,V0,V1,3.55,3.8,mat='trim')
    for i in range(7): s.column(U0+0.6+i*2.25,V0+0.15,0.25,3.55,0.13)
    for i in range(5): s.column(U1-0.15,V0+0.6+i*2.7,0.25,3.55,0.13)
    s.box(U0,U1,V0-0.25,V0+0.45,0,0.28,mat='accent')
    s.box(U1-0.45,U1+0.25,V0,V1,0,0.28,mat='accent')
    s.box(U1+0.05,U1+0.22,-1.4,1.4,0.7,2.0,mat='accent')
    s.steps(E,0.5,w=2.4,top=0.35,n=2)

    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.5m/total 9.1m from two-story form/photo; Overture height 6.07m approx eave.",photo_credit="NRHP nomination Text/Photos PDFs")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
