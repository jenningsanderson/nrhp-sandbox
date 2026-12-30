#!/usr/bin/env python3
"""Kendall, Zeb, House (159 University Ave., Tonopah).
Evidence: 1906 single-story frame/clapboard Neo-Colonial, rectangular plan, truncated hipped wood-shingle roof, bellcast eaves/moulded cornice, central hipped front dormer, inset corner entry porch on two fluted columns with low screened wall and concrete steps, oval-glazed entry door, diamond-pane top sash double-hung windows (survey form in Photos PDF + photo looking west viewed; Text PDF not digitized).
MATCH: Nearest footprint 7.2m assumptive, 60m2.
Frame u at 33.59 deg from east (footprint long edge), v 90 deg CCW; anchor =
footprint ring vertex-mean, never the NRHP point. Explicit dimensions
U -4.11..4.12 m, V -3.63..3.64 m from the Overture footprint extents in that
frame; unseen elevations follow the documented bay rhythm. No procedural
generator; form/features hand-specified from nomination text/photos."""
import math, sys
from pathlib import Path
REF="82003233"; NAME='Kendall, Zeb, House'; GERS="407845ae-a309-4038-a95a-0039502c2e52"
ANG=33.59; EAVE=3.4; TOTAL=5.6
U0,U1,V0,V1=-4.11,4.12,-3.63,3.64
WALL=[0.74, 0.66, 0.54, 1]; ROOF=[0.36, 0.31, 0.27, 1]; ACCENT=[0.46, 0.4, 0.34, 1]; TEXTURE="clapboard"
ANCHOR=(-117.2353025, 38.067958875)
FOOTPRINTS=[
 {'gersId': '407845ae-a309-4038-a95a-0039502c2e52', 'version': 4, 'outline': [[-117.2353646, 38.0679657], [-117.2353183, 38.0679111], [-117.2352404, 38.0679521], [-117.2352867, 38.0680066], [-117.2353646, 38.0679657]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000b6e8ae36104f5dc0f85f9d19b30843409fa97c740f4f5dc088c4984fb1084340ab2cc02d0e4f5dc0e69887a7b2084340c36bf2ef0e4f5dc0c174b570b4084340b6e8ae36104f5dc0f85f9d19b3084340",-117.2353025,38.067958875)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    F=((U0,V0),(U1,V0)); B=((U1,V1),(U0,V1)); L=((U0,V1),(U0,V0)); R=((U1,V0),(U1,V1))
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    # stage 1: footprint lock + massing
    s.walls(U0,U1,V0,V1,0,EAVE); s.roof_hip(U0,U1,V0,V1,EAVE,TOTAL,2.2,over=0.45)
    #2
    W(F,[0.28,0.72],1.0,1.0,2.7); W(B,[0.3,0.7],1.0,1.0,2.7); W(L,[0.5],1.0,1.0,2.7); W(R,[0.5],1.0,1.0,2.7)
    s.dormer(0,V0+1.1,'S',EAVE+0.55,1.3,1.25,depth=1.5)
    s.box(U0,U0+2.6,V0-1.7,V0,0.25,0.5,mat='trim'); s.column(U0+0.35,V0-1.45,0.5,EAVE,0.14); s.column(U0+2.3,V0-1.45,0.5,EAVE,0.14)
    s.roof_hip(U0-0.2,U0+2.8,V0-1.9,V0+0.2,EAVE,EAVE+0.8,1.0,over=0.2)
    W(F,[0.16],1.1,0.5,2.75,'door'); s.steps(F,0.16,w=1.8,top=0.5,n=3)
    #3
    s.band(U0,U1,V0,V1,EAVE-0.28,EAVE-0.05); s.rail(((U0,V0-1.7),(U0+2.6,V0-1.7)),0.5,1.25,n=9); s.chimney(U1-1.2,0.8,EAVE+0.8,TOTAL+0.5,0.65,mat='accent')

    # stage 5 fix: fluted-column inset porch, screened low wall, oval door glazing
    for _u in [U0+0.35,U0+2.3]:
        s.column(_u,V0-1.45,0.5,EAVE,0.18,mat='trim')
        s.box(_u-0.26,_u+0.26,V0-1.71,V0-1.19,EAVE-0.28,EAVE-0.05,mat='trim')
        s.box(_u-0.26,_u+0.26,V0-1.71,V0-1.19,0.5,0.75,mat='trim')
        for _d in [-0.13,0,0.13]: s.box(_u+_d-0.025,_u+_d+0.025,V0-1.66,V0-1.60,0.75,EAVE-0.28,mat='accent')
    s.box(U0,U0+2.6,V0-1.78,V0-1.62,0.5,1.18,mat='accent')
    for _i in range(9):
        _u=U0+0.15+_i*0.29; s.box(_u-0.035,_u+0.035,V0-1.84,V0-1.78,0.5,1.18,mat='trim')
    s.box(U0-0.1,U0+2.7,V0-1.85,V0-1.55,1.18,1.32,mat='trim')
    s.win(F,0.16,0.58,1.55,2.35,'disc',mat='roof')
    for _t in [0.28,0.72]: s.win(F,_t,1.02,1.0,2.7,mat='roof')
    s.roof_hip(-0.85,0.85,V0+0.85,V0+2.75,EAVE+1.72,EAVE+2.05,0.55,over=0.18)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'1 story; eave/total from photo proportion, inferred.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
