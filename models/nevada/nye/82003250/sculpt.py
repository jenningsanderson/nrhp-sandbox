#!/usr/bin/env python3
"""Tonapah Mining Company Cottage (Queen St., Tonopah).
Evidence: 1902 one-story frame square plan shingled hipped roof, independent hipped front (west) porch full facade four turned posts, central entry flanked bay window + double-hung, moulded cornice/boxed eaves/plain frieze/shiplap two-tone scheme, second central south bay window shingled hipped roof, early pitched rear addition part screened (survey+photo looking SE viewed).
MATCH: Same NRHP point as 82003251; top merged 383m2 assigned to House, Cottage assigned next square-ish 185m2 at 20.0m to avoid duplicate GERS, assumptive.
Frame u at 163.44 deg from east (footprint long edge), v 90 deg CCW; anchor =
footprint ring vertex-mean, never the NRHP point. Explicit dimensions
U -7.16..7.34 m, V -8.49..5.84 m from the Overture footprint extents in that
frame; unseen elevations follow the documented bay rhythm. No procedural
generator; form/features hand-specified from nomination text/photos."""
import math, sys
from pathlib import Path
REF="82003250"; NAME='Tonapah Mining Company Cottage'; GERS="a97a8124-189e-4310-91c9-8c6cf415163e"
ANG=163.44; EAVE=3.7; TOTAL=6.0
U0,U1,V0,V1=-7.16,7.34,-8.49,5.84
WALL=[0.74, 0.66, 0.54, 1]; ROOF=[0.36, 0.31, 0.27, 1]; ACCENT=[0.16, 0.2, 0.24, 1]; TEXTURE="clapboard"
ANCHOR=(-117.225095, 38.06909183333333)
FOOTPRINTS=[
 {'gersId': 'a97a8124-189e-4310-91c9-8c6cf415163e', 'version': 1, 'outline': [[-117.225113, 38.069041], [-117.225102, 38.069068], [-117.225026, 38.06905], [-117.224989, 38.069147], [-117.225146, 38.069184], [-117.225194, 38.069061], [-117.225113, 38.069041]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000007000000e2395b40684e5dc0a48ae255d6084340e9103812684e5dc09e996038d7084340fbaf73d3664e5dc0f7e461a1d60843406c3d4338664e5dc0eace13cfd9084340d0b4c4ca684e5dc007b47405db08434059501894694e5dc0eb36a8fdd6084340e2395b40684e5dc0a48ae255d6084340",-117.225095,38.06909183333333)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    F=((U0,V0),(U1,V0)); B=((U1,V1),(U0,V1)); L=((U0,V1),(U0,V0)); R=((U1,V0),(U1,V1))
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    # stage 1: footprint lock + massing
    s.walls(U0+1.5,U1-1.5,V0+2.2,V1-1.0,0,EAVE); s.roof_hip(U0+1.5,U1-1.5,V0+2.2,V1-1.0,EAVE,TOTAL,2.8,over=0.45)
    #2
    W(((U0+1.5,V0+2.2),(U1-1.5,V0+2.2)),[0.72],1.0,1.1,3.1); W(((U0+1.5,V0+2.2),(U1-1.5,V0+2.2)),[0.5],1.2,0.4,2.9,'door')
    W(((U0+1.5,V1-1.0),(U1-1.5,V1-1.0)),[0.3,0.7],1.0,1.1,3.1)
    s.box(U0+2.0,U0+5.2,V0+0.9,V0+2.2,0.5,3.2,mat='wall'); s.roof_hip(U0+1.8,U0+5.4,V0+0.7,V0+2.4,3.2,4.1,1.2,over=0.2)
    W(((U0+2.0,V0+0.9),(U0+5.2,V0+0.9)),[0.5],1.8,1.0,2.9)
    s.box(U0+0.8,U1-0.8,V0,V0+2.2,0.2,0.45,mat='trim')
    for u in (U0+1.2,0-2.2,0+2.2,U1-1.2): s.column(u,V0+0.35,0.45,3.3,0.12)
    s.roof_hip(U0+0.6,U1-0.6,V0-0.2,V0+2.5,3.3,4.4,2.4,over=0.2)
    #3
    s.band(U0+1.5,U1-1.5,V0+2.2,V1-1.0,EAVE-0.3,EAVE-0.02); s.rail(((U0+0.8,V0),(U1-0.8,V0)),0.45,1.2,n=16); s.chimney(2.8,V1-2.2,EAVE+1.0,TOTAL+0.4,0.7,mat='trim')

    #5 judge fix: second (south/east) bay window, four turned porch posts,
    # two-tone shiplap; cottage-vs-house trace assignment kept flagged
    s.box(5.8,7.05,-1.55,1.55,0.45,3.25,mat='wall'); s.roof_hip(5.65,7.2,-1.75,1.75,3.25,4.15,0.85,over=0.15)
    W(((7.08,-1.55),(7.08,1.55)),[0.5],1.9,1.0,2.95)
    for u in (U0+1.2,-2.2,2.2,U1-1.2):
     s.column(u,V0+0.32,0.42,3.32,0.19,mat='trim'); s.box(u-0.3,u+0.3,V0+0.02,V0+0.62,3.05,3.34,mat='trim')
    s.band(U0+1.5,U1-1.5,V0+2.2,V1-1.0,0,1.05,mat='trim',off=0.1)
    s.band(U0+1.5,U1-1.5,V0+2.2,V1-1.0,EAVE-0.62,EAVE-0.3,mat='trim',off=0.08)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'1 story; heights inferred.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
