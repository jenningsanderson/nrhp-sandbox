#!/usr/bin/env python3
"""Barnes, Jonathan, House (82001680), North Rd., Hillsborough Center.
Evidence read/viewed: NPS nomination Section 7 text + Photos PDF (cache-hillsborough-3). 2.5-story gable frame double house, five-bay south facade 9/6 sash original clapboard, central doorway transom Tuscan pilasters entablature triangular pediment, smaller 6/6 hall window above, full classical cornice crown/bed returns, fieldstone foundation, two brick chimneys, west elevation to North Road three windows/floor (middle smaller) + attic, rear irregular six-bay first/three-bay second; east additions (kitchen/chamber + one-story shop) not in chosen footprint, flagged. Photo1 south+west, photo2 rear/ell/shed.
MATCH: assumptive: score32.6 dist7.4 area160 rectangular 14.3x11.4 five-bay main-house footprint nearest <=25m; REJECT 61551fda SW irregular 241m2 across/away from North Rd frontage as barn/neighbour; identity_held=true, east additions absent from footprint. GERS b537ded7-a0df-413b-9f86-11335292adb0 v4 score32.6 dist7.4m area159.7m2, Overture 2026-12-16.0. Anchor=footprint ring vertex-mean, never NRHP point.
Frame: u at -7.4deg from east, dimensions explicit in build(). No procedural generator.
Heights eave 6.8m total 9.8m from nomination form/photo proportion.
"""
import math, sys
from pathlib import Path
REF="82001680"; NAME='Barnes, Jonathan, House'; GERS="b537ded7-a0df-413b-9f86-11335292adb0"
ANG=-7.4; EAVE=6.8; TOTAL=9.8
WALL=[0.94, 0.92, 0.87, 1]; ROOF=[0.36, 0.34, 0.33, 1]; ACCENT=[0.42, 0.26, 0.2, 1]; TEXTURE="clapboard"
ANCHOR=(-71.93329175, 43.147769249999996)
FOOTPRINTS=[{'gersId': 'b537ded7-a0df-413b-9f86-11335292adb0', 'version': 4, 'outline': [[-71.933195, 43.147811], [-71.933369, 43.147829], [-71.933388, 43.147727], [-71.933215, 43.14771], [-71.933195, 43.147811]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000009b728577b9fb51c0997e8978eb9245406a865451bcfb51c04033880fec924540a59e05a1bcfb51c03cdee4b7e8924540bf4868cbb9fb51c065a54929e89245409b728577b9fb51c0997e8978eb924540",-71.93329175,43.147769249999996)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-7.15,7.15,-5.7,5.7,0,6.8); s.roof_gable(-7.15,7.15,-5.7,5.7,6.8,9.8,axis='u',over=0.35)

    F=((-7.15,-5.7),(7.15,-5.7)); B=((7.15,5.7),(-7.15,5.7))
    for u in (-5.4,-2.7,2.7,5.4):
        s.win(F,(u+7.15)/14.3,0.95,1.0,3.3); s.win(F,(u+7.15)/14.3,0.95,4.1,6.3)
    s.win(F,0.5,1.15,0.3,3.1,'door'); s.win(F,0.5,0.75,4.3,6.1)
    for u in (-5.4,-3.2,-1,1.2,3.4,5.6): s.win(B,(7.15-u)/14.3,0.85,1.0,3.2)
    for u in (-4.5,0,4.5): s.win(B,(7.15-u)/14.3,0.95,4.1,6.3)
    s.win(B,0.5,1.05,0.3,3.0,'door')
    for v in (-3.6,0,3.6):
        s.win(((-7.15,5.7),(-7.15,-5.7)),(5.7-v)/11.4,0.8 if v==0 else 0.95,1.0,3.3)
        s.win(((-7.15,5.7),(-7.15,-5.7)),(5.7-v)/11.4,0.8 if v==0 else 0.95,4.1,6.3)
    s.win(((-7.15,5.7),(-7.15,-5.7)),0.5,0.75,7.2,8.7)  # east elevation is party wall to additions, no invented windows (stage5)

    s.chimney(-4.4,0,8.2,10.7,0.85,mat='accent'); s.chimney(4.4,0,8.2,10.7,0.85,mat='accent')
    s.band(-7.15,7.15,-5.7,5.7,6.35,6.8,mat='trim',off=0.12)
    s.band(-7.15,7.15,-5.7,5.7,0,0.55,mat='accent',off=0.08)
    for u in (-0.95,0.95): s.box(u-0.16,u+0.16,-5.92,-5.68,0.3,3.35,mat='trim')  # flat Tuscan pilasters, not columns (stage5)
    for u in (-6.15,-4.65,-3.45,-1.95,1.95,3.45,4.65,6.15):
     s.box(u-0.2,u+0.2,-5.84,-5.7,1.0,3.3,mat='roof'); s.box(u-0.2,u+0.2,-5.84,-5.7,4.1,6.3,mat='roof')  # shutters
    s.box(-7.35,-6.95,-5.95,5.95,6.35,6.8,mat='trim'); s.box(6.95,7.35,-5.95,5.95,6.35,6.8,mat='trim')  # classical cornice returns
    s.walls(7.15,12.5,-3.5,2.5,0,4.6); s.roof_gable(7.15,12.5,-3.5,2.5,4.6,6.1,axis='u',over=0.3)  # east kitchen/chamber addition (absent from footprint, nomination scale)
    s.walls(12.5,16.5,-2.5,2.0,0,3.0); s.roof_gable(12.5,16.5,-2.5,2.0,3.0,4.1,axis='u',over=0.3)  # one-story east shop
    for u in (8.8,11.0): s.win(((12.5,-3.5),(7.15,-3.5)),(12.5-u)/5.35,0.85,1.0,3.2)
    s.win(((16.5,-2.5),(12.5,-2.5)),0.5,1.1,0.3,2.7,'door'); s.win(((16.5,2.0),(16.5,-2.5)),0.5,0.85,1.0,2.6)
    s.box(-1.25,1.25,-6.25,-5.7,3.35,3.65,mat='trim'); s.pyramid(0,-5.95,1.3,0.35,3.65,4.15,mat='trim')
    s.steps(F,0.5,w=1.9,top=0.35,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.8m/total 9.8m from nomination form + photo proportion; no Overture height used.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
