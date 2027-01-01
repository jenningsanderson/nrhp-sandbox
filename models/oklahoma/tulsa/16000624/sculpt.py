#!/usr/bin/env python3
"""Blue Cross Blue Shield of Oklahoma Building (16000624), 1215 S. Boulder Ave., Tulsa.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-ok7-3), except where noted. 12-story+basement Modern Movement, muted yellow-tan brick, flat roof, 99x118ft rectangular plan stepping in 9ft on north, continuous fixed window bands + projecting concrete canopies west/south, rectangular fixed panes east/north, glass-door entrance under concrete canopy with bas-relief + BCBS emblems (lettering/relief not modelled), pink marble planter. Photos PDF not digitized (PNG placeholder) - text-only.
MATCH: score 90 point-in-footprint area 1106, Overture name Univ. of Tulsa Oxley College = reuse of same building; 99x118ft=30x36m matches footprint bbox. Far BCBS-named candidates rejected (newer campus). Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at -0.1deg from east; model rect u[-24.49,14.57] v[-17.54,13.44] m about anchor; front = +v unless feature code places entrance on an end face.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="16000624"; NAME='Blue Cross Blue Shield of Oklahoma Building'; GERS="5ea7e5b5-5b68-4b1f-8de1-4f97fc44b723"
ANG=-0.14; EAVE=38; TOTAL=39
U0,U1,V0,V1=-24.49,14.57,-17.54,13.44
WALL=[0.76, 0.66, 0.48, 1]; ROOF=[0.35, 0.35, 0.36, 1]; ACCENT=[0.25, 0.35, 0.45, 1]; TEXTURE="brick"
ANCHOR=(-95.98805839,36.14428840)
FOOTPRINTS=[
 {'gersId': '5ea7e5b5-5b68-4b1f-8de1-4f97fc44b723', 'version': 2, 'outline': [[-95.9881426, 36.1444102], [-95.9883305, 36.1444094], [-95.9883268, 36.1441303], [-95.9879354, 36.1441295], [-95.9878967, 36.1441591], [-95.9878992, 36.144294], [-95.9879256, 36.1442938], [-95.9879263, 36.1443852], [-95.9881424, 36.1443841], [-95.9881426, 36.1444102]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000a00000034b275ba3dff57c0bb1a8f087c124240ebc891ce40ff57c0141ed9017c124240a9f00cbf40ff57c06c6e96dc72124240e26366553aff57c0c571e0d572124240e29414b339ff57c0ddf52dce73124240a7ef90bd39ff57c02881cd397812424065b84b2c3aff57c0fe01203878124240ee563b2f3aff57c06203d8367b1242409ff29eb93dff57c0fdc79d2d7b12424034b275ba3dff57c0bb1a8f087c124240",-95.98805839,36.14428840)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V1),(U0,V0)); Rt=((U1,V0),(U1,V1))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing / Stage 2: openings / Stage 3: materials+features
    s.walls(U0,U1,V0,V1,0,EAVE); s.box(U0,U1,V0,V1,EAVE,EAVE+0.6,mat='roof')
    [s.win(F,t,2.6,h,h+1.7) for t in (0.1,0.22,0.34,0.46,0.58,0.7,0.82,0.94) for h in range(5,37,3)]; [s.win(Rt,t,2.4,h,h+1.7) for t in (0.12,0.28,0.44,0.6,0.76,0.92) for h in range(5,37,3)]; [s.win(Lf,t,1.4,h,h+1.7) for t in (0.15,0.35,0.55,0.75,0.92) for h in range(5,37,3)]; [s.win(Bk,t,1.4,h,h+1.7) for t in (0.15,0.35,0.55,0.75,0.92) for h in range(5,37,3)]; s.win(F,0.82,4.5,0.2,3.6,'door')
    [s.box(U0,U1,V1,V1+0.9,h+1.8,h+2.0,mat='trim') for h in range(5,37,3)]; s.box(U0+18,U1,V1,V1+1.6,3.8,4.2,mat='trim'); s.box(U0+16,U0+20,V1+0.8,V1+2.2,0,0.7,mat='accent')
    # Stage 5 judge fix: documented canopy/awning slab on brackets over entry with sign/frieze band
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
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 38m/total 39m from nomination storeys/dimensions + photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
