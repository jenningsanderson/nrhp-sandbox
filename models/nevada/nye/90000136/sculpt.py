#!/usr/bin/env python3
"""US Post Office--Tonopah Main (201 Main St., Tonopah).
Evidence: 1941 one-story buff brick raised concrete basement, symmetrical 5-bay front plain, centred entry two window bays each side, granite steps/landing square concrete buttresses lanterns, double aluminium glass doors 9-light transom ornate aluminium eagle grille (grille panel modelled, eagle not), limestone frieze projecting moulded cornice carved lettering (not modelled), copper hipped roof front + flat built-up rear, square copper/glass cupola louvres/glass panels flat cap weathervane, flat-arch bays triple-hung 6-light wood sash over sandstone panels, east facade two sections two bays each (Section 7 + photo viewed).
MATCH: Named Tonopah Post Office point-in-footprint score103, 340m2.
Frame u at -41.53 deg from east (footprint long edge), v 90 deg CCW; anchor =
footprint ring vertex-mean, never the NRHP point. Explicit dimensions
U -9.46..9.42 m, V -9.01..9.05 m from the Overture footprint extents in that
frame; unseen elevations follow the documented bay rhythm. No procedural
generator; form/features hand-specified from nomination text/photos."""
import math, sys
from pathlib import Path
REF="90000136"; NAME='US Post Office--Tonopah Main'; GERS="a59eaed6-d382-42d7-875a-52239d54ae56"
ANG=-41.53; EAVE=6.4; TOTAL=10.2
U0,U1,V0,V1=-9.46,9.42,-9.01,9.05
WALL=[0.76, 0.66, 0.5, 1]; ROOF=[0.42, 0.5, 0.46, 1]; ACCENT=[0.16, 0.2, 0.24, 1]; TEXTURE="brick"
ANCHOR=(-117.2306605, 38.06735275)
FOOTPRINTS=[
 {'gersId': 'a59eaed6-d382-42d7-875a-52239d54ae56', 'version': 2, 'outline': [[-117.2306725, 38.0674695], [-117.2308095, 38.0673485], [-117.2306485, 38.0672355], [-117.2305115, 38.0673575], [-117.2306725, 38.0674695]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000008ae59656c34e5dc01efd2fd7a2084340cb863595c54e5dc0a3772ae09e084340c617edf1c24e5dc0abd0402c9b08434086764eb3c04e5dc0f6d1a92b9f0843408ae59656c34e5dc01efd2fd7a2084340",-117.2306605,38.06735275)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    F=((U0,V0),(U1,V0)); B=((U1,V1),(U0,V1)); L=((U0,V1),(U0,V0)); R=((U1,V0),(U1,V1))
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    # stage 1: footprint lock + massing
    s.box(U0,U1,V0,V1,0,1.5,mat='trim'); s.walls(U0,U1,V0,V1,1.5,EAVE)
    s.roof_hip(U0,U1,V0,V0+(V1-V0)*0.55,EAVE,8.6,3.4,over=0.35); s.box(U0,U1,V0+(V1-V0)*0.55,V1,EAVE,EAVE+0.25,mat='roof')
    #2
    W(F,[0.14,0.32,0.68,0.86],2.2,2.1,5.7); W(F,[0.5],2.0,1.5,4.6,'door'); W(F,[0.5],2.0,4.7,5.7)
    W(B,[0.2,0.4,0.6,0.8],1.6,2.1,5.7); W(L,[0.3,0.7],1.8,2.1,5.7); W(R,[0.3,0.7],1.8,2.1,5.7)
    s.steps(F,0.5,w=3.2,top=1.5,n=6)
    for u in (-2.1,2.1):
     s.box(u-0.45,u+0.45,V0-1.5,V0-0.5,0,2.3,mat='trim'); s.column(u,V0-1.0,2.3,3.15,0.14,mat='trim')
    #3
    s.band(U0,U1,V0,V1,EAVE-0.65,EAVE-0.15); s.box(-1.15,1.15,V0-0.16,V0+0.05,4.65,5.75,mat='accent')
    s.box(-1.25,1.25,-3.6,-1.1,8.35,9.55,mat='trim'); s.box(-1.5,1.5,-3.85,-0.85,9.55,9.8,mat='roof'); s.column(0,-2.35,9.8,TOTAL,0.05,mat='accent')

    #5 judge fix: square copper/glass cupola + louvres/flat cap/weathervane,
    # granite steps/landing/buttresses/lanterns, eagle grille panel (no eagle)
    s.box(-1.75,1.75,-4.05,-0.65,8.15,9.72,mat='roof')  # copper cupola body
    s.box(-1.35,1.35,-4.22,-4.0,8.5,9.45,mat='accent'); s.box(-1.35,1.35,-0.82,-0.6,8.5,9.45,mat='accent')
    s.box(-1.92,-1.7,-3.7,-1.0,8.5,9.45,mat='accent'); s.box(1.7,1.92,-3.7,-1.0,8.5,9.45,mat='accent')
    for h in (8.8,9.12): s.box(-1.42,1.42,-4.3,-4.14,h,h+0.12,mat='trim')
    s.box(-2.05,2.05,-4.35,-0.35,9.72,10.02,mat='roof')
    s.column(0,-2.35,10.02,TOTAL+0.55,0.055,mat='roof'); s.box(-0.55,0.55,-2.42,-2.28,TOTAL+0.32,TOTAL+0.48,mat='roof')
    s.box(-2.7,2.7,V0-2.35,V0+0.05,0,1.02,mat='trim'); s.steps(F,0.5,w=3.6,top=1.05,n=6)
    for u in (-2.35,2.35):
     s.box(u-0.55,u+0.55,V0-1.75,V0-0.45,0,2.75,mat='trim')
     s.column(u,V0-1.1,2.75,3.35,0.13,mat='roof'); s.box(u-0.3,u+0.3,V0-1.4,V0-0.8,3.35,3.95,mat='accent')
     s.box(u-0.4,u+0.4,V0-1.5,V0-0.7,3.95,4.12,mat='roof')
    s.box(-1.45,1.45,V0-0.3,V0-0.08,4.55,5.9,mat='accent')
    for u in (-0.72,0,0.72): s.box(u-0.09,u+0.09,V0-0.42,V0-0.26,4.55,5.9,mat='trim')
    s.box(-1.58,1.58,V0-0.42,V0-0.24,5.82,6.02,mat='trim')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'1 story+basement+cupola; Overture height 9.28m supports total ~10.2 incl cupola, eave inferred.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
