#!/usr/bin/env python3
"""Philcade Building (86002196), 511 S. Boston Ave., Tulsa.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-ok7-3), except where noted. Philcade Building: thirteen-story Art Deco companion to Philtower, buff brick with terra-cotta, three-story ornate base with storefront arches, regular office grid, setback upper floors, flat roof; photo west elevations.
MATCH: score 90 point-in-footprint area 1540. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 22.1deg from east; model rect u[-12.07,30.04] v[-19.01,17.72] m about anchor; front = +v unless feature code places entrance on an end face.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="86002196"; NAME='Philcade Building'; GERS="95224eeb-3ea6-412f-9556-fa9b50ecc547"
ANG=22.15; EAVE=46; TOTAL=50
U0,U1,V0,V1=-12.07,30.04,-19.01,17.72
WALL=[0.78, 0.68, 0.52, 1]; ROOF=[0.35, 0.35, 0.36, 1]; ACCENT=[0.38, 0.46, 0.44, 1]; TEXTURE="brick"
ANCHOR=(-95.99085076,36.15089681)
FOOTPRINTS=[
 {'gersId': '95224eeb-3ea6-412f-9556-fa9b50ecc547', 'version': 2, 'outline': [[-95.9910494, 36.1510041], [-95.9910291, 36.1509641], [-95.9909626, 36.1508331], [-95.9909418, 36.1507923], [-95.9908935, 36.150697], [-95.9904615, 36.15084], [-95.9906174, 36.1511471], [-95.9910494, 36.1510041]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000080000001b6e765a6dff57c0ed87331a54134240997851056dff57c05f2fa8ca52134240c9a365ee6bff57c0c0d3bf7f4e13424052cf27976bff57c08b7e7e294d1342406a1492cc6aff57c07b4d0f0a4a1342409d9ca1b863ff57c0de76a1b94e1342404ff6854666ff57c050b1c5c9581342401b6e765a6dff57c0ed87331a54134240",-95.99085076,36.15089681)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V1),(U0,V0)); Rt=((U1,V0),(U1,V1))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing / Stage 2: openings / Stage 3: materials+features
    s.walls(U0+3,U1-3,V0+3,V1-3,0,40); s.walls(U0+7,U1-7,V0+7,V1-7,40,EAVE); s.box(U0+7,U1-7,V0+7,V1-7,EAVE,EAVE+0.6,mat='roof'); s.walls(U0,U1,V0,V1,0,10)
    [s.win(F,t,1.3,h,h+1.9) for t in (0.12,0.24,0.36,0.48,0.6,0.72,0.84,0.94) for h in range(12,40,3)]; [s.win(Rt,t,1.3,h,h+1.9) for t in (0.14,0.3,0.46,0.62,0.78,0.92) for h in range(12,40,3)]; [s.win(F,t,2.4,0.4,8.5,'arch') for t in (0.14,0.32,0.5,0.68,0.86)]
    s.band(U0,U1,V0,V1,9.6,10.4,mat='trim',off=0.12); s.band(U0+3,U1-3,V0+3,V1-3,38.6,40.0,mat='trim',off=0.12)
    # Stage 5 judge fix: storefront/display glazing either side of entry with sign/frieze band; pilaster/buttress strips at front corners and centre; entry transom light and continuous sill band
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
    for _t in (0.06, 0.5, 0.94):  # documented pilasters/buttresses/quoins
        s.seg(*_sub(max(0.0, _t - 0.018), min(1.0, _t + 0.018)), 0, _fh - 0.15, mat='trim', off=0.16)
    s.seg(*_sub(0.4, 0.6), min(2.52, EAVE - 0.85), min(2.86, EAVE - 0.5), mat='accent', off=0.13)  # entry transom light
    s.seg(*_sub(0.1, 0.9), 0.82, 1.0, mat='trim', off=0.12)  # sill band
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 46m/total 50m from nomination storeys/dimensions + photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
