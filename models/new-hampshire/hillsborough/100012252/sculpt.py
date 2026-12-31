#!/usr/bin/env python3
"""Kalil House (100012252), 117 Heather Street, Manchester.
Evidence: Not digitized at NPS (placeholder PNG); no Mapillary pano. Web/Currier/NH DHR: Frank Lloyd Wright 1955-57 Usonian Automatic, single-story modular concrete textile blocks (2580), L-shaped plan, flat roof deep overhangs, rows of rectangular window openings between blocks, Cherokee-red slab, carport + small guest/storage house (separate footprint, not modelled).
MATCH: confident point-in-footprint: score90 dist0 area228.9 L-shaped outline modelled as prism; REJECTED a7a70cc5 36.5m2 guest house 24.8m as primary. Overture 2026-12-16.0. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 38deg from east. No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="100012252"; NAME='Kalil House'; GERS="21aeb13b-b9db-403e-b605-f42c17fb1411"
ANG=38; EAVE=3.4; TOTAL=3.7
WALL=[0.78, 0.72, 0.62, 1]; ROOF=[0.42, 0.38, 0.34, 1]; ACCENT=[0.45, 0.28, 0.2, 1]; TEXTURE="ashlar"
ANCHOR=(-71.46534803125, 43.02145836875)
FOOTPRINTS=[{'gersId': '21aeb13b-b9db-403e-b605-f42c17fb1411', 'version': 2, 'outline': [[-71.4651991, 43.0214869], [-71.4652367, 43.0215216], [-71.4653381, 43.0214631], [-71.465375, 43.0214972], [-71.4653617, 43.0215049], [-71.4654256, 43.021564], [-71.4654804, 43.0215324], [-71.4653981, 43.0214561], [-71.4654368, 43.0214338], [-71.4654232, 43.0214212], [-71.4654452, 43.0214085], [-71.4653673, 43.0213364], [-71.4652783, 43.0213878], [-71.4653065, 43.0214139], [-71.4652446, 43.0214497], [-71.4652519, 43.0214564], [-71.4651991, 43.0214869]]}]
UVPTS=[(11.49, -4.98), (11.44, -0.07), (0.96, -0.09), (0.91, 4.73), (2.29, 4.74), (2.21, 13.09), (-3.45, 13.08), (-3.37, 2.31), (-7.37, 2.31), (-7.35, 0.53), (-9.63, 0.52), (-9.54, -9.66), (-0.33, -9.64), (-0.36, -5.95), (6.04, -5.94), (6.03, -4.99)]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000110000003c2872d2c5dd51c06e652e15c082454089d92670c6dd51c02c144438c18245404c457419c8dd51c00f49884dbf824540105839b4c8dd51c0507a956bc0824540e793707cc8dd51c0141a2dacc082454028ae7488c9dd51c0ae62f19bc282454075bb4d6ecadd51c0f6e6dc92c1824540b7c71c15c9dd51c05de6cf12bf824540b7966eb7c9dd51c0b603bf57be8245402eb3637ec9dd51c075b80ceebd8245402205aadac9dd51c09fad8383bd8245402e88ed93c8dd51c0711bb226bb8245407682a21ec7dd51c046c4ded5bc8245407007ea94c7dd51c00417d0b0bd82454000694991c6dd51c0270120ddbe824540b8b9e7afc6dd51c01b255415bf8245403c2872d2c5dd51c06e652e15c0824540",-71.46534803125,43.02145836875)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    s.prism(UVPTS,0,3.4,mat='wall')
    # Stage-5: uniform 0.9m deep overhang following the L outline (miter-offset
    # polygon), replacing the 1.05-scaled roof and the floating bbox band frame.
    ROOFPTS=[(12.4,-5.88),(12.33,0.83),(1.85,0.81),(1.82,3.84),(3.2,3.85),(3.1,13.99),(-4.36,13.98),(-4.28,3.21),(-8.28,3.21),(-8.26,1.43),(-10.54,1.42),(-10.43,-10.56),(0.58,-10.54),(0.55,-6.85),(6.95,-6.84),(6.94,-5.89)]
    s.prism(ROOFPTS,3.4,3.75,mat='roof',cap='roof')
    for i in range(len(ROOFPTS)):  # Cherokee-red fascia following the roof edge
        s.seg(ROOFPTS[i],ROOFPTS[(i+1)%len(ROOFPTS)],3.28,3.42,'accent',0.02)
    for i in range(len(UVPTS)):  # red slab edge + textile-block coursing, following the outline
        a,b=UVPTS[i],UVPTS[(i+1)%len(UVPTS)]
        s.seg(a,b,0,0.28,'accent',0.03); s.seg(a,b,1.12,1.2,'trim',0.02); s.seg(a,b,2.24,2.32,'trim',0.02)
    # rows of rectangular openings between textile blocks on the long edges
    for i in (1,4,6,10,11,13):
        a,b=UVPTS[i],UVPTS[(i+1)%len(UVPTS)]
        n=max(2,int(((b[0]-a[0])**2+(b[1]-a[1])**2)**0.5/1.35))
        for k in range(n): s.win((a,b),(k+0.5)/n,0.6,0.75,2.95)
    s.win((UVPTS[13],UVPTS[14]),0.5,1.0,0.1,2.5,'door')
    # integral carport flush with the east edge, roof at main-roof height
    s.box(11.45,14.4,-4.95,-0.1,3.15,3.45,mat='roof')
    s.column(14.1,-4.6,0,3.15,0.14,mat='accent'); s.column(14.1,-0.4,0,3.15,0.14,mat='accent')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.4m/total 3.7m from nomination form/story count + photo proportion; no Overture height used.",photo_credit="NRHP nomination / NH DHR / Mapillary CC BY-SA where noted in README")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
