#!/usr/bin/env python3
"""Tonapah-Extension Mining Company Power Building (Main St., Tonopah).
Evidence: c.1920 rectangular fired brick ~30x60ft double-pitched asphalt roof, stepped parapet gables three recessed bays each, large freight entrances central bays, four-bay side walls multiple-pane metal casements, large doorway east corner north wall, corbelled/denticulated bay tops basketweave central gable bays, contrasting brick lintel/sill bands (survey+photo looking SE viewed).
MATCH: Shared generic Main St point with Liquor/Verdi; chosen 166m2 19.1x8.7m at 30.3m is exact documented size 167m2 18.3x9.1m, point error flagged (cf. Bass exact-size reassign).
Frame u at 131.17 deg from east (footprint long edge), v 90 deg CCW; anchor =
footprint ring vertex-mean, never the NRHP point. Explicit dimensions
U -9.53..9.53 m, V -4.34..4.34 m from the Overture footprint extents in that
frame; unseen elevations follow the documented bay rhythm. No procedural
generator; form/features hand-specified from nomination text/photos."""
import math, sys
from pathlib import Path
REF="82003254"; NAME='Tonapah-Extension Mining Company Power Building'; GERS="5c85973e-9776-405a-a422-835cc6681e8f"
ANG=131.17; EAVE=5.6; TOTAL=8.0
U0,U1,V0,V1=-9.53,9.53,-4.34,4.34
WALL=[0.6, 0.4, 0.32, 1]; ROOF=[0.34, 0.32, 0.3, 1]; ACCENT=[0.16, 0.2, 0.24, 1]; TEXTURE="brick"
ANCHOR=(-117.218826, 38.060605949999996)
FOOTPRINTS=[
 {'gersId': '5c85973e-9776-405a-a422-835cc6681e8f', 'version': 2, 'outline': [[-117.2187171, 38.0605669], [-117.2188599, 38.0606963], [-117.2189349, 38.060645], [-117.2187921, 38.0605156], [-117.2187171, 38.0605669]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000dde40176ff4d5dc02c5cfba7c0074340f939f4cc014e5dc07dbe77e5c4074340fedc8607034e5dc03dd52137c3074340e28794b0004e5dc0ec72a5f9be074340dde40176ff4d5dc02c5cfba7c0074340",-117.218826,38.060605949999996)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    F=((U0,V0),(U1,V0)); B=((U1,V1),(U0,V1)); L=((U0,V1),(U0,V0)); R=((U1,V0),(U1,V1))
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    # stage 1: footprint lock + massing
    s.walls(U0,U1,V0,V1,0,EAVE); s.roof_gable(U0,U1,V0,V1,EAVE,TOTAL,axis='u',over=0.3)
    #2
    W(F,[0.16,0.38,0.62,0.84],1.7,2.0,4.7); W(B,[0.16,0.38,0.62,0.84],1.7,2.0,4.7)
    W(L,[0.5],2.8,0.2,4.4,'door'); W(R,[0.5],2.8,0.2,4.4,'door')
    W(L,[0.18,0.82],1.2,2.4,4.7); W(R,[0.18,0.82],1.2,2.4,4.7); W(B,[0.94],1.4,0.2,3.2,'door')
    #3
    s.band(U0,U1,V0,V1,1.85,2.1); s.band(U0,U1,V0,V1,4.8,5.1); s.band(U0,U1,V0,V1,EAVE-0.4,EAVE-0.08)
    for i,h in enumerate([EAVE+0.3,EAVE+1.0,EAVE+1.7,EAVE+1.0,EAVE+0.3]):
     v=V0+(V1-V0)*(0.1+0.2*i)
     s.box(U0-0.28,U0+0.2,v-0.6,v+0.6,EAVE,h,mat='wall'); s.box(U1-0.2,U1+0.28,v-0.6,v+0.6,EAVE,h,mat='wall')

    #5 judge fix: stepped parapet gables, three recessed bays, corbelled/
    # denticulated bay tops, basketweave central bays, freight entrances,
    # contrasting brick lintel/sill bands
    for sgn in (-1,1):
     for i,h in enumerate([EAVE+0.55,EAVE+1.45,EAVE+2.35,EAVE+1.45,EAVE+0.55]):
      v=V0+(V1-V0)*(0.1+0.2*i); a,b=(U0-0.62,U0+0.3) if sgn<0 else (U1-0.3,U1+0.62)
      s.box(a,b,v-0.78,v+0.78,EAVE,h,mat='wall'); s.box(a-0.08,b+0.08,v-0.86,v+0.86,h-0.24,h,mat='trim')
     for v in (-2.9,0,2.9):
      a,b=(U0-0.34,U0+0.04) if sgn<0 else (U1-0.04,U1+0.34)
      s.box(a,b,v-0.32,v+0.32,0.2,EAVE,mat='trim')
      for k in range(4): s.box(a-0.06,b+0.06,v-1.25+k*0.62,v-0.95+k*0.62,4.78,5.08,mat='trim')
     a,b=(U0-0.4,U0+0.02) if sgn<0 else (U1-0.02,U1+0.4)
     s.box(a,b,-1.35,1.35,5.15,6.55,mat='roof')
     for h in (1.05,2.05,3.05,4.05): s.box(a,b,-1.45,1.45,h,h+0.14,mat='trim')
    s.band(U0,U1,V0,V1,4.72,5.02,mat='trim',off=0.14); s.band(U0,U1,V0,V1,1.78,2.05,mat='trim',off=0.14)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'1 tall story; heights inferred.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
