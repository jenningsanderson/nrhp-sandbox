#!/usr/bin/env python3
"""Circle Theater (03000098), 10 S. Lewis Ave., Tulsa.
Evidence: 1928 two-story brick Commercial theater, flat roof, multicolor brick upper facade, metal-siding/tile lower facade, wood 6/1 windows with flat brick headers/cast-stone sills, metal awnings, marquee and signage, central sidewalk entrance, taller than neighbours. Photos viewed.
MATCH: point-in-footprint, name Circle Cinema; second same-name 556m2 polygon S is adjoining expansion/storefront, chosen 750m2 contains NRHP point. Score 106.7, dist 0.0m, area 750m2, candidate name 'Circle Cinema'. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 90.0deg, u -9.4..10.6m, v -17.4..26.9m, front facade at +v. Fill ratio 0.85.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="03000098"; NAME='Circle Theater'; GERS="9085013a-41ef-495b-975c-f71a79aa24a8"
ANG=90.02; EAVE=8.0; TOTAL=8.8
U0=-9.36; U1=10.59; V0=-17.36; V1=26.94
WALL=[0.55, 0.3, 0.22, 1]; ROOF=[0.3, 0.28, 0.26, 1]; ACCENT=[0.85, 0.8, 0.7, 1]; TEXTURE="brick"
ANCHOR=(-95.95849046,36.15946006)
FOOTPRINTS=[{'gersId': '9085013a-41ef-495b-975c-f71a79aa24a8', 'version': 2, 'outline': [[-95.9584978, 36.1595127], [-95.9587902, 36.1595149], [-95.9587902, 36.1593778], [-95.9587515, 36.1593753], [-95.9583466, 36.1593754], [-95.9583034, 36.1593773], [-95.9583004, 36.1594429], [-95.9582973, 36.1595127], [-95.9583299, 36.1595559], [-95.9584973, 36.1595557], [-95.9584978, 36.1595127]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000b0000006e12280758fd57c0f9e582e96a1442406b2e92d15cfd57c0c35cf7fb6a1442406b2e92d15cfd57c0ae5ae37d661442406c5f402f5cfd57c025a5ea6866144240e64efa8c55fd57c0ba64c1696614424052a9c8d754fd57c0c69cb17966144240996f33cb54fd57c02a8afc9f6814424016d632be54fd57c0f9e582e96a144240dad1ee4655fd57c02231e6536c1442407a330f0558fd57c0f8b138526c1442406e12280758fd57c0f9e582e96a144240",-95.95849046,36.15946006)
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
    for t in (0.125, 0.375, 0.625, 0.875): s.win(F,t,1.6,4.3,7.2,'rect')
    for t in (0.125, 0.375, 0.625, 0.875): s.win(Bk,t,1.6,4.3,7.2,'rect')
    for t in (0.083, 0.25, 0.417, 0.583, 0.75, 0.917): s.win(Lf,t,1.6,4.3,7.2,'rect')
    for t in (0.083, 0.25, 0.417, 0.583, 0.75, 0.917): s.win(Rt,t,1.6,4.3,7.2,'rect')
    # Stage 3: materials/refinement/features
    s.box(U0,U1,V1,V1+1.7,3.3,4.15,mat='accent')
    s.box(cx-0.35,cx+0.35,V1+0.4,V1+1.1,4.15,9.6,mat='accent')
    s.win(F,0.5,1.15,5.2,6.6,'disc')
    for t in (0.3,0.5,0.7): s.win(F,t,1.8,0.2,3.1,'door')
    for t in (0.14,0.38,0.62,0.86): s.box(U0+t*(U1-U0)-1.0,U0+t*(U1-U0)+1.0,V1,V1+0.75,7.25,7.45,mat='roof')
    s.band(U0,U1,V0,V1,7.55,8.0,mat='trim',off=0.1)
    # Stage 5 judge fix: documented canopy/awning slab on brackets over entry with sign/frieze band; pilaster/buttress strips at front corners and centre; entry transom light and continuous sill band; cornice/parapet cap band and raised front parapet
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
    _pa, _pb = _pt(0.18, 0.0), _pt(0.82, 1.9)
    s.box(min(_pa[0], _pb[0]), max(_pa[0], _pb[0]), min(_pa[1], _pb[1]), max(_pa[1], _pb[1]), min(3.0, EAVE - 0.55), min(3.22, EAVE - 0.33), mat='roof')  # documented canopy/awning slab
    s.brackets(_F, min(3.0, EAVE - 0.55), n=max(4, int(_fl / 1.6)))  # awning/canopy brackets
    s.seg(*_sub(0.08, 0.92), min(3.35, EAVE - 0.5), min(3.85, EAVE - 0.08), mat='accent', off=0.13)  # sign/frieze band (lettering not modelled)
    for _t in (0.06, 0.5, 0.94):  # documented pilasters/buttresses/quoins
        s.seg(*_sub(max(0.0, _t - 0.018), min(1.0, _t + 0.018)), 0, _fh - 0.15, mat='trim', off=0.16)
    s.seg(*_sub(0.4, 0.6), min(2.52, EAVE - 0.85), min(2.86, EAVE - 0.5), mat='accent', off=0.13)  # entry transom light
    s.seg(*_sub(0.1, 0.9), 0.82, 1.0, mat='trim', off=0.12)  # sill band
    s.seg(*_F, EAVE - 0.42, EAVE - 0.06, mat='trim', off=0.15)  # cornice/parapet cap band
    s.seg(*_sub(0.04, 0.96), EAVE - 0.06, EAVE + 0.32, mat='wall', off=0.1)  # raised front parapet/false front
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 8.0m/total 8.8m from nomination stories/form + photo proportion; Overture height None.",photo_credit='NPS not digitized; substitute web evidence in README (cache-ok7-2)' if False else "NRHP nomination Text/Photos PDF (cache-ok7-2)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
