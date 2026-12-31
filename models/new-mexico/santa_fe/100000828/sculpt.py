#!/usr/bin/env python3
"""Meem, John Gaw and Faith Bemis, House (100000828), 3707 Old Santa Fe Trail, Santa Fe.
Evidence read/viewed: Territorial Revival, 8,900sqft U-shaped house with short NE panhandle around terraced lawn, two-story core wing at southeast, separate bedroom/apartment wings attached by portales, uphill service/garage wing, adobe/stone/clay walls, flat asphalt/gravel roofs, blue doors in photos, stone masses. Text-embedded photos viewed (portal, garage wing, lawn facade, blue-door wing); Photos PDF not digitized.
MATCH: REASSIGNED by name/size: top candidate 815e56e5 (92m2 fragment, 4.0m, score 66.0, polygon-overlap) rejected as one wing fragment; chosen third 4210fa8f named 'John Gaw and Faith Bemis Meem House' (name-sim 0.86), 844m2, 45.1m, polygon-overlap 1.00, U-plan matching 8,900sqft. Anchor unverified.
Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 59.8m at 74deg, v depth 39.8m, centre offset (8.7,3.4) from anchor; front/entry side per door spec.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF='100000828'; NAME='Meem, John Gaw and Faith Bemis, House'; GERS='4210fa8f-8b2d-4268-84a0-e1ebde8b6cfa'
ANG=74; EAVE=6.4; TOTAL=7.0; W=59.8; D=39.8; CU=8.7; CV=3.4
WALL=[0.78, 0.6, 0.46, 1]; ROOF=[0.68, 0.6, 0.5, 1]; ACCENT=[0.18, 0.3, 0.55, 1]; TEXTURE='stucco'
ANCHOR=(-105.91925079565218,35.666958952173914)
FOOTPRINTS=[
 {'gersId': '4210fa8f-8b2d-4268-84a0-e1ebde8b6cfa', 'version': 2, 'outline': [[-105.9190378, 35.6672844], [-105.9191018, 35.6673054], [-105.919229, 35.6670495], [-105.9193951, 35.667104], [-105.9194129, 35.667068], [-105.919456, 35.6670821], [-105.9195727, 35.6668475], [-105.9195135, 35.666828], [-105.9194078, 35.6670407], [-105.9192407, 35.6669859], [-105.9192718, 35.6669234], [-105.9192418, 35.6669136], [-105.9193133, 35.6667655], [-105.9192585, 35.6667435], [-105.9192404, 35.6667834], [-105.9191334, 35.6667484], [-105.9190887, 35.6668383], [-105.9191431, 35.6668562], [-105.9191257, 35.6668912], [-105.9191605, 35.6669027], [-105.9191215, 35.6669812], [-105.9191792, 35.6670001], [-105.9191231, 35.6671129], [-105.9190378, 35.6672844]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('010300000001000000180000006bb2eb83d17a5ac0c490419369d54140772c5b90d27a5ac0dbb86a436ad541403a22dfa5d47a5ac015a8c5e061d5414092a68b5ed77a5ac0f183f3a963d54140504134a9d77a5ac0a41af67b62d541401a87fa5dd87a5ac09e9f3df262d54140d8327447da7a5ac0aef545425bd54140c0ae264fd97a5ac04f07b29e5ad54140fd2bd093d77a5ac0ecccf39661d54140bde9f1d6d47a5ac052b241cb5fd54140a5486359d57a5ac0f4f7f7be5dd541406f078fdbd47a5ac0faa0c26c5dd54140c8917307d67a5ac0f04c689258d541407b849a21d57a5ac009a9dbd957d541405ecaafd5d47a5ac00242902859d54140536ae514d37a5ac08654f60258d54140e2276959d27a5ac0311c19f55ad5414005b6943dd37a5ac04211418b5bd54140709a99f4d27a5ac0bffedab05cd541409ad18f86d37a5ac09b0e53115dd541403be3fbe2d27a5ac0ff85d4a35fd5414076cafed4d37a5ac0e1f65f4260d54140e1dfb1e9d27a5ac0af1e9cf463d541406bb2eb83d17a5ac0c490419369d54140',-105.91925079565218,35.666958952173914)
T,_th=uv_transform(ANG)
U0,U1,V0,V1=CU-W/2,CU+W/2,CV-D/2,CV+D/2; OU,OV=CU,CV
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing - U-plan wings around lawn court, two-story SE core
    s.walls(U0+W*0.55,U0+W*1.0,V0+D*0.0,V0+D*0.45,0,6.4); s.box(U0+W*0.55-0.12,U0+W*1.0+0.12,V0+D*0.0-0.12,V0+D*0.45+0.12,6.12,6.62,mat='roof')  # flat roof/parapet cap
    s.walls(U0+W*0.0,U0+W*0.35,V0+D*0.0,V0+D*1.0,0,3.6); s.box(U0+W*0.0-0.12,U0+W*0.35+0.12,V0+D*0.0-0.12,V0+D*1.0+0.12,3.3200000000000003,3.8200000000000003,mat='roof')  # flat roof/parapet cap
    s.walls(U0+W*0.0,U0+W*1.0,V0+D*0.72,V0+D*1.0,0,3.6); s.box(U0+W*0.0-0.12,U0+W*1.0+0.12,V0+D*0.72-0.12,V0+D*1.0+0.12,3.3200000000000003,3.8200000000000003,mat='roof')  # flat roof/parapet cap
    s.walls(U0+W*0.65,U0+W*1.0,V0+D*0.45,V0+D*1.0,0,3.8); s.box(U0+W*0.65-0.12,U0+W*1.0+0.12,V0+D*0.45-0.12,V0+D*1.0+0.12,3.5199999999999996,4.02,mat='roof')  # flat roof/parapet cap
    # Stage 2: openings/features - Casements and blue doors both floors of core
    for t in (0.062, 0.188, 0.312, 0.438, 0.562, 0.688, 0.812, 0.938): s.win(F,t,1.05,1.1,2.8,'rect')
    for t in (0.062, 0.188, 0.312, 0.438, 0.688, 0.812, 0.938): s.win(Bk,t,1.05,1.1,2.8,'rect')
    for t in (0.062, 0.188, 0.312, 0.438): s.win(Bk,t,1.05,4.0,5.7,'rect')
    for t in (0.062, 0.188, 0.312, 0.688, 0.812, 0.938): s.win(Lf,t,1.05,1.1,2.8,'rect')
    for t in (0.083, 0.25, 0.417, 0.583, 0.75, 0.917): s.win(Rt,t,1.05,1.1,2.8,'rect')
    for t in (0.583, 0.75, 0.917): s.win(Rt,t,1.05,4.0,5.7,'rect')
    s.win(Lf,0.5,1.4,0.15,3.15,'door')  # principal entry
    # Stage 3: materials/refinement - Portal posts/roof, chimneys
    s.chimney(U0+W*0.75,V0+D*0.25,6.300000000000001,7.4,0.72,mat='wall')
    s.chimney(U0+W*0.2,V0+D*0.8,3.4,4.5,0.72,mat='wall')
    # (stage 5: detached lawn portal strip removed; portale links rebuilt on courtyard faces below)

    # Stage 5: portale links between wings at scale, denser regular openings.
    # Inner courtyard faces: west wing east face u=.35W, north wing south v=.72D, east wing west u=.65W.
    s.box(U0+W*0.35,U0+W*0.65,V0+D*0.6,V0+D*0.72,3.0,3.3,mat='roof')  # portale roof linking wings across court head
    for i in range(6): s.column(U0+W*(0.37+i*0.052),V0+D*0.63,0,3.0,0.18,mat='accent')  # link posts
    s.box(U0+W*0.35,U0+W*0.45,V0+D*0.12,V0+D*0.6,2.95,3.25,mat='roof')  # west inner portale strip, attached
    for i in range(5): s.column(U0+W*0.43,V0+D*(0.16+i*0.1),0,2.95,0.17,mat='accent')
    s.box(U0+W*0.55,U0+W*0.65,V0+D*0.45,V0+D*0.72,2.95,3.25,mat='roof')  # east inner portale strip, attached
    for i in range(3): s.column(U0+W*0.57,V0+D*(0.5+i*0.09),0,2.95,0.17,mat='accent')
    for t in (0.15,0.35,0.55,0.75,0.92): s.win(((U0+W*0.35,V0+D*0.05),(U0+W*0.35,V0+D*0.95)),t,1.15,1.05,2.85,'rect',mat='trim')  # courtyard casements, west wing
    for t in (0.2,0.45,0.7): s.win(((U0+W*0.65,V0+D*0.45),(U0+W*0.65,V0+D*0.98)),t,1.15,1.05,2.85,'rect',mat='trim')  # courtyard casements, east wing
    for t in (0.25,0.5,0.75): s.win(((U0+W*0.55,V0+D*0.0),(U0+W*1.0,V0+D*0.0)),t,1.2,1.1,2.9,'rect',mat='trim')  # SE core ground casements
    s.box(U0+W*0.35,U0+W*0.65,V0+D*0.45,V0+D*0.6,0,0.18,mat='trim')  # terraced lawn court slab
    s.band(U0+W*0.55,U1,V0,V0+D*0.45,6.05,6.42,mat='accent',off=0.1)  # stone/parapet band, two-story core
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Two-story core / one-story wings from Section 7; no Overture height.',photo_credit='NRHP nomination Text/Photos PDFs (see README)')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))  # stage 5: explicit baseColorFactor on every material
if __name__=="__main__":
    main()
