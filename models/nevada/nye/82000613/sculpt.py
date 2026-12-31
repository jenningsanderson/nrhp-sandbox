#!/usr/bin/env python3
"""Brown, Hugh H., House (129 Ellis St., Tonopah).
Evidence: 1906 one-story poured-in-place adobe, roughly square 40 ft to a side, gently sloping pyramidal roof, enclosed hipped-roof veranda across main facade (orig. central inset porch), simple double-hung/casement windows, asphalt shingles.
MATCH: REASSIGNED by size: top 344b129a 8.2x10.0 m/82 m2 too small for 40x40 ft (149 m2); chosen 30c8d1e1 10.6x15.3 m/163 m2 incl. veranda, 13.7 m assumptive.
Frame u at 53.65 deg from east (footprint long edge), v 90 deg CCW; anchor =
footprint ring vertex-mean, never the NRHP point. Explicit dimensions
U -7.45..7.45 m, V -5.14..5.14 m from the Overture footprint extents in that
frame; unseen elevations follow the documented bay rhythm. No procedural
generator; form/features hand-specified from nomination text/photos."""
import math, sys
from pathlib import Path
REF="82000613"; NAME='Brown, Hugh H., House'; GERS="30c8d1e1-e8cc-4619-ad5d-643305f75bce"
ANG=53.65; EAVE=3.4; TOTAL=5.6
U0,U1,V0,V1=-7.45,7.45,-5.14,5.14
WALL=[0.76, 0.66, 0.52, 1]; ROOF=[0.36, 0.3, 0.26, 1]; ACCENT=[0.42, 0.34, 0.26, 1]; TEXTURE="stucco"
ANCHOR=(-117.231272925, 38.06454765)
FOOTPRINTS=[
 {'gersId': '30c8d1e1-e8cc-4619-ad5d-643305f75bce', 'version': 2, 'outline': [[-117.2311723, 38.0645752], [-117.2312702, 38.0646315], [-117.2313735, 38.0645201], [-117.2312757, 38.0644638], [-117.2311723, 38.0645752]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000006e0fe786cb4e5dc0fb100a004408434085628621cd4e5dc04d6551d8450843404feacbd2ce4e5dc0a3b7d3314208434002f79738cd4e5dc050638c59400843406e0fe786cb4e5dc0fb100a0044084340",-117.231272925,38.06454765)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    # stage 1: footprint lock + massing
    s.box(U0,U1,V0,V1,0,0.45,mat='accent')
    s.walls(U0,U1,V0+1.9,V1,0.45,3.4)  # main block behind veranda (stage-5)
    s.pyramid((U0+U1)/2,(V0+1.9+V1)/2,(U1-U0)/2+0.35,(V1-V0-1.9)/2+0.35,3.4,5.6)
    # stage 2: openings / identity features
    W(((U1,V1),(U0,V1)),[0.25, 0.5, 0.75],1.0,1.1,2.7)
    W(((U1,V0),(U1,V1)),[0.25, 0.5, 0.75],1.0,1.1,2.7); W(((U0,V1),(U0,V0)),[0.25, 0.5, 0.75],1.0,1.1,2.7)
    s.walls(U0,U1,V0,V0+1.9,0,2.7,sides='SEW'); s.roof_hip(U0,U1,V0,V0+1.9,2.7,3.5,1.4,over=0.3)
    W(((U0,V0),(U1,V0)),[0.25,0.5,0.75],1.3,0.8,2.5)
    # stage 3: materials / refinement
    s.band(U0,U1,V0,V1,3.15,3.4,mat='trim',off=0.06)

    # stage 5 fix: explicit pyramid apex/eaves, distinct enclosed hipped veranda
    s.box(-0.45,0.45,(V0+1.9+V1)/2-0.45,(V0+1.9+V1)/2+0.45,5.35,5.6,mat='roof')
    s.band(U0,U1,V0+1.9,V1,3.18,3.42,mat='trim',off=0.16)
    s.box(U0,U1,V0,V0+1.9,0,0.35,mat='accent')
    for _t in [0.18,0.5,0.82]: s.win(((U0,V0),(U1,V0)),_t,1.7,0.75,2.45,mat='roof')
    s.win(((U0,V0),(U1,V0)),0.5,1.15,0.05,2.45,'door')
    s.band(U0,U1,V0,V0+1.9,2.55,2.75,mat='trim',off=0.12)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave/ridge inferred from one-story pyramidal form in photo; no Overture height used.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
