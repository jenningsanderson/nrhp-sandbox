#!/usr/bin/env python3
"""Nevada-California Power Company Substation and Auxiliary Power Building (Corner of Knapp and Cutting Sts., Tonopah).
Evidence: 1905/1912 large rectangular 1.5-story stone substation, moderately sloped double-pitched metal roof terminated at main facade by stepped parapet gable, 1-story shed element along south wall with pedimented gable, uncoursed cut stone, stone water table/plinth, three doorways+one window different sizes main facade, five evenly spaced double-hung south windows, north wall power-line connections (survey+photos looking west/oblique viewed).
MATCH: Nearest 6.8m assumptive 262m2; overlapping duplicate 249m2 at 9.1m rejected.
Frame u at -71.74 deg from east (footprint long edge), v 90 deg CCW; anchor =
footprint ring vertex-mean, never the NRHP point. Explicit dimensions
U -11.67..11.66 m, V -5.60..5.60 m from the Overture footprint extents in that
frame; unseen elevations follow the documented bay rhythm. No procedural
generator; form/features hand-specified from nomination text/photos."""
import math, sys
from pathlib import Path
REF="82003237"; NAME='Nevada-California Power Company Substation and Auxiliary Power Building'; GERS="a471b294-a583-4fe5-a890-fd1d22818da7"
ANG=-71.74; EAVE=5.2; TOTAL=8.2
U0,U1,V0,V1=-11.67,11.66,-5.60,5.60
WALL=[0.62, 0.55, 0.46, 1]; ROOF=[0.36, 0.32, 0.29, 1]; ACCENT=[0.16, 0.2, 0.24, 1]; TEXTURE="stone"
ANCHOR=(-117.23610125, 38.069249225)
FOOTPRINTS=[
 {'gersId': 'a471b294-a583-4fe5-a890-fd1d22818da7', 'version': 1, 'outline': [[-117.2359988, 38.0691649], [-117.2360821, 38.0693649], [-117.2362037, 38.0693336], [-117.2361204, 38.0691335], [-117.2359988, 38.0691649]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000004cf9b59a1a4f5dc0fbc33b65da084340f2aa18f81b4f5dc0c27ef4f2e00843406eac1ff61d4f5dc0c94164ecdf084340c8fabc981c4f5dc06dc7d45dd90843404cf9b59a1a4f5dc0fbc33b65da084340",-117.23610125,38.069249225)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    F=((U0,V0),(U1,V0)); B=((U1,V1),(U0,V1)); L=((U0,V1),(U0,V0)); R=((U1,V0),(U1,V1))
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    # stage 1: footprint lock + massing
    s.box(U0,U1,V0,V1,0,0.7,mat='trim'); s.walls(U0,U1,V0,V1,0.7,EAVE); s.roof_gable(U0,U1,V0,V1,EAVE,TOTAL,axis='u',over=0.35)
    #2
    W(F,[0.18,0.38,0.58,0.78,0.92],1.1,1.6,4.2); W(B,[0.25,0.5,0.75],1.1,2.2,4.4)
    W(L,[0.3,0.55,0.8],1.3,0.7,3.4,'door'); W(L,[0.68],1.0,2.0,4.0); W(R,[0.5],1.6,0.7,3.8,'door')
    s.box(U0+1,U1-1,V0-2.2,V0,0,3.1,mat='wall'); s.roof_shed_v(U0+1,U1-1,V0-2.2,V0,3.1,3.9,over=0.2)
    W(((U0+1,V0-2.2),(U1-1,V0-2.2)),[0.2,0.4,0.6,0.8],1.0,1.5,2.9)
    #3
    s.band(U0,U1,V0,V1,0.65,0.95)
    for i,h in enumerate([EAVE+0.4,EAVE+1.1,EAVE+1.8,EAVE+1.1,EAVE+0.4]):
     v=V0+(V1-V0)*(0.1+0.2*i); s.box(U0-0.3,U0+0.25,v-0.55,v+0.55,EAVE,h,mat='wall')
    s.chimney(U1-2,0,EAVE+1.4,TOTAL+0.6,0.8)

    #5 judge fix: stepped parapet gable, south shed + pediment, plinth/water
    # table, main-facade doorways, five south windows
    for i,h in enumerate([EAVE+0.7,EAVE+1.7,EAVE+2.7,EAVE+1.7,EAVE+0.7]):
     v=V0+(V1-V0)*(0.1+0.2*i); s.box(U0-0.6,U0+0.4,v-0.75,v+0.75,EAVE,h,mat='wall')
     s.box(U0-0.68,U0+0.48,v-0.82,v+0.82,h-0.22,h,mat='trim')
    s.box(U0+0.7,U1-0.7,V0-2.55,V0-2.15,0,3.7,mat='wall')
    s.roof_gable(U0+0.7,U1-0.7,V0-2.7,V0-1.9,3.7,4.7,axis='u',over=0.15)
    s.band(U0,U1,V0,V1,0,0.85,mat='trim',off=0.14); s.band(U0,U1,V0,V1,0.85,1.08,mat='trim',off=0.2)
    for t in (0.3,0.55,0.8):
     v=V0+(V1-V0)*t; s.box(U0-0.28,U0+0.02,v-0.95,v+0.95,3.35,3.62,mat='trim')
    W(((U0+1,V0-2.62),(U1-1,V0-2.62)),[0.1,0.3,0.5,0.7,0.9],1.05,1.35,3.15)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'1.5 stories; heights inferred.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
