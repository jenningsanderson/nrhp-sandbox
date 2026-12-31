#!/usr/bin/env python3
"""Boak, Cada C., House (Ellis St., Tonopah).
Evidence: 1906 single-story coursed stone, concrete foundation, roughly square 28x30 ft four-room plan, pyramidal asphalt-shingle roof, symmetrical front with central entry flanked by double-hung windows, side double-hung windows, boxed eaves, moulded cornice, metal gutter, rear kitchen/porch addition, stovepipe at NW roof corner (c.1920 front photo viewed).
MATCH: Nearest 10.5 m, 76 m2 vs documented 78 m2 - size-exact assumptive. Same NRHP point as 82003228; that record assigned the next footprint to avoid duplicate GERS.
Frame u at -128.89 deg from east (footprint long edge), v 90 deg CCW; anchor =
footprint ring vertex-mean, never the NRHP point. Explicit dimensions
U -4.79..4.8 m, V -3.73..3.73 m from the Overture footprint extents in that
frame; unseen elevations follow the documented bay rhythm. No procedural
generator; form/features hand-specified from nomination text/photos."""
import math, sys
from pathlib import Path
REF="82003217"; NAME='Boak, Cada C., House'; GERS="18ec4e8c-95e5-4c29-863e-df59fb570cf1"
ANG=-128.89; EAVE=3.6; TOTAL=6.0
U0,U1,V0,V1=-4.79,4.8,-3.73,3.73
WALL=[0.6, 0.54, 0.46, 1]; ROOF=[0.34, 0.3, 0.27, 1]; ACCENT=[0.4, 0.36, 0.32, 1]; TEXTURE="stone"
ANCHOR=(-117.2306192, 38.063565275)
FOOTPRINTS=[
 {'gersId': '18ec4e8c-95e5-4c29-863e-df59fb570cf1', 'version': 1, 'outline': [[-117.2305496, 38.0635782], [-117.2306183, 38.0636216], [-117.2306888, 38.0635523], [-117.2306201, 38.063509], [-117.2305496, 38.0635782]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000c7061c53c14e5dc089de985423084340fc164273c24e5dc0dba8a9c0240843406ce3f49ac34e5dc0f40a557b2208434037d3ce7ac24e5dc037001b1021084340c7061c53c14e5dc089de985423084340",-117.2306192,38.063565275)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    # stage 1: footprint lock + massing
    s.box(U0,U1,V0,V1,0,0.45,mat='accent')
    s.walls(U0,U1,V0,V1,0.45,3.6)
    s.pyramid((U0+U1)/2,(V0+V1)/2,(U1-U0)/2+0.30,(V1-V0)/2+0.30,3.6,6.0)  # stage-5: reduced overhang
    # stage 2: openings / identity features
    W(((U0,V0),(U1,V0)),[0.333, 0.667],1.0,1.1,2.7); W(((U1,V1),(U0,V1)),[0.333, 0.667],1.0,1.1,2.7)
    W(((U1,V0),(U1,V1)),[0.333, 0.667],1.0,1.1,2.7); W(((U0,V1),(U0,V0)),[0.333, 0.667],1.0,1.1,2.7)
    W(((U0,V0),(U1,V0)),[0.5],1.1,0.05,2.6,'door')
    s.walls(-2.5,2.5,V1,V1+1.6,0,2.8,sides='NEW'); s.roof_shed_v(-2.5,2.5,V1,V1+1.6,3.3,2.8)  # stage-5: shrunk rear addition
    # stage 3: materials / refinement
    s.band(U0,U1,V0,V1,3.3,3.6,mat='trim',off=0.08); s.cyl(U0+1.2,V1-1.2,0.09,5.0,6.0,mat='accent',seg=8)

    # stage 5 fix: clear symmetrical front, boxed eave/cornice/gutter, fenestrated
    # rear addition, NW stovepipe
    for _t in [0.333,0.667]: s.win(((U0,V0),(U1,V0)),_t,1.05,1.1,2.7,mat='roof')
    s.column(-0.85,V0-0.35,0,2.85,0.13,mat='trim'); s.column(0.85,V0-0.35,0,2.85,0.13,mat='trim')
    s.box(-1.05,1.05,V0-0.55,V0,2.85,3.05,mat='trim'); s.steps(((U0,V0),(U1,V0)),0.5,w=1.7,top=0.35,n=2)
    s.band(U0,U1,V0,V1,3.22,3.58,mat='trim',off=0.18); s.band(U0,U1,V0,V1,3.52,3.66,mat='roof',off=0.24)
    s.win(((-2.5,V1+1.6),(2.5,V1+1.6)),0.3,1.0,1.0,2.4,mat='roof')
    s.win(((-2.5,V1+1.6),(2.5,V1+1.6)),0.72,1.0,0.05,2.4,'door')
    s.win(((2.5,V1),(2.5,V1+1.6)),0.5,0.9,1.0,2.4,mat='roof')
    s.cyl(U0+0.9,V1-0.9,0.13,4.5,6.0,mat='accent',seg=10)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'One story; pyramidal ridge inferred from c.1920 photo.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
