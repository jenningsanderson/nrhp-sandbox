#!/usr/bin/env python3
"""Shaw, Cal, Stone Row House (Central St., Tonopah).
Evidence: 1906 single-story hipped asphalt roof enclosed eaves/cornice moulding, rectangular 30ft Central St facade x 40ft deep, roof projects over front porch on four wood posts, cut/dressed stone front, uncut coursed stone chink/mortar side/rear, central door flanked two single-light double-hung, north wall two 2-over-2, concrete lintels, small rear additions (survey+photo front looking west viewed).
MATCH: REASSIGNED: top 1166m2 merged block 71x23m rejected; chosen 281m2 at 21.6m still merged, documented 111m2 sub-volume centred, anchor unverified.
Frame u at -93.31 deg from east (footprint long edge), v 90 deg CCW; anchor =
footprint ring vertex-mean, never the NRHP point. Explicit dimensions
U -5.40..6.80 m, V -5.72..3.38 m from the Overture footprint extents in that
frame (capped to documented sub-volume, merged footprint); unseen elevations follow the documented bay rhythm. No procedural
generator; form/features hand-specified from nomination text/photos."""
import math, sys
from pathlib import Path
REF="82003242"; NAME='Shaw, Cal, Stone Row House'; GERS="4bde0ffa-b1a2-40c8-bd29-a079b787fb85"
ANG=-93.31; EAVE=3.6; TOTAL=5.8
U0,U1,V0,V1=-5.40,6.80,-5.72,3.38
WALL=[0.62, 0.55, 0.46, 1]; ROOF=[0.36, 0.32, 0.29, 1]; ACCENT=[0.16, 0.2, 0.24, 1]; TEXTURE="stone"
ANCHOR=(-117.22460166666667, 38.062379166666666)
FOOTPRINTS=[
 {'gersId': '4bde0ffa-b1a2-40c8-bd29-a079b787fb85', 'version': 2, 'outline': [[-117.224515, 38.062388], [-117.22451, 38.062457], [-117.224708, 38.062467], [-117.224721, 38.062289], [-117.224582, 38.062283], [-117.224574, 38.062391], [-117.224515, 38.062388]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000007000000889d29745e4e5dc0d8d47954fc074340ffe7305f5e4e5dc001344a97fe07434093c9a99d614e5dc0240a2debfe0743405d6e30d4614e5dc045f30016f90743404c512e8d5f4e5dc0630cace3f80743400b62a06b5f4e5dc04948a46dfc074340889d29745e4e5dc0d8d47954fc074340",-117.22460166666667,38.062379166666666)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    F=((U0,V0),(U1,V0)); B=((U1,V1),(U0,V1)); L=((U0,V1),(U0,V0)); R=((U1,V0),(U1,V1))
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    # stage 1: footprint lock + massing
    s.walls(U0,U1,V0,V1,0,EAVE); s.roof_hip(U0,U1,V0-2.0,V1,EAVE,TOTAL,3.0,over=0.4)
    #2
    W(F,[0.25,0.75],1.0,1.1,3.0); W(F,[0.5],1.2,0.3,2.8,'door'); W(B,[0.3,0.7],1.0,1.1,3.0)
    W(L,[0.35,0.7],1.0,1.1,3.0); W(R,[0.5],1.0,1.1,3.0)
    for u in (U0+0.5,-2.0,2.0,U1-0.5): s.column(u,V0-1.75,0.3,EAVE,0.12)
    s.box(U0,U1,V0-2.0,V0,0.1,0.35,mat='trim'); s.steps(F,0.5,w=2.0,top=0.35,n=3)
    #3
    s.band(U0,U1,V0,V1,EAVE-0.28,EAVE-0.02); s.chimney(U1-1.6,V1-1.4,EAVE+0.8,TOTAL+0.4,0.7)

    #5 judge fix: porch posts/roof projection, central door + flanking window
    # symmetry, concrete lintels (merged trace recorded, sub-volume centred)
    for u in (U0+0.5,-2.0,2.0,U1-0.5):
     s.column(u,V0-1.8,0.3,EAVE-0.05,0.19,mat='trim'); s.box(u-0.3,u+0.3,V0-2.1,V0-1.5,EAVE-0.42,EAVE-0.12,mat='trim')
    s.box(U0-0.35,U1+0.35,V0-2.45,V0+0.25,EAVE-0.12,EAVE+0.28,mat='roof')
    s.box(U0-0.35,U1+0.35,V0-2.45,V0-2.15,EAVE-0.45,EAVE-0.1,mat='trim')
    for t,w in ((0.25,1.0),(0.5,1.2),(0.75,1.0)):
     u=U0+(U1-U0)*t; s.box(u-w/2-0.28,u+w/2+0.28,V0-0.26,V0+0.02,3.02,3.32,mat='trim')
     s.box(u-w/2-0.22,u+w/2+0.22,V0-0.24,V0+0.02,0.82,1.08,mat='trim')
    s.band(U0,U1,V0,V1,0,0.55,mat='trim',off=0.12)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'1 story; heights inferred.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
