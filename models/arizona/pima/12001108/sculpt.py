#!/usr/bin/env python3
"""Woollen, Herbert and Irma, House (12001108), 4925 N. Camino Antonio, Tucson.
Evidence: 1950 Joesler Sonoran Revival crescent-plan hilltop house, oversized picture windows both view sides, simple sculptural massing, integral garage NW end. Section 7 read.
MATCH: point-in-footprint score90 area553m2 incl garage/passageway; shrunk to crescent house+garage. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u 30m at -26.3deg, v depth 16m, front facade at +v (unless body notes otherwise).
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="12001108"; NAME="Woollen, Herbert and Irma, House"; GERS="2b5c798b-4d6a-44da-978e-afaccb6bd301"
ANG=-26.3; EAVE=3.8; TOTAL=4.6; W=30; D=16
WALL=[0.9, 0.85, 0.76, 1]; ROOF=[0.8, 0.76, 0.7, 1]; ACCENT=[0.09, 0.13, 0.18, 1]; TEXTURE="stucco"
ANCHOR=(-110.92714525,32.29686968)
FOOTPRINTS=[{'gersId': '2b5c798b-4d6a-44da-978e-afaccb6bd301', 'version': 2, 'outline': [[-110.927195, 32.2969038], [-110.9271421, 32.2969275], [-110.9272043, 32.297003], [-110.9273289, 32.2969266], [-110.9272811, 32.2968459], [-110.9272894, 32.2968328], [-110.9269687, 32.2966863], [-110.9268971, 32.2968301], [-110.9270196, 32.296874], [-110.9270528, 32.2968196], [-110.927169, 32.2968828], [-110.927195, 32.2969038]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000c000000f180b22957bb5bc0718797f100264040aa8fd14b56bb5bc03be466b8012640407a4db45057bb5bc02de8bd3104264040af88505b59bb5bc0ff27dab001264040bbacd39258bb5bc0d139e40bff2540405cbba3b558bb5bc0a730009efe2540409aba867453bb5bc0ebd511d1f925404077d0364852bb5bc0f5fb5987fe2540401030044a54bb5bc030849cf7ff254040936a44d554bb5bc0e967452ffe2540405d37a5bc56bb5bc0595f6e4100264040f180b22957bb5bc0718797f100264040",-110.92714525,32.29686968)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)

    # crescent plan: six arc segments, stepped parapets, picture windows both view sides
    for i,a_deg in enumerate((-52,-32,-12,10,32,52)):
        a=math.radians(a_deg); cu=19*math.sin(a); cv=10*(math.cos(a)-1)
        tx,tv=math.cos(a),-math.sin(a); rx,rv=math.sin(a),math.cos(a)
        h=3.2 if i==0 else (3.5 if i in (1,5) else 3.8)  # garage end lower, stepped planes
        pts=[(cu+tx*dx+rx*dy,cv+tv*dx+rv*dy) for dx,dy in ((-3.9,-3.5),(3.9,-3.5),(3.9,3.5),(-3.9,3.5))]
        s.prism(pts,0,h,mat='wall',cap='trim')
        s.prism([(cu+(p[0]-cu)*1.03,cv+(p[1]-cv)*1.05) for p in pts],h,h+0.24,mat='wall',cap='roof')
        for p in (pts[2],pts[3]): s.cyl(p[0],p[1],0.4,0,h,mat='wall',seg=10)  # rounded corners
        if i==0:
            s.win((pts[3],pts[2]),0.5,3.4,0.25,2.55,'door')  # integral garage door
            for t in (0.3,0.5,0.7): s.win((pts[3],pts[2]),t,0.12,0.3,2.5)
        else:
            s.win((pts[3],pts[2]),0.5,3.3,0.55,3.05)  # oversized picture window, outer
            s.win((pts[1],pts[0]),0.5,3.0,0.65,2.95)  # and inner view side
        # canales spouts through parapet
        mx,my=(pts[2][0]+pts[3][0])/2,(pts[2][1]+pts[3][1])/2
        s.box(mx+rx*0.3-0.14,mx+rx*0.3+0.14,my+rv*0.3-0.14,my+rv*0.3+0.14,h-0.35,h-0.12,mat='trim')
    # entry surround at centre segment, concave side
    s.win(((-3.9,-3.5),(3.9,-3.5)),0.5,1.35,0.15,2.9,'door')
    s.box(-1.05,-0.8,-3.85,-3.45,0,3.25,mat='trim'); s.box(0.8,1.05,-3.85,-3.45,0,3.25,mat='trim')
    s.box(-1.05,1.05,-3.85,-3.45,3.0,3.3,mat='trim')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.8m/total 4.6m from nomination form, documented dimensions and photo proportion; flat roofs pale behind parapets where applicable.",photo_credit="NRHP nomination text/photos or substitute cited in README")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
