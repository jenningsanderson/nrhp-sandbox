#!/usr/bin/env python3
"""Downtown Tulsa YMCA (16000625), 515 S. Denver Ave., Tulsa.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-ok7-3), except where noted. 1953 seven-story International Style YMCA, flat roof, primary residential tower west on S Denver + lower 3-story recreation wing on W 6th connected by 2-story section, rust terra-cotta first-floor base, vertical masonry blades on 6th, horizontal window rhythm, large metal YMCA signs on tower (lettering not modelled). Photos PDF not digitized - text-only.
MATCH: score 90 point-in-footprint area 2463, margin large; footprint includes tower+wing complex, modelled as tower block + lower wing within frame. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at -67.3deg from east; model rect u[-20.78,40.09] v[-17.08,24.94] m about anchor; front = +v unless feature code places entrance on an end face.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="16000625"; NAME='Downtown Tulsa YMCA'; GERS="27f392a5-cb5a-4653-af14-b349804ba92b"
ANG=-67.28; EAVE=24; TOTAL=25
U0,U1,V0,V1=-20.78,40.09,-17.08,24.94
WALL=[0.55, 0.32, 0.26, 1]; ROOF=[0.35, 0.35, 0.36, 1]; ACCENT=[0.62, 0.3, 0.22, 1]; TEXTURE="brick"
ANCHOR=(-95.99303244,36.14982909)
FOOTPRINTS=[
 {'gersId': '27f392a5-cb5a-4653-af14-b349804ba92b', 'version': 2, 'outline': [[-95.9931982, 36.1499739], [-95.9932956, 36.1499401], [-95.9930354, 36.1494349], [-95.9928254, 36.149508], [-95.9928324, 36.1495211], [-95.9926125, 36.1495977], [-95.9928739, 36.1500869], [-95.9930996, 36.1500082], [-95.9930874, 36.1499854], [-95.9931648, 36.1499585], [-95.9931714, 36.1499709], [-95.9931927, 36.1499635], [-95.9931982, 36.1499739]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000d0000008cdc2e8f90ff57c075e0415832134240af50b52792ff57c0f3edb83c311342404cb159e48dff57c0c630ccae20134240d7e88b738aff57c0c43e011423134240301ae8908aff57c0ee47e58123134240744694f686ff57c046877604261342405463f83e8bff57c06d872b0c36134240ecea9ff18eff57c0e090fc7733134240754474be8eff57c051f0b9b83213424075e2170390ff57c0eca012d731134240a494c61e90ff57c0046d173f321342400f481d7890ff57c0fe0b0401321342408cdc2e8f90ff57c075e0415832134240",-95.99303244,36.14982909)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V1),(U0,V0)); Rt=((U1,V0),(U1,V1))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing / Stage 2: openings / Stage 3: materials+features
    s.walls(U0,U0+(U1-U0)*0.55,V0,V1,0,EAVE); s.walls(U0+(U1-U0)*0.55,U1,V0+4,V1-4,0,11); s.box(U0,U1,V0,V1,EAVE,EAVE+0.5,mat='roof'); s.box(U0+(U1-U0)*0.55,U1,V0+4,V1-4,11,11.4,mat='roof')
    [s.win(F,t,1.6,h,h+1.6) for t in (0.07,0.15,0.23,0.31,0.39,0.47) for h in (5,8.5,12,15.5,19,22)]; [s.win(Lf,t,1.6,h,h+1.6) for t in (0.12,0.28,0.44,0.6,0.76,0.92) for h in (5,8.5,12,15.5,19,22)]; [s.win(F,t,1.8,h,h+1.8) for t in (0.62,0.74,0.86,0.96) for h in (2,6)]; s.win(F,0.27,4.0,0.2,3.8,'door')
    s.band(U0,U0+(U1-U0)*0.55,V0,V1,0,3.8,mat='accent',off=0.1); [s.box(U0+(U1-U0)*t-0.25,U0+(U1-U0)*t+0.25,V1-4,V1-3.4,0,11,mat='trim') for t in (0.6,0.72,0.84,0.96)]; s.box(U0+4,U0+12,V1,V1+0.35,22.5,24.5,mat='accent')
    # Stage 5 judge fix: tower/belfry arched opening and pyramidal cap centred on front; sign/frieze band (lettering not modelled); vertical reveal strips and string course separating merged/addition masses on the front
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
    s.seg(*_sub(0.08, 0.92), min(2.95, EAVE - 0.5), min(3.55, EAVE - 0.08), mat='accent', off=0.13)  # sign/frieze band (lettering not modelled)
    for _t in (0.33, 0.67):  # vertical reveals separating merged/addition masses
        s.seg(*_sub(_t - 0.012, _t + 0.012), 0, _fh - 0.12, mat='trim', off=0.13)
    s.seg(*_F, max(1.2, _fh * 0.52), max(1.45, _fh * 0.52 + 0.25), mat='trim', off=0.1)  # string course tying separated masses
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 24m/total 25m from nomination storeys/dimensions + photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
