#!/usr/bin/env python3
"""Nye County Mercantile Company Building (147 Main St., Tonopah).
Evidence: 1905 two-story concrete-block commercial, strictly symmetrical facade, broad metal cornice modillions/dentils/moulded frieze, 2nd-level evenly placed alternating paired/independent double-hung, three Doric cast-iron columns defining four storefront bays (stair entry, double-door storeroom entry, two 2-part storefronts), enclosed toplights (survey+photo looking west viewed).
MATCH: Overlapping duplicate outlines 253/358/628m2 all ~13m; chosen middle 358m2 25.2x15.8m assumptive, anchor unverified.
Frame u at -161.17 deg from east (footprint long edge), v 90 deg CCW; anchor =
footprint ring vertex-mean, never the NRHP point. Explicit dimensions
U -15.47..9.74 m, V -7.15..8.66 m from the Overture footprint extents in that
frame; unseen elevations follow the documented bay rhythm. No procedural
generator; form/features hand-specified from nomination text/photos."""
import math, sys
from pathlib import Path
REF="82003239"; NAME='Nye County Mercantile Company Building'; GERS="1ff73ec9-5168-429c-adac-3c96a92a813c"
ANG=-161.17; EAVE=7.8; TOTAL=8.8
U0,U1,V0,V1=-15.47,9.74,-7.15,8.66
WALL=[0.7, 0.64, 0.56, 1]; ROOF=[0.4, 0.38, 0.36, 1]; ACCENT=[0.16, 0.2, 0.24, 1]; TEXTURE="ashlar"
ANCHOR=(-117.23153075, 38.06857371666667)
FOOTPRINTS=[
 {'gersId': '1ff73ec9-5168-429c-adac-3c96a92a813c', 'version': 1, 'outline': [[-117.2313329, 38.068546], [-117.23139, 38.0686801], [-117.2316623, 38.0686065], [-117.2316411, 38.0685576], [-117.2315978, 38.0685692], [-117.2315604, 38.0684829], [-117.2313329, 38.068546]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000700000049ff8128ce4e5dc0c422861dc6084340c6a70018cf4e5dc069b16f82ca084340d58d1c8ed34e5dc082e50819c8084340353a3135d34e5dc035f2d47ec6084340d634947fd24e5dc0a6c123e0c60843401e43b6e2d14e5dc0e9ea330cc408434049ff8128ce4e5dc0c422861dc6084340",-117.23153075,38.06857371666667)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    F=((U0,V0),(U1,V0)); B=((U1,V1),(U0,V1)); L=((U0,V1),(U0,V0)); R=((U1,V0),(U1,V1))
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    # stage 1: footprint lock + massing
    s.walls(U0,U1,V0,V1,0,EAVE); s.box(U0,U1,V0,V1,EAVE,EAVE+0.25,mat='roof')
    #2
    W(F,[0.14,0.38,0.62,0.86],3.0,0.3,3.5); W(F,[0.12,0.20,0.38,0.56,0.64,0.84],0.95,4.9,7.1)
    W(B,[0.2,0.4,0.6,0.8],1.1,4.9,7.1); W(B,[0.3,0.7],1.1,1.2,3.2); W(L,[0.35,0.7],1.1,4.9,7.1); W(R,[0.35,0.7],1.1,4.9,7.1)
    for t in (0.26,0.5,0.74):
     u=U0+(U1-U0)*t; s.column(u,V0-0.3,0.2,3.9,0.17,mat='trim')
    W(F,[0.14],1.2,0.2,3.0,'door'); W(F,[0.38],1.7,0.2,3.0,'door')
    #3
    s.band(U0,U1,V0,V1,3.85,4.2); s.band(U0,U1,V0,V1,EAVE-0.55,EAVE-0.1); s.brackets(F,EAVE-0.55,n=16)

    #5 judge fix: broad modillion/dentil cornice + frieze, Doric column bays,
    # alternating paired/independent upper rhythm (stage-2 line revised)
    s.box(U0,U1,V0-0.6,V0+0.08,EAVE-0.55,EAVE+0.22,mat='trim')
    s.box(U0,U1,V0-0.42,V0+0.05,EAVE-1.05,EAVE-0.55,mat='trim'); s.brackets(F,EAVE-0.55,n=26)
    s.box(U0-0.2,U1+0.2,V0-0.35,V0+0.05,3.8,4.25,mat='trim')
    for t in (0.26,0.5,0.74):
     u=U0+(U1-U0)*t; s.column(u,V0-0.34,0.15,3.85,0.23,mat='trim')
     s.box(u-0.38,u+0.38,V0-0.72,V0+0.02,3.55,3.85,mat='trim'); s.box(u-0.34,u+0.34,V0-0.68,V0+0.02,0.1,0.42,mat='trim')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'2 stories; heights inferred.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
