#!/usr/bin/env python3
"""Golden Valley County Courthouse (1923), Beach. Evidence read/viewed:
nomination description + Photos PDF (from northwest, 1984): faces east, raised
basement + two main stories, broad frieze, hipped roof, projecting entrance bay
with Federal Revival detail - double wooden pilasters under ornamental
entablature, Palladian window (brick pilasters + arch), broken pedimented
gable at summit, keystones, white masonry sill bands both stories, brick
quoins, 1981 replacement sash. Nomination plan 43x76 ft + 8x22 ft entry;
chosen footprint (639 m2) is roughly double that plan - merged/expanded east
lobe - so stage-5: historic composition modelled at documented 43x76 ft + 8x22 ft entry inside the footprint, merged lobe unmodelled and
footprint fit is flagged held-candidate. Anchor = footprint ring vertex-mean.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="85002983"; NAME="Golden Valley County Courthouse"; GERS="72a29425-1012-42a2-ad51-c10564e41d5d"
ANG=0; EAVE=10.6; TOTAL=13.4
WALL=[0.3, 0.16, 0.13, 1]; ROOF=[0.38, 0.34, 0.3, 1]; ACCENT=[0.3, 0.22, 0.18, 1]; TEXTURE="brick"
ANCHOR=(-104.00443505999999,46.91344058)
FOOTPRINTS=[
 {'gersId': '72a29425-1012-42a2-ad51-c10564e41d5d', 'version': 1, 'outline': [[-104.0044653, 46.9133291], [-104.0044209, 46.9133279], [-104.0044167, 46.9133995], [-104.0044063, 46.9133992], [-104.0042803, 46.9133957], [-104.0042721, 46.9135338], [-104.0044016, 46.9135373], [-104.0043996, 46.9135712], [-104.0046367, 46.9135778], [-104.0046511, 46.9133343], [-104.0044653, 46.9133291]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000b000000e15dd32849005ac0187ecbf7e7744740cf3a996e48005ac01e83baede77447409983fb5c48005ac064575a46ea7447405e995c3148005ac0a618d643ea7447401821e12046005ac04de77926ea74474041727cfe45005ac03365f1acee7447403403a61d48005ac08c964dcaee7447406487421548005ac0a348ade6ef74474021b7baf74b005ac002ad0a1ef0744740fd9820344c005ac054686a23e8744740e15dd32849005ac0187ecbf7e7744740",-104.00443505999999,46.91344058)
T,_th=uv_transform(ANG)

def build():
    s=UVSculptor(PTS,T,_th)
    # Stage-5: historic composition at documented size (43x76 ft main =
    # 13.1x23.2 m, 8x22 ft entry = 2.4x6.7 m) inside the oversize/merged
    # footprint; the merged east lobe is not spread over / not modelled.
    s.walls(-16.4,-3.3,-9.9,13.3,0,10.6)
    s.walls(-3.3,-0.9,-1.65,5.05,0,10.6)
    s.roof_hip(-16.4,-3.3,-9.9,13.3,10.6,13.4,inset=5.2,over=0.55)
    # identity: Federal Revival entry bay on east front (centre y=1.7)
    s.win(((-0.9,-1.65),(-0.9,5.05)),0.5,1.9,2.0,5.0,"door")
    s.win(((-0.9,-1.65),(-0.9,5.05)),0.5,1.8,6.6,9.7,"arch")   # Palladian centre
    for yy in (-0.55,3.95):
        s.win(((-0.9,-1.65),(-0.9,5.05)),(yy+1.65)/6.7,0.75,6.6,9.2)
    for yy in (-7.5,-4.5,7.9,10.9):                          # exposed main east wall
        for h0,h1 in ((3.3,5.9),(7.0,9.5)):
            s.win(((-3.3,-9.9),(-3.3,13.3)),(yy+9.9)/23.2,1.25,h0,h1)
    for xx in (-14.5,-11.5,-8.5,-5.5):
        for h0,h1 in ((3.3,5.9),(7.0,9.5)):
            s.win(((-16.4,13.3),(-3.3,13.3)),(xx+16.4)/13.1,1.25,h0,h1)
            s.win(((-3.3,-9.9),(-16.4,-9.9)),(-3.3-xx)/13.1,1.25,h0,h1)
    for yy in (-7.5,-3.5,0.5,4.5,8.5,11.5):
        for h0,h1 in ((3.3,5.9),(7.0,9.5)):
            s.win(((-16.4,13.3),(-16.4,-9.9)),(13.3-yy)/23.2,1.25,h0,h1)
    # materials: raised basement, white string courses/frieze, pilasters,
    # entablature, broken-pedimented gable (two raking trim slabs, centre
    # notch) over the Palladian window, quoins, keystone
    s.band(-16.4,-3.3,-9.9,13.3,0,2.1,mat="accent",off=0.09)
    s.band(-3.3,-0.9,-1.65,5.05,0,2.1,mat="accent",off=0.09)
    for z in (3.05,6.75):
        s.band(-16.4,-3.3,-9.9,13.3,z,z+0.3,mat="trim",off=0.11)
        s.band(-3.3,-0.9,-1.65,5.05,z,z+0.3,mat="trim",off=0.11)
    s.band(-16.4,-3.3,-9.9,13.3,9.85,10.6,mat="trim",off=0.16)
    s.band(-3.3,-0.9,-1.65,5.05,9.85,10.6,mat="trim",off=0.16)
    for yy in (-1.3,-0.45,3.85,4.7):                         # double wooden pilasters
        s.box(-0.9,-0.56,yy-0.17,yy+0.17,2.0,5.9,mat="trim")
    s.box(-0.95,-0.45,-1.85,5.25,5.9,6.45,mat="trim")        # entablature
    s.roof_gable(-3.6,-0.55,-2.1,5.5,10.55,12.15,axis="u",over=0.12,gable="wall",mat="roof")
    for yy0,yy1,zz in ((-2.0,0.9,11.05),(2.5,5.4,11.05)):     # broken pediment raking slabs
        s.box(-0.75,-0.4,yy0,yy1,zz,zz+0.42,mat="trim")
    s.box(-0.75,-0.4,1.45,1.95,9.55,10.05,mat="trim")        # Palladian keystone
    s.steps(((-0.9,-1.65),(-0.9,5.05)),0.5,w=3.2,top=2.0,n=6)
    for cx,cy in ((-16.4,-9.9),(-16.4,13.3),(-3.3,-9.9),(-3.3,13.3)):
        for k in range(6):
            s.box(cx-0.24,cx+0.24,cy-0.24,cy+0.24,2.3+k*1.35,2.85+k*1.35,mat="trim")
    s.chimney(-14.6,11.2,10.6,14.6,w=1.2)
    return s

SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 10.6m/ridge 13.4m from 1984 photo (raised basement + 2 stories); no Overture height used.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
