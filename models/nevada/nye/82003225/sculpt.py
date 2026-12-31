#!/usr/bin/env python3
"""Clinton, Charles, Stone Row House (151 Central, Tonopah).
Evidence: 1905 single-story roughly coursed stone, narrow rectangular plan on long narrow lot, modest hipped roof (asphalt over wood shingle), enclosed shallow eaves, entrance at end wall to long hallway, series of rooms along length, discrete double-hung windows with concrete lintels/sills.
MATCH: REASSIGNED by form: top f4117e5e 596 m2 merged complex rejected, 0bdcd3e9 17x17 m square contradicts narrow plan; chosen d998236d 14.0x5.4 m narrow rectangle, 25.2 m, flagged.
Frame u at -157.2 deg from east (footprint long edge), v 90 deg CCW; anchor =
footprint ring vertex-mean, never the NRHP point. Explicit dimensions
U -6.78..6.78 m, V -2.62..2.62 m from the Overture footprint extents in that
frame; unseen elevations follow the documented bay rhythm. No procedural
generator; form/features hand-specified from nomination text/photos."""
import math, sys
from pathlib import Path
REF="82003225"; NAME='Clinton, Charles, Stone Row House'; GERS="d998236d-64ce-4f88-beb5-3926dd014fd1"
ANG=-157.2; EAVE=3.5; TOTAL=5.2
U0,U1,V0,V1=-6.78,6.78,-2.62,2.62
WALL=[0.6, 0.54, 0.46, 1]; ROOF=[0.36, 0.31, 0.27, 1]; ACCENT=[0.72, 0.68, 0.6, 1]; TEXTURE="stone"
ANCHOR=(-117.2327265, 38.06863)
FOOTPRINTS=[
 {'gersId': 'd998236d-64ce-4f88-beb5-3926dd014fd1', 'version': 1, 'outline': [[-117.232665, 38.068677], [-117.232812, 38.068628], [-117.232788, 38.068583], [-117.232641, 38.068632], [-117.232665, 38.068677]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000207bbdfbe34e5dc0637e6e68ca08434072874d64e64e5dc081cb63cdc8084340aeb9a3ffe54e5dc0e107e753c70843405cad1397e34e5dc0c3baf1eec8084340207bbdfbe34e5dc0637e6e68ca084340",-117.2327265,38.06863)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    # stage 1: footprint lock + massing
    s.box(U0,U1,V0,V1,0,0.45,mat='accent')
    s.walls(U0,U1,V0,V1,0.45,3.5)
    s.roof_hip(U0,U1,V0,V1,3.5,5.2,2.23,over=0.45)
    # stage 2: openings / identity features
    W(((U0,V0),(U1,V0)),[0.167, 0.333, 0.5, 0.667, 0.833],1.0,1.1,2.7); W(((U1,V1),(U0,V1)),[0.167, 0.333, 0.5, 0.667, 0.833],1.0,1.1,2.7)
    W(((U1,V0),(U1,V1)),[0.5],1.0,1.1,2.7); W(((U0,V1),(U0,V0)),[0.5],1.0,1.1,2.7)
    W(((U0,V0),(U0,V1)),[0.5],1.1,0.05,2.6,'door')  # end-wall entrance
    # stage 3: materials / refinement
    s.band(U0,U1,V0,V1,3.25,3.5,mat='trim',off=0.06)

    # stage 5 fix: dark discrete sash, concrete lintels/sills, emphasised end entry
    for _v,_sgn in [(V0,-1),(V1,1)]:
        for _i in range(5):
            _u=U0+(U1-U0)*[0.167,0.333,0.5,0.667,0.833][_i]
            s.box(_u-0.68,_u+0.68,min(_v,_v+_sgn*0.14),max(_v,_v+_sgn*0.14),2.7,2.94,mat='accent')
            s.box(_u-0.68,_u+0.68,min(_v,_v+_sgn*0.16),max(_v,_v+_sgn*0.16),0.9,1.1,mat='accent')
    for _seg in [((U0,V0),(U1,V0)),((U1,V1),(U0,V1))]:
        for _t in [0.167,0.333,0.5,0.667,0.833]: s.win(_seg,_t,1.02,1.1,2.7,mat='roof')
    s.column(U0-0.45,-0.95,0,2.95,0.14,mat='accent'); s.column(U0-0.45,0.95,0,2.95,0.14,mat='accent')
    s.roof_shed_u(U0-1.15,U0,-1.25,1.25,2.95,3.3)
    s.steps(((U0,V0),(U0,V1)),0.5,w=1.8,top=0.4,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'One story; hip ridge inferred.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
