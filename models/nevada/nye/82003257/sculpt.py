#!/usr/bin/env python3
"""Wieland Brewery Building (Mineral St., Tonopah).
Evidence: 1901/1902 two-story stone into Mt Oddie hillside east Mineral St, rectangular ~20x60ft double-pitched corrugated metal roof, main east facade central lower doorway two opposing windows above, random undressed stone stepped parapet part fallen, stone lintels/sills double-hung, lengthened post-1917, 1-story frame north addition c.1930 (survey+photo oblique viewed).
MATCH: Top named Mizpah Hotel footprint rejected as different building; chosen next 64m2 12x5.3m at 14.5m vs documented 111m2 18.3x6.1m, assumptive/partial footprint flagged.
Frame u at 107.55 deg from east (footprint long edge), v 90 deg CCW; anchor =
footprint ring vertex-mean, never the NRHP point. Explicit dimensions
U -6.01..6.01 m, V -2.63..2.63 m from the Overture footprint extents in that
frame; unseen elevations follow the documented bay rhythm. No procedural
generator; form/features hand-specified from nomination text/photos."""
import math, sys
from pathlib import Path
REF="82003257"; NAME='Wieland Brewery Building'; GERS="2d12b2be-9496-45fe-bc66-fdf6c018e5ab"
ANG=107.55; EAVE=6.2; TOTAL=8.4
U0,U1,V0,V1=-6.01,6.01,-2.63,2.63
WALL=[0.62, 0.55, 0.46, 1]; ROOF=[0.36, 0.32, 0.29, 1]; ACCENT=[0.16, 0.2, 0.24, 1]; TEXTURE="stone"
ANCHOR=(-117.23032785000001, 38.068496350000004)
FOOTPRINTS=[
 {'gersId': '2d12b2be-9496-45fe-bc66-fdf6c018e5ab', 'version': 1, 'outline': [[-117.2303198, 38.0685552], [-117.2303772, 38.068541], [-117.2303359, 38.0684375], [-117.2302785, 38.0684517], [-117.2303198, 38.0685552]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000c327428fbd4e5dc041fcb26ac60843409fef0280be4e5dc0b3b794f3c50843401066c9d2bd4e5dc0f6285c8fc2084340349e08e2bc4e5dc0846d7a06c3084340c327428fbd4e5dc041fcb26ac6084340",-117.23032785000001,38.068496350000004)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    F=((U0,V0),(U1,V0)); B=((U1,V1),(U0,V1)); L=((U0,V1),(U0,V0)); R=((U1,V0),(U1,V1))
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    # stage 1: footprint lock + massing
    s.walls(U0,U1,V0,V1,0,EAVE); s.roof_gable(U0,U1,V0,V1,EAVE,TOTAL,axis='u',over=0.3)
    #2
    W(F,[0.25,0.5,0.75],1.05,3.9,5.7); W(F,[0.5],1.3,0.3,2.9,'door'); W(F,[0.25,0.75],1.05,1.3,3.1)
    W(B,[0.3,0.7],1.05,3.9,5.7); W(L,[0.5],1.05,3.9,5.7); W(R,[0.5],1.05,1.3,3.1)
    s.box(U0+1,U1-2,V1,V1+1.9,0,3.1,mat='trim'); s.roof_shed_v(U0+1,U1-2,V1,V1+1.9,3.7,3.1,over=0.2)
    #3
    for i,h in enumerate([EAVE+0.25,EAVE+0.85,EAVE+1.35,EAVE+0.85,EAVE+0.25]):
     v=V0+(V1-V0)*(0.1+0.2*i); s.box(U1-0.2,U1+0.28,v-0.45,v+0.45,EAVE,h,mat='wall')
    s.band(U0,U1,V0,V1,3.45,3.68)

    #5 judge fix: stepped parapet, hillside base, frame north addition,
    # central lower doorway + opposing upper windows (partial trace flagged)
    for sgn in (-1,1):
     for i,h in enumerate([EAVE+0.5,EAVE+1.25,EAVE+2.0,EAVE+1.25,EAVE+0.5]):
      v=V0+(V1-V0)*(0.1+0.2*i); a,b=(U0-0.55,U0+0.28) if sgn<0 else (U1-0.28,U1+0.55)
      s.box(a,b,v-0.5,v+0.5,EAVE,h,mat='wall'); s.box(a-0.07,b+0.07,v-0.57,v+0.57,h-0.2,h,mat='trim')
    s.box(U0,U1,V0-1.25,V0,0,1.25,mat='trim'); s.box(U0,U1,V0-2.1,V0-1.25,0,0.62,mat='wall')
    s.walls(U0+1,U1-2,V1,V1+1.9,0,3.15,mat='wall'); s.roof_shed_v(U0+0.8,U1-1.8,V1-0.1,V1+2.05,3.85,3.15,over=0.15)
    W(((U0+1,V1+1.92),(U1-2,V1+1.92)),[0.3,0.7],1.0,1.25,2.85)
    for t,w,h in ((0.5,1.3,2.92),(0.25,1.05,5.72),(0.75,1.05,5.72)):
     u=U0+(U1-U0)*t; s.box(u-w/2-0.28,u+w/2+0.28,V0-0.28,V0+0.02,h,h+0.3,mat='trim')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'2 stories hillside; heights inferred.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
