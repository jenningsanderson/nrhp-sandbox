#!/usr/bin/env python3
"""Raycraft, Arthur, House (Booker St., Tonopah).
Evidence: 1906 single-story stone (coursed front only), rectangular ~30x45ft, hipped asphalt roof hipped dormers 3 slopes, pair Queen Anne turrets front ends: east domed 3 windows diamond-pane upper sash, opposing flat-roofed 3 tapered columns marking inset front porch, straight stair behind stepped wall, small frame rear shed (survey+photo facing south viewed).
MATCH: REASSIGNED by size: nearest 77m2 thin 19.9x3.9m implausible; chosen 141m2 at 24.9m vs documented ~125m2.
Frame u at 168.35 deg from east (footprint long edge), v 90 deg CCW; anchor =
footprint ring vertex-mean, never the NRHP point. Explicit dimensions
U -9.06..9.01 m, V -3.90..3.91 m from the Overture footprint extents in that
frame; unseen elevations follow the documented bay rhythm. No procedural
generator; form/features hand-specified from nomination text/photos."""
import math, sys
from pathlib import Path
REF="82003240"; NAME='Raycraft, Arthur, House'; GERS="a69b20fd-4799-4188-8c33-cdfd96638a5a"
ANG=168.35; EAVE=3.8; TOTAL=6.8
U0,U1,V0,V1=-9.06,9.01,-3.90,3.91
WALL=[0.62, 0.55, 0.46, 1]; ROOF=[0.36, 0.32, 0.29, 1]; ACCENT=[0.16, 0.2, 0.24, 1]; TEXTURE="stone"
ANCHOR=(-117.22487525, 38.060664)
FOOTPRINTS=[
 {'gersId': 'a69b20fd-4799-4188-8c33-cdfd96638a5a', 'version': 4, 'outline': [[-117.224784, 38.060613], [-117.224765, 38.060682], [-117.224967, 38.060715], [-117.224985, 38.060646], [-117.224784, 38.060613]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000802a6edc624e5dc0315bb22ac20743404512bd8c624e5dc05aba826dc407434079ebfcdb654e5dc036b05582c5074340cc457c27664e5dc00d51853fc3074340802a6edc624e5dc0315bb22ac2074340",-117.22487525,38.060664)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    F=((U0,V0),(U1,V0)); B=((U1,V1),(U0,V1)); L=((U0,V1),(U0,V0)); R=((U1,V0),(U1,V1))
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    # stage 1: footprint lock + massing
    s.walls(U0,U1,V0,V1,0,EAVE); s.roof_hip(U0,U1,V0,V1,EAVE,TOTAL-0.6,3.2,over=0.45)
    #2
    W(F,[0.35,0.55,0.75],1.0,1.1,3.1); W(B,[0.3,0.7],1.0,1.1,3.1); W(L,[0.5],1.0,1.1,3.1); W(R,[0.5],1.0,1.1,3.1)
    s.cyl(U1-1.4,V0+0.6,1.55,0,EAVE+0.5,mat='wall',seg=10); s.cone(U1-1.4,V0+0.6,1.8,EAVE+0.5,TOTAL+0.4,mat='roof',seg=10)
    s.cyl(U0+1.4,V0+0.6,1.55,0,EAVE+0.3,mat='wall',seg=10); s.box(U0-0.3,U0+3.1,V0-1.1,V0+2.3,EAVE+0.3,EAVE+0.6,mat='roof')
    for a in (-0.9,0,0.9): s.column(U0+1.4+a,V0-0.85,0,EAVE+0.3,0.15)
    W(F,[0.18],1.2,0.3,2.8,'door'); s.dormer(0,V0+1.1,'S',EAVE+0.5,1.3,1.3,depth=1.5); s.dormer(0,V1-1.1,'N',EAVE+0.5,1.3,1.3,depth=1.5)
    #3
    s.band(U0,U1,V0,V1,EAVE-0.25,EAVE-0.02); s.chimney(2.5,1.5,EAVE+1.0,TOTAL+0.2,0.7)

    #5 judge fix: flat-roof opposing turret + tapered columns/inset porch,
    # stepped stair wall, dormers on third slope, diamond-pane turret sash
    s.box(U0-0.45,U0+3.25,V0-1.35,V0+2.45,EAVE+0.28,EAVE+0.72,mat='roof')
    s.box(U0-0.45,U0+3.25,V0-1.35,V0-1.05,EAVE-0.05,EAVE+0.3,mat='trim')
    for a in (-0.9,0,0.9): s.column(U0+1.4+a,V0-0.88,0,EAVE+0.3,0.21,mat='trim')
    s.box(U0-0.2,U0+3.0,V0-1.25,V0+0.4,0.12,0.4,mat='trim'); s.rail(((U0-0.2,V0-1.2),(U0+3.0,V0-1.2)),0.4,1.15,n=12)
    for i in range(3): s.box(U0+3.2+i*0.75,U0+3.95+i*0.75,V0-1.2,V0-0.35,0,0.45+i*0.42,mat='wall')
    s.dormer(U1-1.15,0,'E',EAVE+0.45,1.3,1.3,depth=1.5)
    W(((U1-2.75,V0-0.98),(U1-0.05,V0-0.98)),[0.5],0.95,1.95,3.45,'disc')
    W(((U0+0.05,V0-0.98),(U0+2.75,V0-0.98)),[0.5],0.9,1.7,3.2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'1 story+turrets; heights inferred.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
