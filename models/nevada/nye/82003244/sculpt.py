#!/usr/bin/env python3
"""Shields, E. R., House (351 St. Patrick, Tonopah).
Evidence: 1904 wood-frame 1-story ~30x40ft shiplap cantoned corners/plain frieze, truncated-pyramid roof flat deck+wood balustrade Neo-Colonial, front hipped projection pair 1-over-1 double-hung offsetting symmetry, recessed entry porch west pitched roof two turned columns spindlework-simulating beam/jig-cut brackets/rail, paired double-hung major windows cornice moulding/screen sash scrollwork, early rear frame addition (survey+photo front looking south viewed).
MATCH: REASSIGNED by size: top overlapping 185m2; chosen 116m2 at 5.4m vs documented ~111m2.
Frame u at -119.38 deg from east (footprint long edge), v 90 deg CCW; anchor =
footprint ring vertex-mean, never the NRHP point. Explicit dimensions
U -7.23..7.25 m, V -3.98..4.02 m from the Overture footprint extents in that
frame; unseen elevations follow the documented bay rhythm. No procedural
generator; form/features hand-specified from nomination text/photos."""
import math, sys
from pathlib import Path
REF="82003244"; NAME='Shields, E. R., House'; GERS="c9c31d10-403a-4f21-ad24-fe14cacdd631"
ANG=-119.38; EAVE=3.9; TOTAL=6.4
U0,U1,V0,V1=-7.23,7.25,-3.98,4.02
WALL=[0.74, 0.66, 0.54, 1]; ROOF=[0.36, 0.31, 0.27, 1]; ACCENT=[0.16, 0.2, 0.24, 1]; TEXTURE="clapboard"
ANCHOR=(-117.22886575, 38.0657075)
FOOTPRINTS=[
 {'gersId': 'c9c31d10-403a-4f21-ad24-fe14cacdd631', 'version': 1, 'outline': [[-117.228866, 38.065633], [-117.228786, 38.065747], [-117.228865, 38.065782], [-117.228946, 38.065668], [-117.228866, 38.065633]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000a54a94bda54e5dc0e94482a96608434017f2086ea44e5dc0b267cf656a084340bd8c62b9a54e5dc02e55698b6b08434033a31f0da74e5dc066321ccf67084340a54a94bda54e5dc0e94482a966084340",-117.22886575,38.0657075)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    F=((U0,V0),(U1,V0)); B=((U1,V1),(U0,V1)); L=((U0,V1),(U0,V0)); R=((U1,V0),(U1,V1))
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    # stage 1: footprint lock + massing
    s.walls(U0,U1,V0,V1,0,EAVE); s.roof_hip(U0,U1,V0,V1,EAVE,TOTAL,3.6,over=0.45)
    #2
    W(F,[0.62,0.82],1.0,1.1,3.2); W(B,[0.25,0.5,0.75],1.0,1.1,3.2); W(L,[0.5],1.0,1.1,3.2); W(R,[0.5],1.0,1.1,3.2)
    s.box(1.2,5.2,V0-1.1,V0+0.4,0,EAVE-0.5,mat='wall'); s.roof_hip(1.0,5.4,V0-1.3,V0+0.5,EAVE-0.5,EAVE+0.5,1.4,over=0.2)
    W(((1.2,V0-1.1),(5.2,V0-1.1)),[0.35,0.65],0.95,1.1,3.0)
    s.box(U0,U0+3.4,V0-1.8,V0,0.2,0.45,mat='trim')
    for u in (U0+0.4,U0+3.0): s.column(u,V0-1.55,0.45,3.3,0.13)
    s.roof_gable(U0-0.2,U0+3.6,V0-2.0,V0+0.2,3.3,4.2,axis='v',over=0.2); W(F,[0.18],1.15,0.45,2.85,'door')
    #3
    s.box(-2.4,2.4,-1.8,1.8,TOTAL-0.15,TOTAL,mat='roof'); s.rail(((-2.4,-1.8),(2.4,-1.8)),TOTAL,TOTAL+0.7,n=12); s.rail(((-2.4,1.8),(2.4,1.8)),TOTAL,TOTAL+0.7,n=12)
    s.band(U0,U1,V0,V1,EAVE-0.3,EAVE-0.02); s.chimney(-3.5,2.0,EAVE+1.0,TOTAL+0.3,0.7,mat='trim')

    #5 judge fix: balustrade seated on solid flat deck, recessed porch
    # columns/beam/brackets/rail, paired-window hipped projection
    s.box(-2.65,2.65,-2.05,2.05,TOTAL-1.05,TOTAL,mat='roof')
    s.rail(((-2.55,-1.95),(2.55,-1.95)),TOTAL,TOTAL+0.72,n=13); s.rail(((-2.55,1.95),(2.55,1.95)),TOTAL,TOTAL+0.72,n=13)
    s.rail(((-2.55,-1.95),(-2.55,1.95)),TOTAL,TOTAL+0.72,n=10); s.rail(((2.55,-1.95),(2.55,1.95)),TOTAL,TOTAL+0.72,n=10)
    for u in (U0+0.4,U0+3.0): s.column(u,V0-1.58,0.42,3.32,0.2,mat='trim')
    s.box(U0-0.15,U0+3.55,V0-1.95,V0-1.25,3.05,3.38,mat='trim'); s.brackets(((U0,V0-1.8),(U0+3.4,V0-1.8)),3.08,n=7)
    s.rail(((U0+0.05,V0-1.72),(U0+3.35,V0-1.72)),0.45,1.2,n=11)
    s.box(0.95,5.45,V0-1.45,V0-1.05,EAVE-0.72,EAVE-0.42,mat='trim')
    for u in (2.4,4.0): s.box(u-0.72,u+0.72,V0-1.38,V0-1.08,3.02,3.3,mat='trim')
    for u in (U0,U1): s.box(u-0.22,u+0.22,V0-0.1,V0+0.22,0,EAVE,mat='trim')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'1 story; heights inferred.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
