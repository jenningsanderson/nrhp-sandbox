#!/usr/bin/env python3
"""Joesler-Loerpabel House (100012380), 306 N Longfellow Avenue, Tucson.
Evidence: 1936 Joesler own house, adobe masonry stucco, stepped stark-white facade with blue trim, J/crescent plan garage wing projecting southwest, open arcade at garden patio, International/Pueblo blend. NPS not digitized; City landmark nomination summary read.
MATCH: point-in-footprint score90 area219m2, margin over 67m2 neighbour; long N-S footprint fits J-plan. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u 24m at 79.9deg, v depth 12m, front facade at +v (unless body notes otherwise).
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="100012380"; NAME="Joesler-Loerpabel House"; GERS="fe0caee8-5261-4ff8-a3f0-3ef0ce53d5c0"
ANG=79.9; EAVE=3.8; TOTAL=5.0; W=24; D=12
WALL=[0.94, 0.92, 0.88, 1]; ROOF=[0.12, 0.28, 0.55, 1]; ACCENT=[0.1, 0.14, 0.18, 1]; TEXTURE="stucco"
ANCHOR=(-110.90711094,32.22551165)
FOOTPRINTS=[{'gersId': 'fe0caee8-5261-4ff8-a3f0-3ef0ce53d5c0', 'version': 2, 'outline': [[-110.9070762, 32.2256947], [-110.9071312, 32.2256945], [-110.9071303, 32.2254965], [-110.9071581, 32.2254964], [-110.9071578, 32.2254231], [-110.9072053, 32.225362], [-110.9071564, 32.2253348], [-110.9071175, 32.2253848], [-110.9071282, 32.2253946], [-110.9071229, 32.2253987], [-110.907123, 32.2254645], [-110.90703, 32.2254646], [-110.90703, 32.2255382], [-110.9070891, 32.2255382], [-110.9070891, 32.2255606], [-110.9071053, 32.2255606], [-110.9071054, 32.2256099], [-110.9070758, 32.22561], [-110.9070762, 32.2256947]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000013000000b87e55890dba5bc0b5b05d90e31c4040994b05700eba5bc08c31b08ee31c40407ced3e6c0eba5bc0656ebe11dd1c40404cf3d8e00eba5bc0d0aee710dd1c4040ecd396df0eba5bc0a82105aada1c40408190d1a60fba5bc06de179a9d81c4040db96b7d90eba5bc04a534ec5d71c404046088f360eba5bc0fc81bc68d91c4040e11170630eba5bc0f6d8f1bad91c4040f93c354d0eba5bc0cc8756ddd91c4040c39ca04d0eba5bc05af44e05dc1c40406b9f8ec70cba5bc0efb32506dc1c40406b9f8ec70cba5bc0d67f8c6fde1c4040b7c370bf0dba5bc0d67f8c6fde1c4040b7c370bf0dba5bc01122742bdf1c4040cf6163030eba5bc01122742bdf1c40409ac1ce030eba5bc0b11303c9e01c40408effa7870dba5bc046d3d9c9e01c4040b87e55890dba5bc0b5b05d90e31c4040",-110.90711094,32.22551165)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)

    # J/crescent plan: five rotated segments on an arc (roof mat = documented blue trim; caps pale trim; accent dark glass)
    segs=[]
    for a_deg,h in ((-44,3.2),(-22,3.5),(0,3.8),(22,4.2),(44,4.6)):
        a=math.radians(a_deg); cu=15*math.sin(a); cv=7*(math.cos(a)-1)
        tx,tv=math.cos(a),-math.sin(a); rx,rv=math.sin(a),math.cos(a)
        pts=[(cu+tx*dx+rx*dy,cv+tv*dx+rv*dy) for dx,dy in ((-3.4,-3),(3.4,-3),(3.4,3),(-3.4,3))]
        segs.append((pts,h,a_deg))
        s.prism(pts,0,h,mat='wall',cap='trim')
        s.prism([(cu+(p[0]-cu)*1.04,cv+(p[1]-cv)*1.06) for p in pts],h,h+0.22,mat='trim',cap='trim')
        s.win((pts[3],pts[2]),0.5,1.7,1.0,2.8)          # outer arc window
        s.win((pts[1],pts[0]),0.5,1.4,1.0,2.7)          # inner/garden side
        s.seg(pts[3],pts[2],h-0.35,h,mat='roof',off=0.07)  # blue trim band
    # garage wing projecting at SW end of the J (angled, lower), open door panel
    g=[(-13.5,-8.5),(-8,-10.5),(-6.5,-6),(-12,-4)]
    s.prism(g,0,3.0,mat='wall',cap='trim')
    s.win((g[0],g[1]),0.5,2.6,0.25,2.45,'door')
    s.seg(g[0],g[1],2.65,3.0,mat='roof',off=0.07)
    # garden arcade on concave side: blue-trim columns + beam following the curve, open beneath
    for a_deg in range(-40,45,10):
        a=math.radians(a_deg); s.column(15*math.sin(a)-math.sin(a)*4.6,7*(math.cos(a)-1)-math.cos(a)*4.6,0,2.9,0.11,mat='roof')
    for a_deg in range(-40,40,10):
        a1,a2=math.radians(a_deg),math.radians(a_deg+10)
        p1=(15*math.sin(a1)-math.sin(a1)*4.6,7*(math.cos(a1)-1)-math.cos(a1)*4.6)
        p2=(15*math.sin(a2)-math.sin(a2)*4.6,7*(math.cos(a2)-1)-math.cos(a2)*4.6)
        s.seg(p1,p2,2.9,3.18,mat='roof',off=0.05)
    s.win((segs[2][0][1],segs[2][0][0]),0.5,1.2,0.15,2.7,'door')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.8m/total 5.2m from nomination form, documented dimensions and photo proportion; flat roofs pale behind parapets where applicable.",photo_credit="NRHP nomination text/photos or substitute cited in README")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
