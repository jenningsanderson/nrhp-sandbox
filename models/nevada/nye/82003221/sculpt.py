#!/usr/bin/env python3
"""Brokers Exchange (209--251 Brougher, Tonopah).
Evidence: 1905 coursed-ashlar commercial at NW corner Brougher/St Patrick, originally two stories, remodelled 1919 after fire removed upper floor to single story, four storefront bays on Brougher separated by decorative cast-iron columns (encased in wood), doorway in one bay, three-part plate glass in others, prism-glass toplights covered, four original St Patrick openings (two filled with cut stone), splayed corner entry with paired doors/transom, cast-plaster Gothic/floral frieze along parapet (c.1906 two-story photo viewed; modelled as 1919 single-story form).
MATCH: Nearest 9.7 m assumptive after Bass reassigned to its named footprint; 281 m2 corner footprint.
Frame u at 109.29 deg from east (footprint long edge), v 90 deg CCW; anchor =
footprint ring vertex-mean, never the NRHP point. Explicit dimensions
U -8.67..9.25 m, V -7.72..7.15 m from the Overture footprint extents in that
frame; unseen elevations follow the documented bay rhythm. No procedural
generator; form/features hand-specified from nomination text/photos."""
import math, sys
from pathlib import Path
REF="82003221"; NAME='Brokers Exchange'; GERS="2c1f86d7-9b6e-48a9-a9d4-22fa5dc07df9"
ANG=109.29; EAVE=4.6; TOTAL=5.1
U0,U1,V0,V1=-8.67,9.25,-7.72,7.15
WALL=[0.64, 0.56, 0.46, 1]; ROOF=[0.38, 0.35, 0.32, 1]; ACCENT=[0.44, 0.38, 0.32, 1]; TEXTURE="stone"
ANCHOR=(-117.23176174999999, 38.06805193333333)
FOOTPRINTS=[
 {'gersId': '2c1f86d7-9b6e-48a9-a9d4-22fa5dc07df9', 'version': 2, 'outline': [[-117.2316502, 38.0680172], [-117.2317117, 38.0681565], [-117.2318769, 38.0681114], [-117.2318624, 38.0680784], [-117.2318076, 38.0679541], [-117.2316617, 38.067994], [-117.2316502, 38.0680172]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000700000029475c5bd34e5dc062c8a0c9b408434070664f5dd44e5dc04241295ab9084340aa8c3512d74e5dc00dbed5dfb7084340034b64d5d64e5dc031c802cbb6084340b63d8befd54e5dc087904eb8b2084340174f988bd34e5dc080290307b408434029475c5bd34e5dc062c8a0c9b4084340",-117.23176174999999,38.06805193333333)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    # stage 1: footprint lock + massing
    s.box(U0,U1,V0,V1,0,0.45,mat='accent')
    s.walls(U0,U1,V0,V1,0.45,4.6)
    s.box(U0-0.15,U1+0.15,V0-0.15,V1+0.15,4.35,4.6,mat='roof')
    s.band(U0,U1,V0,V1,4.05,4.6,mat='wall',off=0.05)
    # stage 2: openings / identity features
    W(((U0,V0),(U1,V0)),[0.2, 0.4, 0.6, 0.8],1.0,0.8,3.6); W(((U1,V1),(U0,V1)),[0.2, 0.4, 0.6, 0.8],1.0,0.8,3.6)
    W(((U1,V0),(U1,V1)),[0.25, 0.5, 0.75],1.0,0.8,3.6); W(((U0,V1),(U0,V0)),[0.25, 0.5, 0.75],1.0,0.8,3.6)
    W(((U0,V0),(U1,V0)),[0.14,0.38,0.62,0.86],2.8,0.6,3.7)
    W(((U0,V0),(U1,V0)),[0.38],1.4,0.05,2.8,'door')
    for t in [0.02,0.26,0.50,0.74,0.98]:
        u=U0+(U1-U0)*t; s.column(u,V0-0.12,0,4.2,0.14,mat='accent')
    # stage 3: materials / refinement
    s.band(U0,U1,V0,V1,4.05,4.6,mat='trim',off=0.10)  # cast-plaster frieze/parapet

    # stage 5 fix: cast-plaster frieze, splayed corner paired entry, filled openings
    s.band(U0,U1,V0,V1,4.12,4.58,mat='trim',off=0.17)
    for _i in range(20):
        _u=U0+0.5+_i*0.88; s.box(_u-0.16,_u+0.16,V0-0.22,V0,4.18,4.52,mat='accent')
    s.prism([(U1-2.4,V0-0.06),(U1+0.06,V0+2.4),(U1+0.06,V0-0.06)],0,4.05,mat='wall')
    s.win(((U1-2.4,V0),(U1,V0+2.4)),0.5,1.75,0.05,2.95,'door')
    s.win(((U1,V0),(U1,V1)),0.25,1.25,0.8,3.45,mat='wall'); s.win(((U1,V0),(U1,V1)),0.75,1.25,0.8,3.45,mat='wall')
    s.win(((U1,V0),(U1,V1)),0.5,1.25,0.8,3.45,mat='roof')
    for _t in [0.14,0.62,0.86]: s.win(((U0,V0),(U1,V0)),_t,2.8,0.6,3.7,mat='roof')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Single-story 1919 form; parapet height inferred.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
