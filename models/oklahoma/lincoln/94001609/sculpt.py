#!/usr/bin/env python3
"""Seaba's Filling Station (94001609), 8 mi. W of Chandler on US 66, Chandler.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-ok6-5). 1921 Seaba filling station single-story irregular brick flat roof, prominent five-sided polychrome brick service bay, decorative light-brick rectangles columns/above bays, workshop rear lower red brick, 1940s concrete block additions N/S (photo).
MATCH: named Seaba Station Motorcycle Museum score37.7 dist2.3m; GERS ad2704d4-5804-4114-84c1-b933c985856e v2. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 51.0deg, rect u -14.27..13.36 v -11.59..12.74, front N.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="94001609"; NAME="Seaba's Filling Station"; GERS="ad2704d4-5804-4114-84c1-b933c985856e"
ANG=51.00; EAVE=4.2; TOTAL=4.9
U0=-14.27; U1=13.36; V0=-11.59; V1=12.74
WALL=[0.58, 0.34, 0.28, 1]; ROOF=[0.4, 0.38, 0.36, 1]; ACCENT=[0.84, 0.76, 0.62, 1]; TEXTURE="brick"
ANCHOR=(-97.00021722,35.68651279)
FOOTPRINTS=[{'gersId': 'ad2704d4-5804-4114-84c1-b933c985856e', 'version': 2, 'outline': [[-97.0003045, 35.6864057], [-97.0002366, 35.6864674], [-97.0001894, 35.6864342], [-97.000138, 35.6864279], [-97.0000943, 35.6864704], [-97.0001054, 35.6865077], [-97.0001466, 35.6865445], [-97.000099, 35.68659], [-97.000158, 35.686628], [-97.000197, 35.686588], [-97.0002676, 35.6866363], [-97.0003435, 35.6865683], [-97.000426, 35.686485], [-97.0003352, 35.6864257], [-97.0003045, 35.6864057]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000f000000aa622afd044058c0dda45824dcd74140c8505fe0034058c09462ec29ded7414093b3661a034058c08fed6b13ddd74140295fd042024058c0eec792dedcd74140a0da858b014058c005d61643ded74140646314ba014058c0e1f9fb7bdfd74140288de266024058c0d45fafb0e0d74140ca703c9f014058c05de15d2ee2d741404c35b396024058c04a42226de3d74140ab23473a034058c0bce9961de2d74140e64f6562044058c08c5fc2b2e3d741400951bea0054058c0337c5578e1d741405c04c6fa064058c0e71890bdded741406842ee7d054058c024511eccdcd74140aa622afd044058c0dda45824dcd74140",-97.00021722,35.68651279)
T,_th=uv_transform(ANG)
N=((U0,V1),(U1,V1)); S=((U1,V0),(U0,V0)); W=((U0,V1),(U0,V0)); E=((U1,V0),(U1,V1))
F,Bk,Lf,Rt=N,S,W,E
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.box(U0+0.15,U1-0.15,V0+0.15,V1-0.15,EAVE-0.18,EAVE+0.12,mat='roof')
    s.band(U0,U1,V0,V1,EAVE-0.05,EAVE+0.55,mat='wall',off=0.09)
    s.win(Lf,0.125,1.05,1.15,3.45)
    s.win(Lf,0.375,1.05,1.15,3.45)
    s.win(Lf,0.625,1.05,1.15,3.45)
    s.win(Lf,0.875,1.05,1.15,3.45)
    s.win(Rt,0.125,1.05,1.15,3.45)
    s.win(Rt,0.375,1.05,1.15,3.45)
    s.win(Rt,0.625,1.05,1.15,3.45)
    s.win(Rt,0.875,1.05,1.15,3.45)
    s.win(Bk,0.125,1.05,1.15,3.45)
    s.win(Bk,0.375,1.05,1.15,3.45)
    s.win(Bk,0.625,1.05,1.15,3.45)
    s.win(Bk,0.875,1.05,1.15,3.45)
    s.prism([(-4.5,V1-1.0),(0,V1+2.2),(4.5,V1-1.0),(4.5,V1-5.0),(-4.5,V1-5.0)],0,4.35,mat='wall',cap='roof')
    for t in (0.2,0.5,0.8): s.win(((-4.5,V1+0.6),(4.5,V1+0.6)),t,1.7,0.7,3.3)
    s.band(U0,U1,V0,V1,3.85,4.35,mat='trim',off=0.1)
    s.win(F,0.5,1.3,0.25,3.1,'door')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.2m/total 4.9m from nomination form, photo proportion and footprint height 3.56160831451416.",photo_credit="NRHP nomination Text/Photos PDF (cache-ok6-5)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
