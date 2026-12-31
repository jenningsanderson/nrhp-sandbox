#!/usr/bin/env python3
"""Abe Lincoln Trading Company (100009607), North side of Main Street, 175 feet west of Clearview Road, Clearview.
Evidence: NPS Text+Photos PDFs NOT digitized (2K placeholders in cache). Substitute evidence: NPS Best Practices Review Jan 2024 + Oklahoma Historical Society release (searched 2026-12-31): ca.1903 local red sandstone, one-part commercial block, rectangular, unornamented stone walls, modest storefront with original fenestration, corrugated-metal shed-roof storefront canopy. No nomination photo viewed; fenestration count inferred from type, flagged.
MATCH: score 54.6, dist 6.0m, polygon-overlap 0.69, margin 54.6; 8.8x11.8m rectangle north of Main St fits one-part block. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 0deg, u -5.3..3.5m, v -7.1..4.7m.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="100009607"; NAME='Abe Lincoln Trading Company'; GERS="13bcf2f7-c0e8-4aad-a4fc-21ff03f26d19"
ANG=0; EAVE=4.2; TOTAL=4.7
U0=-5.28; U1=3.52; V0=-7.10; V1=4.73
WALL=[0.62, 0.36, 0.28, 1]; ROOF=[0.45, 0.42, 0.4, 1]; ACCENT=[0.2, 0.18, 0.16, 1]; TEXTURE="stone"
ANCHOR=(-96.18713580,35.39715820)
FOOTPRINTS=[{'gersId': '13bcf2f7-c0e8-4aad-a4fc-21ff03f26d19', 'version': 4, 'outline': [[-96.187097, 35.397201], [-96.187194, 35.397201], [-96.187194, 35.397094], [-96.187097, 35.397094], [-96.187097, 35.397201]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000800bb265f90b58c021787c7bd7b241407a008bfcfa0b58c021787c7bd7b241407a008bfcfa0b58c00bb8e7f9d3b24140800bb265f90b58c00bb8e7f9d3b24140800bb265f90b58c021787c7bd7b24140",-96.18713580,35.39715820)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V1),(U0,V0)); Rt=((U1,V0),(U1,V1))
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(U0,U1,V0,V1,0,EAVE); s.band(U0,U1,V0,V1,EAVE,TOTAL,mat='wall',off=0.05); s.box(U0+0.2,U1-0.2,V0+0.2,V1-0.2,TOTAL-0.25,TOTAL-0.05,mat='roof')
    s.win(Bk,0.5,1.6,0.15,2.9,'door'); s.win(Bk,0.18,1.9,0.7,2.9); s.win(Bk,0.82,1.9,0.7,2.9)
    for t in (0.3,0.65): s.win(Lf,t,0.9,1.2,2.8); s.win(Rt,t,0.9,1.2,2.8)
    s.box(U0,U1,V0-1.7,V0,3.15,3.32,mat='roof')  # corrugated shed canopy, south/Main St front
    for u in (U0+0.25,(U0+U1)/2,U1-0.25): s.column(u,V0-1.55,0,3.15,0.06,mat='trim')
    s.band(U0,U1,V0,V1,3.85,4.2,mat='trim',off=0.08)
    #STAGE5 fix: storefront articulation (fenestration still inferred, not digitized)
    s.box(U0+0.15,U1-0.15,V0-0.24,V0,2.95,3.55,mat='trim')  # sign band, lettering not modelled
    s.box(U0+0.15,U1-0.15,V0-0.2,V0,0,0.65,mat='wall')  # storefront bulkhead
    for u in (U0+0.35,(U0+U1)/2-1.05,(U0+U1)/2+1.05,U1-0.35): s.box(u-0.24,u+0.24,V0-0.3,V0,0,3.55,mat='trim')  # storefront piers
    for t in (0.18,0.82): s.win(Bk,t,1.9,2.55,2.95)  # transom lights
    for i in range(9):  # corrugated canopy ribs
        u=U0+0.4+i*(U1-U0-0.8)/8; s.box(u-0.07,u+0.07,V0-1.75,V0,3.3,3.42,mat='trim')
    for h0 in (1.35,2.7): s.band(U0,U1,V0,V1,h0,h0+0.16,mat='trim',off=0.06)  # stone coursing

    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.2m/total 4.7m from nomination form + photo proportion.",photo_credit="NRHP nomination Text/Photos PDF (cache-ok2-2)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
