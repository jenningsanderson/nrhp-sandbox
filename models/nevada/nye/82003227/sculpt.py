#!/usr/bin/env python3
"""Curtis, Uri B., House (169 Booker St., Tonopah).
Evidence: 1906 single-story stone, symmetrical massing over roughly U plan, Booker facade 75 ft, wings extend ~30 ft rear, deep central portico on classical columns over high stone basement, low frame wall + paired nine-light casements infill, side wooden stair entry, intersecting hip roof, central hipped dormer, dormers on both wings, bay window south wing, broad eaves, plain frieze, exposed rafter modillions, random ashlar walls, stone sills (1980 portico photo viewed).
MATCH: Nearest 9.3 m assumptive, 382 m2/27x25.7 m bbox vs documented 22.9 m facade + wings - plausible U-plan envelope.
Frame u at -100.78 deg from east (footprint long edge), v 90 deg CCW; anchor =
footprint ring vertex-mean, never the NRHP point. Explicit dimensions
U -10.55..12.2 m, V -11.07..15.51 m from the Overture footprint extents in that
frame; unseen elevations follow the documented bay rhythm. No procedural
generator; form/features hand-specified from nomination text/photos."""
import math, sys
from pathlib import Path
REF="82003227"; NAME='Curtis, Uri B., House'; GERS="f2f9b6d9-3109-46dd-b052-85f0c0a16c44"
ANG=-100.78; EAVE=4.6; TOTAL=7.4
U0,U1,V0,V1=-10.55,12.2,-11.07,15.51
WALL=[0.58, 0.52, 0.44, 1]; ROOF=[0.35, 0.3, 0.27, 1]; ACCENT=[0.74, 0.7, 0.62, 1]; TEXTURE="stone"
ANCHOR=(-117.23324754545455, 38.065329127272726)
FOOTPRINTS=[
 {'gersId': 'f2f9b6d9-3109-46dd-b052-85f0c0a16c44', 'version': 2, 'outline': [[-117.2332156, 38.0654245], [-117.2333523, 38.0654449], [-117.2333863, 38.0653033], [-117.2332978, 38.0652902], [-117.2332815, 38.0653584], [-117.2332406, 38.0653523], [-117.23322, 38.0653091], [-117.2332778, 38.065292], [-117.2332397, 38.0652121], [-117.2330785, 38.0652598], [-117.2331329, 38.0653738], [-117.2332156, 38.0654245]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000c000000b0ba1f01ed4e5dc0b7ed7bd45f084340923c7c3eef4e5dc052989c7f60084340687517cdef4e5dc012e9c8db5b084340a44ee559ee4e5dc0e9dfe46d5b084340c2508715ee4e5dc06b42ffa95d0843405d46fb69ed4e5dc0f49bd3765d0843407b319413ed4e5dc0cb50700c5c08434080780206ee4e5dc06058fe7c5b0843403fe83466ed4e5dc0d866bede58084340a6b915c2ea4e5dc02b5fe16e5a084340c94741a6eb4e5dc0f4812e2b5e084340b0ba1f01ed4e5dc0b7ed7bd45f084340",-117.23324754545455,38.065329127272726)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    # stage 1: footprint lock + massing
    pass  # stage-5 U-plan below replaces plain-box massing
    # stage 2: openings / identity features
    pass  # stage-5 portico below
    # stage 3: materials / refinement
    pass

    # stage 5 fix: U-plan wings + high basement + deep columned portico (identity)
    _f1=V0+6.0; _w1=V0+15.0
    for _a,_b,_c,_d in [(U0,U1,V0,_f1),(U0,U0+5.2,_f1,_w1),(U1-5.2,U1,_f1,_w1)]:
        s.box(_a,_b,_c,_d,0,1.2,mat='accent'); s.walls(_a,_b,_c,_d,1.2,4.6)
        s.roof_hip(_a,_b,_c,_d,4.6,6.7,2.6,over=0.5); s.band(_a,_b,_c,_d,4.32,4.6,mat='trim',off=0.14)
    for _t in [0.08,0.22,0.78,0.92]: s.win(((U0,V0),(U1,V0)),_t,1.1,1.7,3.9,mat='roof')
    for _seg in [((U0,_f1),(U0,_w1)),((U1,_w1),(U1,_f1))]:
        for _t in [0.3,0.7]: s.win(_seg,_t,1.05,1.7,3.9,mat='roof')
    s.box(-4.6,4.6,V0-3.3,V0,1.0,1.28,mat='accent')
    for _u in [-4.2,-2.55,-0.85,0.85,2.55,4.2]: s.column(_u,V0-3.0,1.28,4.35,0.21,mat='trim')
    s.box(-4.85,4.85,V0-3.45,V0+0.3,4.35,4.62,mat='trim')
    s.roof_hip(-4.85,4.85,V0-3.45,V0+0.6,4.62,5.75,2.2,over=0.35)
    s.box(-4.6,4.6,V0-0.55,V0,1.28,2.05,mat='wall')
    for _t in [0.22,0.5,0.78]: s.win(((-4.6,V0),(4.6,V0)),_t,1.85,2.05,4.05,mat='roof')
    s.win(((U0,V0),(U1,V0)),0.5,1.3,1.28,3.9,'door')
    s.steps(((-4.6,V0-3.3),(4.6,V0-3.3)),0.5,w=2.4,top=1.28,n=5)
    s.dormer(0.8,V0+1.8,'S',5.35,1.9,1.35,depth=2.0)
    s.dormer(U0+2.6,_f1+3.2,'W',5.2,1.5,1.2,depth=1.8); s.dormer(U1-2.6,_f1+3.2,'E',5.2,1.5,1.2,depth=1.8)
    s.walls(U1,U1+1.15,_f1+2.0,_f1+6.2,1.2,3.9,sides='NES'); s.roof_hip(U1-0.2,U1+1.35,_f1+1.8,_f1+6.4,3.9,4.75,1.4,over=0.25)
    s.win(((U1+1.15,_f1+2.0),(U1+1.15,_f1+6.2)),0.5,1.6,1.8,3.55,mat='roof')
    s.brackets(((U0,V0),(U1,V0)),4.32,n=22)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Single story over high basement; heights from portico photo, inferred.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
