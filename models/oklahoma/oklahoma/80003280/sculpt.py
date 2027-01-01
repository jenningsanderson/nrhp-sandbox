#!/usr/bin/env python3
"""Engels' Dry Goods Store (80003280), 114 S. Main St., Luther.
Evidence: Engels' Dry Goods Store, Luther: one-story red brick territorial storefront 25x100ft, entresol/mezzanine windows, original wood sashes, hanging canopy, 13ft tin ceiling interior. 114 S Main.
MATCH: chosen GERS b53689d1-2bf8-4f9b-9ac2-e47454f31094 v2, score 90.0, dist 0.0m, area 2232m2, sources ['OpenStreetMap', 'Microsoft ML Buildings'], evidence ['point-in-footprint', 'dist 0.0m'], margin 63.5 over next candidate. identity_held: point-in-footprint but footprint merged block 2232m2; modelled 25x100ft store at NRHP point. Awaiting judge.
Frame: u axis 88.4deg from east, model 7.6x30.5m centred (-23.0,3.6) in footprint frame; anchor = footprint ring vertex-mean, never NRHP point.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="80003280"; NAME="Engels' Dry Goods Store"; GERS="b53689d1-2bf8-4f9b-9ac2-e47454f31094"
ANG=88.39; EAVE=5.4; TOTAL=6.1; W=7.60; D=30.50; CU=-22.99; CV=3.58
U0=CU-W/2; U1=CU+W/2; V0=CV-D/2; V1=CV+D/2
WALL=[0.58, 0.34, 0.28, 1]; ROOF=[0.42, 0.4, 0.38, 1]; ACCENT=[0.8, 0.74, 0.64, 1]; TEXTURE="brick"
ANCHOR=(-97.19554106,35.66185072)
FOOTPRINTS=[{'gersId': 'b53689d1-2bf8-4f9b-9ac2-e47454f31094', 'version': 2, 'outline': [[-97.195773, 35.661989], [-97.195792, 35.661435], [-97.195607, 35.66143], [-97.195602, 35.661572], [-97.195437, 35.661568], [-97.19543, 35.661769], [-97.195398, 35.661768], [-97.195396, 35.661844], [-97.195507, 35.661846], [-97.195504, 35.66191], [-97.195412, 35.661908], [-97.19541, 35.661977], [-97.195301, 35.661974], [-97.195296, 35.662106], [-97.195733, 35.662116], [-97.195735, 35.662057], [-97.195702, 35.662057], [-97.195704, 35.661987], [-97.195773, 35.661989]]}]
OUTLINE_UV=[[14.69, 21.4], [-46.57, 21.4], [-46.66, 4.66], [-30.95, 4.65], [-30.98, -10.28], [-8.75, -10.29], [-8.78, -13.19], [-0.37, -13.14], [-0.44, -3.09], [6.64, -3.17], [6.66, -11.49], [14.29, -11.46], [14.23, -21.32], [28.83, -21.36], [28.83, 18.18], [22.3, 18.17], [22.38, 15.19], [14.64, 15.15]]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000013000000261c7a8b874c58c0e7a7380ebcd4414061342bdb874c58c002b7eee6a9d4414098f738d3844c58c0f14bfdbca9d441400f4240be844c58c083f92b64aed441406adb300a824c58c0420a9e42aed4414011aad4ec814c58c0d940bad8b4d441400bed9c66814c58c009c556d0b4d441403b71395e814c58c0e486df4db7d44140e7c8ca2f834c58c0847ea65eb7d441402e8f3523834c58c09b728577b9d44140be4f55a1814c58c0fa7abe66b9d44140edd3f198814c58c023da8ea9bbd4414012f8c3cf7f4c58c0b2666490bbd441408942cbba7f4c58c0213eb0e3bfd44140df6fb4e3864c58c044149337c0d44140afeb17ec864c58c03f8ba548bed44140c170ae61864c58c03f8ba548bed4414092ec116a864c58c047b071fdbbd44140261c7a8b874c58c0e7a7380ebcd44140",-97.19554106,35.66185072)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def bays(s,seg,n,w,h0,h1,kind='rect',skip=()):
    for i in range(n):
        if i in skip: continue
        s.win(seg,(i+0.5)/n,w,h0,h1,kind)
def build():
    s=UVSculptor(PTS,T,_th)
    def flat(u0=U0,u1=U1,v0=V0,v1=V1,h=EAVE):
        s.box(u0,u1,v0,v1,h-0.18,h,mat='roof'); s.band(u0,u1,v0,v1,h-0.55,h,mat='trim',off=0.07)
    s.walls(U0,U1,V0,V1,0,EAVE); flat()
    # STAGE2
    bays(s,Bk,3,1.9,0.6,3.8); bays(s,Bk,3,1.3,4.2,5.1); s.win(Bk,0.5,1.7,0.1,3.8,'door')
    bays(s,Lf,8,1.2,1.4,3.6); bays(s,Rt,8,1.2,1.4,3.6); bays(s,F,2,1.4,1.4,3.6)
    # STAGE3
    s.box(U0-0.4,U1+0.4,V0-2.2,V0,3.85,4.05,mat='accent')  # hanging canopy
    for u in (U0+0.3,U1-0.3): s.column(u,V0-2.0,0,3.85,0.09,mat='accent')
    s.band(U0,U1,V0,V1,5.0,5.45,mat='trim',off=0.1)
    # Stage 5 judge fix: storefront/display glazing either side of entry with sign/frieze band; documented canopy/awning slab on brackets over entry with sign/frieze band; vertical reveal strips and string course separating merged/addition masses on the front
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
    s.win(_F, 0.27, max(1.6, _fl * 0.3), 0.45, min(2.75, EAVE - 0.65), 'rect', mat='accent')  # storefront/display glazing
    s.win(_F, 0.73, max(1.6, _fl * 0.3), 0.45, min(2.75, EAVE - 0.65), 'rect', mat='accent')
    s.seg(*_sub(0.08, 0.92), min(2.95, EAVE - 0.5), min(3.55, EAVE - 0.08), mat='accent', off=0.13)  # sign/frieze band (lettering not modelled)
    _pa, _pb = _pt(0.18, 0.0), _pt(0.82, 1.9)
    s.box(min(_pa[0], _pb[0]), max(_pa[0], _pb[0]), min(_pa[1], _pb[1]), max(_pa[1], _pb[1]), min(3.0, EAVE - 0.55), min(3.22, EAVE - 0.33), mat='roof')  # documented canopy/awning slab
    s.brackets(_F, min(3.0, EAVE - 0.55), n=max(4, int(_fl / 1.6)))  # awning/canopy brackets
    s.seg(*_sub(0.08, 0.92), min(3.35, EAVE - 0.5), min(3.85, EAVE - 0.08), mat='accent', off=0.13)  # sign/frieze band (lettering not modelled)
    for _t in (0.33, 0.67):  # vertical reveals separating merged/addition masses
        s.seg(*_sub(_t - 0.012, _t + 0.012), 0, _fh - 0.12, mat='trim', off=0.13)
    s.seg(*_F, max(1.2, _fh * 0.52), max(1.45, _fh * 0.52 + 0.25), mat='trim', off=0.1)  # string course tying separated masses
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave {}m/total {}m from nomination stories/dimensions + photo proportion.".format(EAVE,TOTAL),photo_credit="NRHP nomination Text/Photos PDFs (cache-ok7-5)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
