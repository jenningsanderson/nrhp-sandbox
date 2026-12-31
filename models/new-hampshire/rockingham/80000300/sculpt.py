#!/usr/bin/env python3
"""Greeley House (80000300), E of East Kingston on NH 108, East Kingston.
Evidence read/viewed: NPS nomination Section 7 text + Photos PDF (cache-rockingham-6).
1718 two-and-one-half-story clapboard Georgian house, central chimney, five bays first story / three bays second on main facade, batten oak door with triangular pediment, shed-roofed saltbox rear addition with second-story gable on east rear roof, attached one-story gabled rear ell with exterior chimney, prominent at bend of Depot Road (NH108) north side. Photo: weathered clapboard, door right of center, large central chimney, saltbox profile at east gable.
MATCH: Chosen 8f15b10e score30.9 dist9.1m area171.3m2, only candidate within 100m; 12.3m five-bay width + saltbox depth + NE rear-ell notch converge with description. Below 34: assumptive, identity_held. All other candidates >120m.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 0deg from east.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="80000300"; NAME="Greeley House"; GERS="8f15b10e-0b87-4075-90ea-343b07b0538f"
ANG=0; EAVE=5.6; TOTAL=8.6
WALL=[0.58, 0.5, 0.42, 1]; ROOF=[0.32, 0.3, 0.29, 1]; ACCENT=[0.52, 0.42, 0.36, 1]; TEXTURE="clapboard"
ANCHOR=(-70.9946886,42.9217292)
FOOTPRINTS=[{'gersId': '8f15b10e-0b87-4075-90ea-343b07b0538f', 'version': 4, 'outline': [[-70.9946174, 42.9216416], [-70.9946147, 42.921785], [-70.9946844, 42.9217857], [-70.9946849, 42.9217594], [-70.9947639, 42.9217602], [-70.9947661, 42.9216431], [-70.9946174, 42.9216416]]}]
UVPTS=[(5.8, -9.68), (6.02, 6.17), (0.34, 6.25), (0.3, 3.34), (-6.14, 3.43), (-6.32, -9.51)]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("010300000001000000070000001542bdcfa7bf51c00a51195af8754540bc276ac4a7bf51c0c078060dfd754540d9f5c1e8a8bf51c0d2b5e512fd754540cdd4daeaa8bf51c0eae34636fc754540736f3436aabf51c091e0fc3cfc754540d9aa6e3faabf51c0c28aae66f87545401542bdcfa7bf51c00a51195af8754540",-70.9946886,42.9217292)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 3: materials/refinement (bands, chimneys, porches, steps).
    # Stage 5 saltbox rebuild: front slope eave->ridge, then ONE clean rear
    # plane ridge (v=-4.1,h=8.6) -> rear eave (v=3.4,h=3.2); no intersecting
    # shed/gable planes, end walls follow the saltbox profile exactly.
    s.walls(-6.3,6.0,-9.7,1.5,0,5.6,sides='S')  # main front (south) wall
    s.walls(-6.3,6.0,1.5,3.4,0,3.0,sides='N')  # saltbox rear wall
    for u in (-6.3,6.0):  # pentagon end walls under the two roof planes
        prof=[(-9.7,0.0),(3.4,0.0),(3.4,3.2),(-4.1,8.6),(-9.7,5.6)]
        for i in range(1,len(prof)-1):
            s.B.g.triangle('wall',P(s.T(u,prof[0][0]),prof[0][1]),P(s.T(u,prof[i][0]),prof[i][1]),P(s.T(u,prof[i+1][0]),prof[i+1][1]))
    s.B.roof_quad('roof',(s.T(-6.62,-10.02),5.45),(s.T(6.32,-10.02),5.45),(s.T(6.32,-4.1),8.6),(s.T(-6.62,-4.1),8.6))  # front slope
    s.B.roof_quad('roof',(s.T(6.32,-4.1),8.6),(s.T(-6.62,-4.1),8.6),(s.T(-6.62,3.72),3.0),(s.T(6.32,3.72),3.0))  # single rear saltbox plane
    s.walls(0.3,6.0,3.4,6.2,0,3.0)  # one-story gabled rear ell
    s.roof_gable(0.3,6.0,3.4,6.2,3.0,4.6,axis='v',over=0.28)
    F=((-6.3,-9.7),(6.0,-9.7))
    for t in (0.14,0.32,0.72,0.9): s.win(F,t,0.95,1.05,3.2)
    s.win(F,0.55,1.1,0.25,2.85,'door')
    for t in (0.2,0.55,0.88): s.win(F,t,0.95,3.85,5.35)
    for t in (0.3,0.65):
        s.win(((6.0,-9.7),(6.0,1.5)),t,0.9,1.05,3.1); s.win(((6.0,-9.7),(6.0,1.5)),t,0.9,3.85,5.3)
        s.win(((-6.3,1.5),(-6.3,-9.7)),t,0.9,1.05,3.1); s.win(((-6.3,1.5),(-6.3,-9.7)),t,0.9,3.85,5.3)
    s.win(((6.0,3.4),(6.0,6.2)),0.5,0.95,1.0,2.6)
    s.win(((0.3,3.4),(0.3,6.2)),0.5,0.95,0.25,2.6,'door')
    s.chimney(1.8,-3.6,6.8,9.7,1.35,mat='accent')  # large central chimney
    s.chimney(6.15,4.8,2.6,5.6,0.8,mat='accent')  # ell exterior chimney
    s.box(-0.15,1.05,-10.05,-9.65,2.95,3.3,mat='trim')  # door pediment mass (u offset to door)
    s.band(-6.3,6.0,-9.7,1.5,0,0.55,mat='accent',off=0.06)
    s.walls(3.0,4.2,1.2,2.6,3.2,4.9)  # second-story rear gable/dormer, east side, seated on rear plane
    s.roof_gable(3.0,4.2,1.2,2.6,4.9,5.5,axis='v',over=0.12)
    s.win(((3.0,2.6),(4.2,2.6)),0.5,0.7,3.7,4.7)
    s.steps(F,0.55,w=1.9,top=0.3,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 5.6m/total 8.6m from nomination form, documented dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
