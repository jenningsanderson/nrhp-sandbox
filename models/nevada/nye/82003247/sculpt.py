#!/usr/bin/env python3
"""State Bank and Trust Company (102 Brougher, Tonopah).
Evidence: 1906 five-story brick/granite 50x100ft Neoclassical Revival, white granite pilaster strips 3 bays Main St front / 5 bays Brougher west, pilasters to 5th-story moulded capitals, metal dentil/modillion cornice stepped central parapet pediment, egg-and-dart 1st-story cornice band, Main central paired windows iron balconies flanked 3-part windows, Brougher symmetric single/paired, flat-arch 1-over-1 stone sills/brick lintel bands, recessed NW/SW entries (survey common name Belvada Apartments + photo looking south viewed).
MATCH: Named Belvada Hotel footprint 14.8m 532m2 vs documented 465m2; survey common name Belvada Apartments confirms identity.
Frame u at -162.57 deg from east (footprint long edge), v 90 deg CCW; anchor =
footprint ring vertex-mean, never the NRHP point. Explicit dimensions
U -18.40..13.33 m, V -10.03..6.69 m from the Overture footprint extents in that
frame; unseen elevations follow the documented bay rhythm. No procedural
generator; form/features hand-specified from nomination text/photos."""
import math, sys
from pathlib import Path
REF="82003247"; NAME='State Bank and Trust Company'; GERS="e2795199-5710-4c60-b88c-3e1123d2c6bf"
ANG=-162.57; EAVE=17.5; TOTAL=19.2
U0,U1,V0,V1=-18.40,13.33,-10.03,6.69
WALL=[0.58, 0.38, 0.3, 1]; ROOF=[0.34, 0.32, 0.3, 1]; ACCENT=[0.16, 0.2, 0.24, 1]; TEXTURE="brick"
ANCHOR=(-117.23126216, 38.06787852)
FOOTPRINTS=[
 {'gersId': 'e2795199-5710-4c60-b88c-3e1123d2c6bf', 'version': 2, 'outline': [[-117.2310968, 38.0680148], [-117.2314416, 38.067929], [-117.2313837, 38.0677848], [-117.2313498, 38.0677933], [-117.2310389, 38.0678707], [-117.2310968, 38.0680148]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000006000000758d3b4aca4e5dc06ed27eb5b4084340c5bb6df0cf4e5dc099b9c0e5b1084340f51494fdce4e5dc03c951d2cad084340ea3b646fce4e5dc0a7316b73ad084340a5e66157c94e5dc0a66db2fcaf084340758d3b4aca4e5dc06ed27eb5b4084340",-117.23126216,38.06787852)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    F=((U0,V0),(U1,V0)); B=((U1,V1),(U0,V1)); L=((U0,V1),(U0,V0)); R=((U1,V0),(U1,V1))
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    # stage 1: footprint lock + massing
    s.walls(U0,U1,V0,V1,0,EAVE); s.box(U0,U1,V0,V1,EAVE,EAVE+0.3,mat='roof')
    #2
    for h0,h1 in [(1.0,3.2),(4.6,6.8),(8.2,10.4),(11.8,14.0),(15.0,17.0)]:
     W(F,[0.18,0.5,0.82],2.4 if h0>2 else 2.8,h0,h1); W(B,[0.14,0.32,0.5,0.68,0.86],1.5,h0,h1)
     W(L,[0.2,0.5,0.8],1.5,h0,h1); W(R,[0.2,0.5,0.8],1.5,h0,h1)
    W(F,[0.08],1.5,0.2,3.0,'door'); W(F,[0.92],1.5,0.2,3.0,'door')
    #3
    for t in (0.02,0.34,0.66,0.98):
     u=U0+(U1-U0)*t; s.box(u-0.35,u+0.35,V0-0.22,V0+0.05,3.6,17.2,mat='trim')
    s.band(U0,U1,V0,V1,3.55,3.95); s.band(U0,U1,V0,V1,EAVE-0.6,EAVE-0.1); s.brackets(F,EAVE-0.6,n=20)
    s.box(-3.2,3.2,V0-0.3,V0+0.3,EAVE,EAVE+1.2,mat='trim'); s.box(-2.0,2.0,V0-0.3,V0+0.3,EAVE+1.2,TOTAL,mat='trim')
    for h in (7.0,10.6,14.2): s.rail((( -1.6,V0-0.45),(1.6,V0-0.45)),h,h+0.85,n=10)

    #5 judge fix: white granite pilasters to capitals (front + Brougher side),
    # dentil/modillion cornice + stepped pediment, egg-and-dart band,
    # iron balconies, recessed entries; dark glass via accent palette
    for v in (V0+1.2,-2.2,1.2,4.6):
     s.box(U0-0.3,U0+0.08,v-0.38,v+0.38,3.6,17.2,mat='trim'); s.box(U0-0.42,U0+0.12,v-0.55,v+0.55,16.7,17.25,mat='trim')
    for t in (0.02,0.34,0.66,0.98):
     u=U0+(U1-U0)*t; s.box(u-0.55,u+0.55,V0-0.42,V0+0.05,16.7,17.25,mat='trim')
     s.box(u-0.5,u+0.5,V0-0.4,V0+0.05,3.45,4.05,mat='trim')
    s.box(U0,U1,V0-0.65,V0+0.1,EAVE-0.62,EAVE+0.18,mat='trim'); s.brackets(F,EAVE-0.6,n=30)
    s.box(U0-0.55,U0+0.1,V0,V1,EAVE-0.62,EAVE+0.18,mat='trim')
    s.box(-3.8,3.8,V0-0.45,V0+0.35,EAVE,EAVE+1.25,mat='trim'); s.box(-2.4,2.4,V0-0.45,V0+0.35,EAVE+1.25,TOTAL+0.35,mat='trim')
    for i in range(24):
     u=U0+0.8+i*(U1-U0-1.6)/23; s.box(u-0.16,u+0.16,V0-0.34,V0+0.02,3.62,3.92,mat='trim')
    for h in (7.0,10.6,14.2):
     s.box(-1.95,1.95,V0-0.78,V0+0.02,h-0.18,h,mat='roof')
     s.rail(((-1.85,V0-0.72),(1.85,V0-0.72)),h,h+0.88,n=12)
     s.rail(((-1.85,V0-0.72),(-1.85,V0-0.05)),h,h+0.88,n=4); s.rail(((1.85,V0-0.72),(1.85,V0-0.05)),h,h+0.88,n=4)
    for t in (0.08,0.92):
     u=U0+(U1-U0)*t; s.box(u-1.05,u+1.05,V0-0.4,V0+0.02,3.0,3.38,mat='trim'); s.steps(F,t,w=2.2,top=0.35,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'5 stories; heights inferred (Overture height 6.45m contradicts 5 stories, rejected).',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
