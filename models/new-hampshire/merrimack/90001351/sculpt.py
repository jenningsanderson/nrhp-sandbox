#!/usr/bin/env python3
"""Loudon Town Hall (90001351), Jct. of Clough Hill and Youngs Hill Rds., Loudon.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (text+photos). Loudon Town Hall 1779/1847 Greek Revival, 2.5-story gable main block corrugated metal roof, SE gable main facade 3 bays by tall pilasters, centre double six-panel doors granite steps, side bays 12/12 first + stained-glass second, centre second windowless lettering (not modelled), pedimented box cornice windowless gable. SW/NE lateral 5-bay first 12/12 (NE one side door/ramp/fire escape, simplified), 4 stained second. NW rear 2+2+9/6 attic. Two-stage square belfry astride ridge at SE: clapboard base, flush belfry rectangular openings bell, low pyramidal roof railing, tall pyramidal spire globe/weathervane. Brick chimney NE slope below tower. Photo1 SW+SE viewed.
MATCH: Assumptive identity_held: score33.4 (just under 34) but nearest dist6.6m, 14.9x18.7m 275.5m2 at Clough/Youngs Hill junction, SE gable orientation converges; next 428m2 at 36m rejected oversize/far.
Frame: u 14.98m NE along SE facade at 58.3deg, v 18.68m NW depth, SE front v=-9.34. Anchor = footprint ring vertex-mean, never NRHP point.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="90001351"; NAME="Loudon Town Hall"; GERS="053c40e0-6be1-44cb-b95d-c701f8129fd0"
ANG=58.3; EAVE=7.3; TOTAL=19.6  # stage-5: taller slender spire
WALL=[0.95, 0.94, 0.9, 1]; ROOF=[0.42, 0.44, 0.45, 1]; ACCENT=[0.48, 0.29, 0.21, 1]; TEXTURE="clapboard"  # brick-tone accent/chimney (stage-5)
ANCHOR=(-71.43063885000001,43.33270345)
FOOTPRINTS=[
 {'gersId': '053c40e0-6be1-44cb-b95d-c701f8129fd0', 'version': 2, 'outline': [[-71.4306892, 43.3328045], [-71.4307855, 43.3326902], [-71.4305885, 43.3326024], [-71.4304922, 43.3327167], [-71.4306892, 43.3328045]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000632f6f6990db51c017bb7d5699aa4540d38558fd91db51c09059ac9795aa4540286211c38edb51c01a4927b792aa4540b80b282f8ddb51c0a1aaf87596aa4540632f6f6990db51c017bb7d5699aa4540",-71.43063885000001,43.33270345)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-7.49,7.49,-9.34,9.34,0,EAVE)
    s.roof_gable(-7.49,7.49,-9.34,9.34,EAVE,10.3,axis='v',over=0.35)
    s.walls(-1.75,1.75,-9.15,-5.65,8.0,11.6)  # belfry base astride ridge near SE front
    s.walls(-1.35,1.35,-8.75,-6.05,11.6,14.2)  # belfry stage
    F=((-7.49,-9.34),(7.49,-9.34)); Bk=((7.49,9.34),(-7.49,9.34)); Lf=((-7.49,9.34),(-7.49,-9.34)); Rt=((7.49,-9.34),(7.49,9.34))
    s.win(F,0.5,1.9,0.25,3.1,'door')
    for t in (0.20,0.80): s.win(F,t,1.15,1.1,3.5); s.win(F,t,1.15,4.5,6.7)
    for i in range(5):
        t=(i+0.5)/5; s.win(Lf,t,1.1,1.1,3.5); s.win(Rt,t,1.1,1.1,3.5)
    for i in range(4):
        t=0.3+i*0.2; s.win(Lf,t,1.1,4.5,6.7); s.win(Rt,t,1.1,4.5,6.7)
    for t in (0.32,0.68): s.win(Bk,t,1.1,1.1,3.5); s.win(Bk,t,1.1,4.5,6.7)
    s.win(Bk,0.5,0.9,7.7,8.9)
    for seg in (((-1.35,-8.75),(1.35,-8.75)),((1.35,-8.75),(1.35,-6.05)),((1.35,-6.05),(-1.35,-6.05)),((-1.35,-6.05),(-1.35,-8.75))):
        s.win(seg,0.5,0.85,12.3,13.7)  # belfry openings, shrunk (stage-5)
    s.band(-7.49,7.49,-9.34,9.34,6.85,7.3,mat='trim',off=0.1)
    s.band(-7.49,7.49,-9.34,9.34,0,0.6,mat='accent',off=0.07)
    for u in (-7.2,-2.5,2.5,7.2): s.box(u-0.28,u+0.28,-9.52,-9.34,0,7.0,mat='trim')  # front pilasters
    s.box(-2.0,2.0,-9.4,-5.4,11.35,11.65,mat='trim')
    s.box(-1.65,1.65,-9.05,-5.75,14.2,14.55,mat='trim')  # belfry cornice
    s.pyramid(0,-7.4,1.55,1.55,14.55,15.15)  # low pyramidal belfry roof
    for seg in (((-1.6,-9.0),(1.6,-9.0)),((1.6,-9.0),(1.6,-5.8)),((1.6,-5.8),(-1.6,-5.8)),((-1.6,-5.8),(-1.6,-9.0))):
        s.rail(seg,14.55,15.05,n=7)  # belfry railing (stage-5)
    s.pyramid(0,-7.4,0.55,0.55,14.9,TOTAL-0.4)  # tall slender spire (stage-5: 4.3m rise, was stubby)
    s.cyl(0,-7.4,0.16,TOTAL-0.45,TOTAL,mat='accent',seg=8)  # globe/weathervane stub
    s.chimney(3.4,-4.6,8.6,10.9,0.7,mat='accent')  # NE slope chimney
    s.steps(((-7.49,-9.34),(7.49,-9.34)),0.5,w=2.6,top=0.35,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.3m/ridge 10.3m/belfry-spire total 17.2m from photo proportion vs 15m facade.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
