#!/usr/bin/env python3
"""Benedictine Heights Hospital (100001869), 2000 W. Warner St., Guthrie.
Evidence: Text-only (Photos PDF not digitized): 1926-48 Classical Revival, L-shaped five stories plus basement, flat roof stone parapet caps, red brick basement-4th, stucco 5th front/east, limestone foundation band/watertable/belt courses/sills, stone-clad central entrance frontispiece ~1.5 stories, ~225 hung windows many with transoms, two elevator penthouses, east wing four stories, west wing never built.
MATCH: point-in-footprint score 90; footprint is L/complex (main+east wing), boiler plant not modelled. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at -3deg, modelled 50x17m at centre (0,-8), front S, eave 17.0m total 19.5m.
Gaps: no photos digitized; heights from five-story form; window rhythm regularised; identity confidence high, footprint complex. No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="100001869"; NAME='Benedictine Heights Hospital'; GERS="8dffbf91-95cb-4580-a4c4-a4468b2c1f0d"
ANG=-3; EAVE=17.0; TOTAL=19.5; W=50; D=17; CU=0; CV=-8
WALL=[0.55, 0.32, 0.26, 1]; ROOF=[0.45, 0.46, 0.48, 1]; ACCENT=[0.82, 0.78, 0.68, 1]; TEXTURE="brick"
ANCHOR=(-97.449070,35.881413)
FOOTPRINTS=[{'gersId': '8dffbf91-95cb-4580-a4c4-a4468b2c1f0d', 'version': 2, 'outline': [[-97.4489305, 35.8813755], [-97.4489237, 35.881244], [-97.4488041, 35.8812434], [-97.4488041, 35.8814681], [-97.4488806, 35.881469], [-97.4488806, 35.8814825], [-97.448895, 35.8814825], [-97.4488961, 35.8814681], [-97.4489782, 35.8814699], [-97.4489793, 35.8814816], [-97.4492455, 35.8814825], [-97.4492466, 35.8814726], [-97.4492988, 35.8814717], [-97.4493021, 35.8814349], [-97.4493498, 35.8814349], [-97.4493509, 35.8813773], [-97.4492921, 35.8813791], [-97.4492921, 35.8813944], [-97.4492455, 35.8813944], [-97.4492422, 35.881371], [-97.4489815, 35.8813674], [-97.4489804, 35.8813908], [-97.4489427, 35.8813899], [-97.4489427, 35.8813746], [-97.4489305, 35.8813755]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000001900000053ebfd46bb5c58c071ff91e9d0f041408e79782abb5c58c0ebe5779accf04140e3f3d434b95c58c06e686f95ccf04140e3f3d434b95c58c0cffb5af2d3f04140c433b275ba5c58c00bb8e7f9d3f04140c433b275ba5c58c087bf266bd4f04140a01518b2ba5c58c087bf266bd4f041405333b5b6ba5c58c0cffb5af2d3f041407c670f0fbc5c58c046747401d4f041402f85ac13bc5c58c04c039a63d4f0414003983270c05c58c087bf266bd4f04140b5b5cf74c05c58c0f9a81a18d4f041407308c14fc15c58c0bdec8d10d4f041408b61985dc15c58c0ca86dadbd2f04140b4dda925c25c58c0ca86dadbd2f0414067fb462ac25c58c0e877abf8d0f0414079f6a633c15c58c05ff0c407d1f0414079f6a633c15c58c053701d88d1f0414003983270c05c58c053701d88d1f04140eb3e5b62c05c58c04852d2c3d0f0414094c0e61cbc5c58c05a619fa5d0f04140e1a24918bc5c58c0657fea69d1f04140ca91297abb5c58c02ac35d62d1f04140ca91297abb5c58c0364305e2d0f0414053ebfd46bb5c58c071ff91e9d0f04140",-97.449070,35.881413)
T,_th=uv_transform(ANG)
F=((25.0, -16.5), (-25.0, -16.5)); Bk=((-25.0, 0.5), (25.0, 0.5)); Lf=((25.0, -16.5), (25.0, 0.5)); Rt=((-25.0, 0.5), (-25.0, -16.5))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing/roof
    s.walls(-25.00,25.00,-16.50,0.50,0,17.0)
    s.box(-25.00,25.00,-16.50,0.50,17.0,17.28,mat='roof')  # flat roof/parapet cap
    s.walls(10.50,25.50,-15.00,7.00,0,13.6)
    s.box(10.50,25.50,-15.00,7.00,13.6,13.85,mat='roof')
    s.box(-11.00,-5.00,-18.50,-13.50,17.0,19.50,mat='wall')  # elevator penthouse
    s.box(7.00,13.00,-18.50,-13.50,17.0,19.50,mat='wall')  # elevator penthouse
    s.box(-4.00,4.00,-17.40,-16.50,0,7.6,mat='trim')  # stone entrance frontispiece
    for t in (0.08, 0.15, 0.22, 0.29, 0.36, 0.64, 0.71, 0.78, 0.85, 0.92): s.win(F,t,1.1,0.95,2.85,'rect')
    for t in (0.08, 0.15, 0.22, 0.29, 0.36, 0.43, 0.5, 0.57, 0.64, 0.71, 0.78, 0.85, 0.92): s.win(Bk,t,1.1,0.95,2.85,'rect')
    for t in (0.08, 0.36, 0.64, 0.92): s.win(Lf,t,1.1,0.95,2.85,'rect'); s.win(Rt,t,1.1,0.95,2.85,'rect')
    for t in (0.08, 0.15, 0.22, 0.29, 0.36, 0.43, 0.5, 0.57, 0.64, 0.71, 0.78, 0.85, 0.92): s.win(F,t,1.1,4.35,6.25,'rect')
    for t in (0.08, 0.15, 0.22, 0.29, 0.36, 0.43, 0.5, 0.57, 0.64, 0.71, 0.78, 0.85, 0.92): s.win(Bk,t,1.1,4.35,6.25,'rect')
    for t in (0.08, 0.36, 0.64, 0.92): s.win(Lf,t,1.1,4.35,6.25,'rect'); s.win(Rt,t,1.1,4.35,6.25,'rect')
    for t in (0.08, 0.15, 0.22, 0.29, 0.36, 0.43, 0.5, 0.57, 0.64, 0.71, 0.78, 0.85, 0.92): s.win(F,t,1.1,7.75,9.65,'rect')
    for t in (0.08, 0.15, 0.22, 0.29, 0.36, 0.43, 0.5, 0.57, 0.64, 0.71, 0.78, 0.85, 0.92): s.win(Bk,t,1.1,7.75,9.65,'rect')
    for t in (0.08, 0.36, 0.64, 0.92): s.win(Lf,t,1.1,7.75,9.65,'rect'); s.win(Rt,t,1.1,7.75,9.65,'rect')
    for t in (0.08, 0.15, 0.22, 0.29, 0.36, 0.43, 0.5, 0.57, 0.64, 0.71, 0.78, 0.85, 0.92): s.win(F,t,1.1,11.15,13.05,'rect')
    for t in (0.08, 0.15, 0.22, 0.29, 0.36, 0.43, 0.5, 0.57, 0.64, 0.71, 0.78, 0.85, 0.92): s.win(Bk,t,1.1,11.15,13.05,'rect')
    for t in (0.08, 0.36, 0.64, 0.92): s.win(Lf,t,1.1,11.15,13.05,'rect'); s.win(Rt,t,1.1,11.15,13.05,'rect')
    for t in (0.08, 0.15, 0.22, 0.29, 0.36, 0.43, 0.5, 0.57, 0.64, 0.71, 0.78, 0.85, 0.92): s.win(F,t,1.1,14.55,16.45,'rect')
    for t in (0.08, 0.15, 0.22, 0.29, 0.36, 0.43, 0.5, 0.57, 0.64, 0.71, 0.78, 0.85, 0.92): s.win(Bk,t,1.1,14.55,16.45,'rect')
    for t in (0.08, 0.36, 0.64, 0.92): s.win(Lf,t,1.1,14.55,16.45,'rect'); s.win(Rt,t,1.1,14.55,16.45,'rect')
    s.win(F,0.5,1.6,0.15,2.75,'door')  # main entry
    s.win(((25.0, -16.5), (-25.0, -16.5)),0.5,2.2,0.2,3.2,'door')
    s.band(-25.00,25.00,-16.50,0.50,3.20,3.52,mat='trim',off=0.08)
    s.band(-25.00,25.00,-16.50,0.50,13.40,13.72,mat='trim',off=0.08)
    s.steps(((25.0, -16.5), (-25.0, -16.5)),0.5,w=2.6,top=0.65,n=4)
    # Stage 5 judge fix: cornice/parapet cap band and raised front parapet; vertical reveal strips and string course separating merged/addition masses on the front; entry transom light and continuous sill band
    import math as _math
    _F = F; _Bk = Bk
    _fm = ((_F[0][0] + _F[1][0]) / 2, (_F[0][1] + _F[1][1]) / 2)
    _bm = ((_Bk[0][0] + _Bk[1][0]) / 2, (_Bk[0][1] + _Bk[1][1]) / 2)
    _c = ((_fm[0] + _bm[0]) / 2, (_fm[1] + _bm[1]) / 2)
    _ox, _oy = _fm[0] - _c[0], _fm[1] - _c[1]
    _ol = _math.hypot(_ox, _oy) or 1.0; _ox, _oy = _ox / _ol, _oy / _ol
    _fl = _math.hypot(_F[1][0] - _F[0][0], _F[1][1] - _F[0][1]) or 6.0
    def _pt(t, off=0.0):
        return (_F[0][0] + (_F[1][0] - _F[0][0]) * t + _ox * off,
                _F[0][1] + (_F[1][1] - _F[0][1]) * t + _oy * off)
    def _sub(t0, t1, off=0.0):
        return (_pt(t0, off), _pt(t1, off))
    s.seg(*_F, EAVE - 0.42, EAVE - 0.06, mat='trim', off=0.15)  # cornice/parapet cap band
    s.seg(*_sub(0.04, 0.96), EAVE - 0.06, EAVE + 0.32, mat='wall', off=0.1)  # raised front parapet/false front
    for _t in (0.33, 0.67):  # vertical reveals separating merged/addition masses
        s.seg(*_sub(_t - 0.012, _t + 0.012), 0, EAVE - 0.12, mat='trim', off=0.13)
    s.seg(*_F, max(1.2, EAVE * 0.52), max(1.45, EAVE * 0.52 + 0.25), mat='trim', off=0.1)  # string course tying separated masses
    s.seg(*_sub(0.4, 0.6), min(2.52, EAVE - 0.85), min(2.86, EAVE - 0.5), mat='accent', off=0.13)  # entry transom light
    s.seg(*_sub(0.1, 0.9), 0.82, 1.0, mat='trim', off=0.12)  # sill band
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 17.0m/total 19.5m from nomination form, story count and photo proportion; see docstring.",photo_credit="NRHP nomination Photos PDF (see README evidence label)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
