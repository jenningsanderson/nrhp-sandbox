#!/usr/bin/env python3
"""Amphlett Brothers Drug and Jewelry Store (82003669), Evans and Coblake Aves., Apache.
Evidence read/viewed: 1902-08 Amphlett Brothers Drug and Jewelry Store, two-story load-bearing brick, 2 bays wide (north Evans front) x 5 bays long (west Coblake elevation), flat built-up roof, corbelled cornice and indented-panel parapet, recessed 45-degree corner doorway behind cast-iron corner post at NW, storefront+clerestory wrapping corner, sheet-metal corner turret with conical shingled cap and finial/flagpole, four projecting sheet-metal bay windows upstairs west with alternating arched sash windows, south one-bay storefront with metal awning, horizontal awning over north storefront. Photos 1-5 viewed.
MATCH: score 90.0 point-in-footprint but outline merged with adjacent buildings (480m2 vs ~237m2 documented); modelled 7.8x30.6m documented building aligned to outline north/west edges, turret NW, merged mass flagged not sculpted. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 2.8deg from east, u -9.2..-1.4m, v -9.3..21.3m.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="82003669"; NAME="Amphlett Brothers Drug and Jewelry Store"; GERS="78e98cf9-42a0-4181-8aa0-a6dfcb4de7c2"
ANG=2.8; EAVE=7.4; TOTAL=11.2; U0,U1=-9.2,-1.4; V0,V1=-9.3,21.3
WALL=[0.5, 0.28, 0.22, 1]; ROOF=[0.4, 0.4, 0.42, 1]; ACCENT=[0.18, 0.2, 0.22, 1]; TEXTURE="brick"
ANCHOR=(-98.36555762,34.89316248)
FOOTPRINTS=[{'gersId': '78e98cf9-42a0-4181-8aa0-a6dfcb4de7c2', 'version': 4, 'outline': [[-98.3655111, 34.8933571], [-98.3656696, 34.8933412], [-98.3656152, 34.892977], [-98.3655216, 34.8929864], [-98.3655466, 34.8931533], [-98.3654816, 34.8931599], [-98.3655111, 34.8933571]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000007000000cd34ab88649758c020138486597241400d497721679758c0af15230159724140e9ba4b3d669758c0448a01124d724140d27eb5b4649758c0eae2db604d7241407f0a911d659758c041e8ead8527241408bd2ef0c649758c0a04c481053724140cd34ab88649758c02013848659724140",-98.36555762,34.89316248)
T,_th=uv_transform(ANG)
N=((U0,V1),(U1,V1)); S=((U1,V0),(U0,V0)); E=((U1,V0),(U1,V1)); Wd=((U0,V1),(U0,V0))

def build():
    s=UVSculptor(PTS,T,_th)

    # Stage 1: massing - documented 2x5 bay brick block at NW of merged outline
    s.walls(U0,U1,V0,V1,0,7.4)
    s.box(U0,U1,V0,V1,7.4,7.58,mat='roof')
    s.cyl(U0+0.5,V1-0.5,1.25,3.4,8.3,mat='trim',seg=12)  # sheet-metal corner turret
    s.cone(U0+0.5,V1-0.5,1.5,8.3,10.6,seg=12)            # conical cap
    # Stage 2: storefronts and upper windows
    s.win(N,0.38,3.6,0.25,3.1)                           # north storefront
    s.win(N,0.38,3.6,3.25,3.95)                          # clerestory band
    s.win(N,0.85,1.1,0.15,2.9,'door')                    # second-floor entry, east end north
    s.win(N,0.30,1.0,4.6,6.8); s.win(N,0.68,1.0,4.6,6.8)
    s.win(Wd,0.90,3.4,0.25,3.1)                          # west corner storefront wrap
    s.win(Wd,0.10,2.6,0.25,3.1)                          # south one-bay storefront
    s.win(Wd,0.10,1.1,0.15,2.9,'door')
    for t in (0.24,0.44,0.64,0.84):
        s.win(Wd,t,1.0,4.6,6.8,'arch')                   # alternating arched sash (bays added stage 3)
    for t in (0.25,0.55,0.85):
        s.win(E,t,1.0,4.6,6.8)
    # Stage 3: projecting bay windows, awnings, parapet/cornice, turret glazing/finial
    for v in (-3.2,2.9,9.0,15.1):
        s.box(U0-0.85,U0,v-1.15,v+1.15,4.15,7.0,mat='trim')          # sheet-metal bay
        s.win(((U0-0.85,v-1.15),(U0-0.85,v+1.15)),0.5,1.7,4.6,6.7)
        s.box(U0-1.0,U0,v-1.3,v+1.3,7.0,7.22,mat='roof')             # bay cornice
    s.box(-8.9,-3.4,V1,V1+1.15,3.05,3.28,mat='roof')     # north awning
    s.box(U0-1.15,U0,-8.6,-4.6,3.05,3.28,mat='roof')     # south storefront awning
    s.band(U0,U1,V0,V1,6.95,7.42,mat='wall',off=0.20)    # corbelled cornice/parapet
    s.band(U0,U1,V0,V1,7.42,7.72,mat='trim',off=0.10)    # coping
    s.cyl(U0+0.5,V1-0.5,1.08,4.3,6.9,mat='accent',seg=12)  # turret glazing
    s.column(U0+0.5,V1-0.5,10.6,12.4,0.045,mat='accent')    # finial/flagpole
    s.column(U0+0.25,V1-0.25,0,3.4,0.11,mat='accent')       # cast-iron corner post

    # stage5 fix (judge: four projecting bays, storefront/clerestory wrap + awnings absent on visible elevations)
    for v in (-3.2,2.9,9.0,15.1):
        s.box(U0-1.2,U0,v-1.4,v+1.4,3.95,7.05,mat='trim')
        s.win(((U0-1.32,v-1.4),(U0-1.32,v+1.4)),0.5,2.05,4.45,6.8,'arch')
        s.win(((U0-1.2,v-1.52),(U0,v-1.52)),0.5,0.85,4.45,6.7)
        s.win(((U0,v+1.52),(U0-1.2,v+1.52)),0.5,0.85,4.45,6.7)
        s.box(U0-1.4,U0+0.1,v-1.6,v+1.6,7.05,7.35,mat='roof')
        s.box(U0-1.25,U0,v-1.45,v+1.45,3.7,3.98,mat='roof')
    N5=((U0,V1+0.14),(U1,V1+0.14)); W5=((U0-0.14,V1),(U0-0.14,V0))
    s.win(N5,0.36,4.1,0.18,3.2); s.win(N5,0.36,4.1,3.28,4.05)
    s.win(W5,0.9,3.9,0.18,3.2); s.win(W5,0.9,3.9,3.28,4.05)
    s.win(W5,0.1,3.0,0.18,3.2); s.win(W5,0.1,3.0,3.28,3.95)
    s.box(-9.2,-3.2,V1,V1+1.55,3.0,3.32,mat='roof')
    s.box(U0-1.55,U0,-9.3,18.5,3.0,3.32,mat='roof')
    for u in (-8.8,-6.2,-3.6): s.column(u,V1+1.4,0,3.0,0.07,mat='accent')
    for v in (-8.5,0,8,17.8): s.column(U0-1.4,v,0,3.0,0.07,mat='accent')

    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.4m/total 11.2m from nomination description + photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
