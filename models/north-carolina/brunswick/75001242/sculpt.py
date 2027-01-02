#!/usr/bin/env python3
"""Bald Head Island Lighthouse (75001242), S of Southport on Smith Island at Bald Head, Southport.
Evidence: NPS Text/Photos PDFs are not-digitized placeholders (22151 B). Substitute web extract (Wikipedia/USCG via search): 1817 octagonal stuccoed-brick tower, 110 ft (33.5 m), 36 ft (11 m) wide at base tapering to 14.25 ft at top, mottled stucco originally whitewashed, stone plaque over entrance, lantern room offset, six windows spiralling up (nomination summary). Keeper's quarters are a separate footprint and are not modelled.
MATCH: Chosen candidate 0: score 48.0, dist 13.3 m, area 91.0 m2, name 'Bald Head Lighthouse' (name-sim 0.85); margin 7.0 over Keeper's Quarters (41.0, rejected: separate building). 10.6x10.4 m footprint matches documented 11 m base diameter.
Frame: u width 10.6m at 0deg, v depth 10.4m. Anchor = footprint ring vertex-mean, never NRHP point.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="75001242"; NAME='Bald Head Island Lighthouse'; GERS="9c31cdc9-58bf-4042-be85-82062af40bc9"
ANG=0; EAVE=27.0; TOTAL=33.5; W=10.6; D=10.4
WALL=[0.86, 0.82, 0.74, 1]; ROOF=[0.16, 0.17, 0.19, 1]; ACCENT=[0.25, 0.27, 0.3, 1]; TEXTURE="stucco"
ANCHOR=(-78.00035548888889,33.87353091111111)
FOOTPRINTS=[{'gersId': '9c31cdc9-58bf-4042-be85-82062af40bc9', 'version': 3, 'outline': [[-78.0002934, 33.8735464], [-78.0003269, 33.8735747], [-78.0003746, 33.8735746], [-78.0003951, 33.873557], [-78.0004078, 33.8735461], [-78.0004076, 33.8735089], [-78.0003742, 33.8734806], [-78.0003265, 33.8734807], [-78.0002933, 33.8735092], [-78.0002934, 33.8735464]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000a000000e6d99bce048053c0efc4515ed0ef4040c8331e5b058053c0778eb74bd1ef4040f1af2f23068053c0e2cee04ad1ef404009652b79068053c08f183db7d0ef404074ea6fae068053c03086cd5bd0ef4040df2a99ad068053c0e921bf23cfef4040c7308221068053c061585936ceef40409eb47059058053c0f6173037ceef40401b7a30ce048053c0a8604326cfef4040e6d99bce048053c0efc4515ed0ef4040",-78.00035548888889,33.87353091111111)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
def build():
    s=UVSculptor(PTS,T,_th)
    # Continuous octagonal taper: 10.6 m across at base (footprint) to
    # documented 14.25 ft = 4.34 m across at the 27 m gallery; lantern,
    # cone and finial finish at the documented 110 ft = 33.5 m total.
    s.B.g.cylinder("wall",[0,0,0],5.3,27.0,segments=8,radius_top=2.17)
    s.cyl(0,0,5.34,0,0.8,mat='trim',seg=8)  # dressed-stone base course
    s.cyl(0,0,2.55,27.0,27.45,mat='trim',seg=8)  # gallery deck
    pts=[(2.42*math.cos(math.radians(22.5+45*i)),2.42*math.sin(math.radians(22.5+45*i))) for i in range(8)]
    for i in range(8):  # gallery rail all round
        s.rail((pts[i],pts[(i+1)%8]),27.45,28.35,n=3)
    s.cyl(0.3,0,1.35,27.45,30.1,mat='accent',seg=8)  # offset lantern room
    for i in range(8):  # lantern glazing bars
        a=math.radians(22.5+45*i)
        s.column(0.3+1.35*math.cos(a),1.35*math.sin(a),27.45,30.1,0.05,mat='trim')
    s.cone(0.3,0,1.62,30.1,33.25,mat='roof',seg=8)
    s.column(0.3,0,33.1,33.5,0.06,mat='trim')  # finial, top = 33.5 m total
    F=((-1,4.82),(1,4.82))  # entrance on the octagon face (apothem ~4.9 m)
    s.win(F,0.5,1.3,0.1,2.7,'door')
    s.box(-0.8,0.8,4.78,4.96,3.0,3.7,mat='trim')  # stone plaque over entrance
    for a,h in ((67.5,5),(22.5,9),(-22.5,13),(-67.5,17),(-112.5,21),(157.5,24.5)):
        # six spiral stair windows, flush sash on the tapered face
        r=5.3+(2.17-5.3)*(h+0.6)/27.0; ap=r*math.cos(math.radians(22.5))
        c=(ap*math.cos(math.radians(a)),ap*math.sin(math.radians(a)))
        tg=(-math.sin(math.radians(a)),math.cos(math.radians(a)))
        seg=((c[0]-tg[0],c[1]-tg[1]),(c[0]+tg[0],c[1]+tg[1]))
        s.win(seg,0.5,0.55,h,h+1.2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 27.0m/total 33.5m from documented storeys/form and footprint proportion; inference flagged in README.",photo_credit="NPS nomination not digitized; substitute source cited in README")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
