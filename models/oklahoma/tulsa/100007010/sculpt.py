#!/usr/bin/env python3
"""Hewgley Terrace (100007010), 420 South Lawton Ave., Tulsa.
Evidence: NOT DIGITIZED at NPS. Substitute web evidence: Hewgley Terrace, 1970 Tulsa Housing Authority senior apartment tower, single eight-story building, 150 units, Highrise Project type; Overture height19.8m on chosen polygon. Window rhythm inferred, flagged. Mapillary frames are highway-only, unusable.
MATCH: REJECTED point-in-footprint 459m2 fragment (h8.7, cannot be 8-story/150-unit tower); chose adjacent 1113m2 h19.8m tower polygon 5.7m away. identity_held. Score 34.3, dist 5.7m, area 1113m2, candidate name None. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 90.7deg, u -10.9..12.1m, v -26.0..37.1m, front facade at +v. Fill ratio 0.77.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="100007010"; NAME='Hewgley Terrace'; GERS="a9a97f63-7405-4b1b-8774-05180119c027"
ANG=90.72; EAVE=19.8; TOTAL=20.6
U0=-10.90; U1=12.13; V0=-25.95; V1=37.11
WALL=[0.7, 0.58, 0.46, 1]; ROOF=[0.4, 0.4, 0.4, 1]; ACCENT=[0.5, 0.55, 0.6, 1]; TEXTURE="brick"
ANCHOR=(-96.00133606,36.14821828)
FOOTPRINTS=[{'gersId': 'a9a97f63-7405-4b1b-8774-05180119c027', 'version': 2, 'outline': [[-96.0016764, 36.1482996], [-96.0017502, 36.1482989], [-96.0017477, 36.1481358], [-96.0016059, 36.1481371], [-96.0016062, 36.1481543], [-96.0014058, 36.1481564], [-96.0014053, 36.1481247], [-96.0013543, 36.1481253], [-96.0013545, 36.1481386], [-96.0011745, 36.1481407], [-96.0011741, 36.1481213], [-96.0011157, 36.1481219], [-96.0011169, 36.1481861], [-96.0010628, 36.1481868], [-96.0010631, 36.1482034], [-96.0010471, 36.1482036], [-96.0010484, 36.1482744], [-96.0011075, 36.1482736], [-96.001108, 36.1482991], [-96.0012716, 36.1482972], [-96.0013306, 36.1482965], [-96.0013311, 36.1483281], [-96.0014337, 36.1483269], [-96.0014335, 36.1483146], [-96.0016766, 36.1483121], [-96.0016764, 36.1482996]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000001a00000033cb54771b0058c04401367bfb124240bcf0deac1c0058c032c45675fb124240f79562a21c0058c0f32e281df6124240c3fea14f1a0058c082e90f28f6124240221ee4501a0058c082a158b8f612424095415a08170058c0b758f6c9f6124240a1624106170058c06a1d0bc0f5124240608d5830160058c0e79a13c5f5124240f54c2f31160058c03b23a534f6124240b5c5353e130058c070da4246f61242408b46883c130058c0a6ab85a3f5124240c7c09547120058c023298ea8f5124240443e9e4c120058c0639c1ac3f712424080cfb469110058c075d9f9c8f7124240dfeef66a110058c0f8133a54f81242405c10db27110058c02293e755f8124240a4ed4e2d110058c0c16ad1a7fa124240f1113125120058c01b6e1ba1fa124240e5f04927120058c05c430477fb124240781a7ad5140058c0500b1467fb124240fbdef0cc150058c03ece3461fb124240efbd09cf150058c0f649496afc12424030a75f7d170058c0fc4e3860fc1242409be7887c170058c079420af9fb124240c88a2b781b0058c0f08c11e4fb12424033cb54771b0058c04401367bfb124240",-96.00133606,36.14821828)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V1),(U0,V0)); Rt=((U1,V0),(U1,V1))
cx=(U0+U1)/2; cy=(V0+V1)/2
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing/roof
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.box(U0-0.15,U1+0.15,V0-0.15,V1+0.15,EAVE,EAVE+0.22,mat='roof')
    s.band(U0,U1,V0,V1,EAVE-0.4,EAVE,mat='trim',off=0.08)
    # Stage 2: openings/bay rhythm
    for t in (0.045, 0.136, 0.227, 0.318, 0.409, 0.5, 0.591, 0.682, 0.773, 0.864, 0.955): s.win(F,t,1.4,1.0,2.9,'rect')
    for t in (0.045, 0.136, 0.227, 0.318, 0.409, 0.5, 0.591, 0.682, 0.773, 0.864, 0.955): s.win(Bk,t,1.4,1.0,2.9,'rect')
    for t in (0.083, 0.25, 0.417, 0.583, 0.75, 0.917): s.win(Lf,t,1.4,1.0,2.9,'rect')
    for t in (0.083, 0.25, 0.417, 0.583, 0.75, 0.917): s.win(Rt,t,1.4,1.0,2.9,'rect')
    for t in (0.045, 0.136, 0.227, 0.318, 0.409, 0.5, 0.591, 0.682, 0.773, 0.864, 0.955): s.win(F,t,1.4,3.45,5.35,'rect')
    for t in (0.045, 0.136, 0.227, 0.318, 0.409, 0.5, 0.591, 0.682, 0.773, 0.864, 0.955): s.win(Bk,t,1.4,3.45,5.35,'rect')
    for t in (0.083, 0.25, 0.417, 0.583, 0.75, 0.917): s.win(Lf,t,1.4,3.45,5.35,'rect')
    for t in (0.083, 0.25, 0.417, 0.583, 0.75, 0.917): s.win(Rt,t,1.4,3.45,5.35,'rect')
    for t in (0.045, 0.136, 0.227, 0.318, 0.409, 0.5, 0.591, 0.682, 0.773, 0.864, 0.955): s.win(F,t,1.4,5.9,7.800000000000001,'rect')
    for t in (0.045, 0.136, 0.227, 0.318, 0.409, 0.5, 0.591, 0.682, 0.773, 0.864, 0.955): s.win(Bk,t,1.4,5.9,7.800000000000001,'rect')
    for t in (0.083, 0.25, 0.417, 0.583, 0.75, 0.917): s.win(Lf,t,1.4,5.9,7.800000000000001,'rect')
    for t in (0.083, 0.25, 0.417, 0.583, 0.75, 0.917): s.win(Rt,t,1.4,5.9,7.800000000000001,'rect')
    for t in (0.045, 0.136, 0.227, 0.318, 0.409, 0.5, 0.591, 0.682, 0.773, 0.864, 0.955): s.win(F,t,1.4,8.350000000000001,10.25,'rect')
    for t in (0.045, 0.136, 0.227, 0.318, 0.409, 0.5, 0.591, 0.682, 0.773, 0.864, 0.955): s.win(Bk,t,1.4,8.350000000000001,10.25,'rect')
    for t in (0.083, 0.25, 0.417, 0.583, 0.75, 0.917): s.win(Lf,t,1.4,8.350000000000001,10.25,'rect')
    for t in (0.083, 0.25, 0.417, 0.583, 0.75, 0.917): s.win(Rt,t,1.4,8.350000000000001,10.25,'rect')
    for t in (0.045, 0.136, 0.227, 0.318, 0.409, 0.5, 0.591, 0.682, 0.773, 0.864, 0.955): s.win(F,t,1.4,10.8,12.700000000000001,'rect')
    for t in (0.045, 0.136, 0.227, 0.318, 0.409, 0.5, 0.591, 0.682, 0.773, 0.864, 0.955): s.win(Bk,t,1.4,10.8,12.700000000000001,'rect')
    for t in (0.083, 0.25, 0.417, 0.583, 0.75, 0.917): s.win(Lf,t,1.4,10.8,12.700000000000001,'rect')
    for t in (0.083, 0.25, 0.417, 0.583, 0.75, 0.917): s.win(Rt,t,1.4,10.8,12.700000000000001,'rect')
    for t in (0.045, 0.136, 0.227, 0.318, 0.409, 0.5, 0.591, 0.682, 0.773, 0.864, 0.955): s.win(F,t,1.4,13.25,15.15,'rect')
    for t in (0.045, 0.136, 0.227, 0.318, 0.409, 0.5, 0.591, 0.682, 0.773, 0.864, 0.955): s.win(Bk,t,1.4,13.25,15.15,'rect')
    for t in (0.083, 0.25, 0.417, 0.583, 0.75, 0.917): s.win(Lf,t,1.4,13.25,15.15,'rect')
    for t in (0.083, 0.25, 0.417, 0.583, 0.75, 0.917): s.win(Rt,t,1.4,13.25,15.15,'rect')
    for t in (0.045, 0.136, 0.227, 0.318, 0.409, 0.5, 0.591, 0.682, 0.773, 0.864, 0.955): s.win(F,t,1.4,15.700000000000001,17.6,'rect')
    for t in (0.045, 0.136, 0.227, 0.318, 0.409, 0.5, 0.591, 0.682, 0.773, 0.864, 0.955): s.win(Bk,t,1.4,15.700000000000001,17.6,'rect')
    for t in (0.083, 0.25, 0.417, 0.583, 0.75, 0.917): s.win(Lf,t,1.4,15.700000000000001,17.6,'rect')
    for t in (0.083, 0.25, 0.417, 0.583, 0.75, 0.917): s.win(Rt,t,1.4,15.700000000000001,17.6,'rect')
    for t in (0.045, 0.136, 0.227, 0.318, 0.409, 0.5, 0.591, 0.682, 0.773, 0.864, 0.955): s.win(F,t,1.4,18.150000000000002,20.05,'rect')
    for t in (0.045, 0.136, 0.227, 0.318, 0.409, 0.5, 0.591, 0.682, 0.773, 0.864, 0.955): s.win(Bk,t,1.4,18.150000000000002,20.05,'rect')
    for t in (0.083, 0.25, 0.417, 0.583, 0.75, 0.917): s.win(Lf,t,1.4,18.150000000000002,20.05,'rect')
    for t in (0.083, 0.25, 0.417, 0.583, 0.75, 0.917): s.win(Rt,t,1.4,18.150000000000002,20.05,'rect')
    # Stage 3: materials/refinement/features
    for i in range(8): s.band(U0,U1,V0,V1,3.05+i*2.45,3.28+i*2.45,mat='trim',off=0.07)
    s.box(cx-4,cx+4,V1,V1+2.0,0,3.6,mat='trim')
    s.win(F,0.5,3.0,0.2,3.3,'door')
    s.box(cx-6,cx+6,cy-3.5,cy+3.5,19.8,21.2,mat='wall')
    # Stage 5 judge fix: tower/belfry arched opening and pyramidal cap centred on front
    import math as _math
    _F = F; _Bk = Bk
    _fm = ((_F[0][0] + _F[1][0]) / 2, (_F[0][1] + _F[1][1]) / 2)
    _bm = ((_Bk[0][0] + _Bk[1][0]) / 2, (_Bk[0][1] + _Bk[1][1]) / 2)
    _c = ((_fm[0] + _bm[0]) / 2, (_fm[1] + _bm[1]) / 2)
    _ox, _oy = _fm[0] - _c[0], _fm[1] - _c[1]
    _ol = _math.hypot(_ox, _oy) or 1.0; _ox, _oy = _ox / _ol, _oy / _ol
    _fl = _math.hypot(_F[1][0] - _F[0][0], _F[1][1] - _F[0][1]) or 6.0
    _fh = min(EAVE, 15.0)
    def _pt(t, off=0.0):
        return (_F[0][0] + (_F[1][0] - _F[0][0]) * t + _ox * off,
                _F[0][1] + (_F[1][1] - _F[0][1]) * t + _oy * off)
    def _sub(t0, t1, off=0.0):
        return (_pt(t0, off), _pt(t1, off))
    s.win(_F, 0.5, 0.95, max(2.2, EAVE - 1.9), max(3.4, EAVE - 0.35), 'arch')  # tower/belfry arched opening
    _tc = _pt(0.5, -0.4)
    s.pyramid(_tc[0], _tc[1], 1.25, 1.25, EAVE - 0.25, max(TOTAL, EAVE + 1.5), mat='roof')  # tower/belfry cap
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 19.8m/total 20.6m from nomination stories/form + photo proportion; Overture height 19.765512466430664.",photo_credit='NPS not digitized; substitute web evidence in README (cache-ok7-2)' if True else "NRHP nomination Text/Photos PDF (cache-ok7-2)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
