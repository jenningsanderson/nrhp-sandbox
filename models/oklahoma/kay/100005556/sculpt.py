#!/usr/bin/env python3
"""Nickles Machine Shop (100005556), 600 South 1st St., Ponca City.
Evidence: NOT DIGITIZED at NPS. Substitute OHS release id=1215: Early 20th-Century Commercial industrial Nickles Machine Shop, massive scale entire city block, simple distinct sections, false fronts applied brick ornamentation. Section heights/openings inferred from type, flagged; not photo-reviewed.
MATCH: score 65.3 dist 4.7 area 4124 polygon-overlap 1.00 whole-block merged/complex; sectional false-front block modelled. identity complex/merged flag. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 88.3deg from east; model rect u[-49.04,49.04] v[-21.03,21.03] m about anchor; front = +v unless feature code places entrance on an end face (see evidence).
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="100005556"; NAME='Nickles Machine Shop'; GERS="6dc55ba0-95ad-4e96-b1b8-acf4b5d81231"
ANG=88.32; EAVE=7.5; TOTAL=8.6
U0,U1,V0,V1=-49.04,49.04,-21.03,21.03
WALL=[0.6, 0.38, 0.3, 1]; ROOF=[0.42, 0.41, 0.4, 1]; ACCENT=[0.86, 0.82, 0.74, 1]; TEXTURE="brick"
ANCHOR=(-97.08442207,36.69825630)
FOOTPRINTS=[
 {'gersId': '6dc55ba0-95ad-4e96-b1b8-acf4b5d81231', 'version': 1, 'outline': [[-97.0841705, 36.6986942], [-97.0846414, 36.6987052], [-97.0846737, 36.6978184], [-97.0842027, 36.6978074], [-97.0841705, 36.6986942]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000006e32aa0c634558c0d373c1cf6e594240cf38c3c36a4558c0c7c5072c6f59424034153d4b6b4558c00646031d5259424009afb893634558c012f4bcc0515942406e32aa0c634558c0d373c1cf6e594240",-97.08442207,36.69825630)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V1),(U0,V0)); Rt=((U1,V0),(U1,V1))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing / Stage 2: openings / Stage 3: materials+features
    s.walls(U0,U1,V0,V1,0,6.0); s.box(U0,U1,V0,V1,6.0,6.4,mat='roof'); s.walls(U0+18,U0+52,V0+4,V1-4,6.0,EAVE); s.box(U0+18,U0+52,V0+4,V1-4,EAVE,EAVE+0.4,mat='roof')
    [s.win(F,t,2.6,0.4,3.8,'door') for t in (0.12,0.28,0.44,0.6,0.76,0.9)]; [s.win(F,t,1.6,4.4,5.8) for t in (0.12,0.28,0.44,0.6,0.76,0.9)]; [s.win(Bk,t,2.2,0.6,3.6) for t in (0.2,0.4,0.6,0.8)]
    [s.box(u-0.5,u+0.5,V1-0.2,V1+0.35,6.0,8.2,mat='wall') for u in range(-44,45,16)]; s.band(U0,U1,V0,V1,5.6,6.0,mat='trim',off=0.09)
    # Stage 5 judge fix: cornice/parapet cap band and raised front parapet; sill band and central arched opening aligned on front face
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
    s.seg(*_F, EAVE - 0.42, EAVE - 0.06, mat='trim', off=0.15)  # cornice/parapet cap band
    s.seg(*_sub(0.04, 0.96), EAVE - 0.06, EAVE + 0.32, mat='wall', off=0.1)  # raised front parapet/false front
    s.seg(*_sub(0.1, 0.9), 0.82, 1.0, mat='trim', off=0.12)  # continuous sill band under arched openings
    s.win(_F, 0.5, 1.15, min(2.55, EAVE - 1.15), min(3.6, EAVE - 0.25), 'arch')  # central arched opening/keystone emphasis
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.5m/total 8.6m from nomination storeys/dimensions + photo proportion (inferred where evidence note says substitute).",photo_credit="NRHP nomination / OHS substitute as noted")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
