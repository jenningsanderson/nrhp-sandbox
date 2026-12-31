#!/usr/bin/env python3
"""Hotel Idaho (84001042), 482 W. C St., Idaho Falls, Idaho.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-tranche2-9). 1917 three-story brick Renaissance Revival hotel, stepped parapet rusticated coping, pedimented section over two front bays + first side bay, diamond/rectangular concrete panels (plain, no lettering), denticulated cornice, raised brick pilasters, Chicago windows upper, rusticated sills, side three bays, segmental-arch east windows. Photo from south.
MATCH: Point-in-footprint score90, L footprint 36.9x19.3m modelled as front block + rear wing following outline notch. Rejected Bank of Idaho/Museum name-similar.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 61deg, model block 36.9x19.3m; merged/addition extents inset/demoted as noted.
No procedural generator; explicit dimensions from evidence. Plain dark sash/arch openings, seated features, no X/star/diamond muntins."""
import math, sys
from pathlib import Path
REF="84001042"; NAME='Hotel Idaho'; GERS="03e85e6f-6c65-4e41-89c4-6913d55fdc87"
ANG=61; EAVE=11.2; TOTAL=13.9
MU0=-22.3; MU1=14.6; MV0=-8.0; MV1=11.3; W=MU1-MU0; D=MV1-MV0
WALL=[0.52, 0.3, 0.22, 1]; ROOF=[0.27, 0.25, 0.23, 1]; ACCENT=[0.10,0.14,0.18,1]; TEXTURE="brick"
ANCHOR=(-112.0401300,43.4950380)
FOOTPRINTS=[{'gersId': '03e85e6f-6c65-4e41-89c4-6913d55fdc87', 'version': 2, 'outline': [[-112.0399566, 43.4951184], [-112.0401647, 43.4952029], [-112.0403824, 43.4949098], [-112.0402274, 43.4948493], [-112.040051, 43.4950836], [-112.0399977, 43.4950637], [-112.0399566, 43.4951184]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000007000000999020a68e025cc0edd22b0a60bf4540093df60e92025cc0333102cf62bf454060d50fa095025cc026bc4e3459bf4540cdd9f11593025cc068f9cb3857bf454004cb113290025cc09a643fe65ebf4540935a83528f025cc0e877503f5ebf4540999020a68e025cc0edd22b0a60bf4540",-112.0401300,43.4950380)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def winS(u,w,h0,h1,kind='rect',v=None):
        v=MV0 if v is None else v; s.win(((MU0,v),(MU1,v)),(u-MU0)/W,w,h0,h1,kind,mat='accent')
    def winN(u,w,h0,h1,kind='rect',v=None):
        v=MV1 if v is None else v; s.win(((MU1,v),(MU0,v)),(MU1-u)/W,w,h0,h1,kind,mat='accent')
    def winE(v,w,h0,h1,kind='rect',u=None):
        u=MU1 if u is None else u; s.win(((u,MV0),(u,MV1)),(v-MV0)/D,w,h0,h1,kind,mat='accent')
    def winW(v,w,h0,h1,kind='rect',u=None):
        u=MU0 if u is None else u; s.win(((u,MV1),(u,MV0)),(MV1-v)/D,w,h0,h1,kind,mat='accent')
    s.walls(7.5,14.6,-8.0,11.3,0,EAVE)
    s.walls(-22.3,7.5,-3.2,11.3,0,EAVE)
    s.box(7.85,14.25,-7.65,10.95,EAVE,11.65,mat='roof')
    s.box(-21.95,7.15,-2.85,10.95,EAVE,11.65,mat='roof')
    # Chicago windows on the two front bays: wide centre + plain side lights
    for v in (-3.5,4.5):
        winE(v,3.2,0.4,3.4)
        for h in (4.6,8.0):
            winE(v,2.2,h,h+2.4); winE(v-1.75,0.75,h,h+2.4); winE(v+1.75,0.75,h,h+2.4)
    winE(0.5,1.8,0.2,3.2,'door')
    for u in (-18,-11,-4,3,10):
        winN(u,1.7,0.45,3.3,'arch')
        for h in (4.6,8.0): winN(u,1.6,h,h+2.4,'arch')
    for u in (-18,-11,-4): winS(u,1.6,4.6,7.0,'arch',v=-3.2)
    for u in (-18,-11,-4,3): winS(u,1.6,0.5,3.2,'arch',v=-3.2)
    # raised brick pilasters, front and side, with trim capitals
    for v in (-7.5,0.5,8.6):
        s.box(MU1-0.05,MU1+0.52,v-0.68,v+0.68,0,EAVE,mat='wall')
        s.box(MU1-0.05,MU1+0.62,v-0.84,v+0.84,10.2,10.75,mat='trim')
        s.box(MU1-0.05,MU1+0.6,v-0.8,v+0.8,0,0.7,mat='trim')
    for u in (-21.6,-14.5,-7.5,-0.5,6.5,13.6):
        s.box(u-0.68,u+0.68,11.2,11.82,0,EAVE,mat='wall')
        s.box(u-0.84,u+0.84,11.2,11.92,10.2,10.75,mat='trim')
        s.box(u-0.8,u+0.8,11.2,11.9,0,0.7,mat='trim')
    # denticulated cornice
    s.band(7.5,14.6,-8.0,11.3,10.6,11.2,mat='trim',off=0.22)
    s.band(-22.3,7.5,-3.2,11.3,10.6,11.2,mat='trim',off=0.22)
    s.brackets(((MU1+0.16,-8),(MU1+0.16,11.3)),10.6,n=13)
    s.brackets(((-22.3,11.46),(14.6,11.46)),10.6,n=20)
    # stepped parapet with rusticated coping; pedimented front + first side bay
    s.box(MU1-0.4,MU1+0.1,-8,11.3,EAVE,12.05,mat='wall')
    s.box(-22.3,14.6,10.9,11.4,EAVE,12.05,mat='wall')
    s.box(MU1-0.5,MU1+0.2,-8,11.3,12.05,12.25,mat='trim')
    s.box(-22.3,14.6,10.8,11.5,12.05,12.25,mat='trim')
    # stepped pedimented sections: shoulder steps up to a raised centre
    s.box(MU1-0.45,MU1+0.15,-5.4,6.4,EAVE,12.55,mat='wall')
    s.box(MU1-0.45,MU1+0.15,-4.4,5.4,EAVE,13.05,mat='wall')
    s.box(MU1-0.55,MU1+0.25,-4.4,5.4,13.05,13.25,mat='trim')
    s.box(5.9,14.6,10.85,11.45,EAVE,12.55,mat='wall')
    s.box(7.0,14.6,10.85,11.45,EAVE,13.05,mat='wall')
    s.box(7.0,14.6,10.75,11.55,13.05,13.25,mat='trim')
    # concrete panels (plain): rectangles flanking a stepped diamond, front + side
    for v in (-2.9,3.9):
        s.box(MU1+0.15,MU1+0.34,v-1.35,v+1.35,11.65,12.6,mat='trim')
    for w,h0,h1 in ((0.7,11.55,11.85),(1.45,11.85,12.35),(0.7,12.35,12.65)):
        s.box(MU1+0.15,MU1+0.34,0.5-w/2,0.5+w/2,h0,h1,mat='trim')
    for u in (8.4,10.7,13.0):
        s.box(u-0.75,u+0.75,11.45,11.64,11.65,12.6,mat='trim')
    s.box(MU1-0.05,MU1+0.3,-8,11.3,3.55,4.0,mat='trim')
    s.chimney(-7,8.6,10.6,TOTAL,1.3,mat='wall')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 11.2m/pediment 13.25m/chimney total 13.9m from nomination stories/dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
