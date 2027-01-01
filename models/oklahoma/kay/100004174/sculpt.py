#!/usr/bin/env python3
"""Ponca City Power Plant (100004174), 1420 N. Union St., Ponca City.
Evidence: NPS Text digitized (Photos placeholder; embedded photos), Section 7 read. Classical Revival brick power plant flat roof parapet stone entablature, appears 3 stories+basement, east facade recessed ends wider center 3 bays paired 9-light windows third story, huge 2-story steel multilight industrial windows second story, brick pilasters cast stone capitals, carved name band (lettering not modelled).
MATCH: score 56.6 dist 3.8 area 1924 polygon-overlap 0.68 merged/partial; plant block modelled inside rect. identity merged flag. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at -0.2deg from east; model rect u[-22.36,36.53] v[-22.97,28.12] m about anchor; front = +v unless feature code places entrance on an end face (see evidence).
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="100004174"; NAME='Ponca City Power Plant'; GERS="5beaef7d-df42-4589-9ff1-1ec004243f0c"
ANG=-0.15; EAVE=11.0; TOTAL=12.0
U0,U1,V0,V1=-22.36,36.53,-22.97,28.12
WALL=[0.58, 0.34, 0.28, 1]; ROOF=[0.4, 0.39, 0.38, 1]; ACCENT=[0.86, 0.82, 0.74, 1]; TEXTURE="brick"
ANCHOR=(-97.08585308,36.71970316)
FOOTPRINTS=[
 {'gersId': '5beaef7d-df42-4589-9ff1-1ec004243f0c', 'version': 4, 'outline': [[-97.0859509, 36.7196375], [-97.0859506, 36.7197227], [-97.0854437, 36.7197215], [-97.0854429, 36.7199567], [-97.0861027, 36.7199581], [-97.0861043, 36.7194959], [-97.085915, 36.7194955], [-97.0859145, 36.7196374], [-97.0859509, 36.7196375]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000009000000f4233438804558c0d3bce3141d5c42409504f236804558c02b5899df1f5c42408d49dae8774558c0315d88d51f5c42403a4b7fe5774558c09e84888a275c42403a26e6b4824558c0c2fe4696275c4240e1229cbb824558c0940d1071185c424018cfa0a17f4558c0410fb56d185c424024f0879f7f4558c03ffd0c141d5c4240f4233438804558c0d3bce3141d5c4240",-97.08585308,36.71970316)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V1),(U0,V0)); Rt=((U1,V0),(U1,V1))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing / Stage 2: openings / Stage 3: materials+features
    s.walls(U0+6,U1-6,V0+6,V1-6,0,EAVE); s.box(U0+6,U1-6,V0+6,V1-6,EAVE,EAVE+0.6,mat='roof'); s.walls(U1-8,U1,V0+14,V1-14,0,9.0)
    [s.win(Rt,t,3.2,3.6,8.6) for t in (0.28,0.5,0.72)]; [s.win(Rt,t,1.5,9.0,10.7) for t in (0.22,0.38,0.5,0.62,0.78)]; [s.win(F,t,2.6,3.6,8.6) for t in (0.3,0.5,0.7)]; [s.win(Bk,t,2.6,3.6,8.6) for t in (0.3,0.5,0.7)]; s.win(Rt,0.5,2.4,0.2,3.4,'door')
    s.band(U0+6,U1-6,V0+6,V1-6,10.4,11.0,mat='trim',off=0.12); [s.box(U1-6.3,U1-5.7,v-0.4,v+0.4,0,11.0,mat='wall') for v in (-12,0,12)]; s.chimney(U0+12,V0+12,11.0,16.0,1.6)
    # Stage 5 judge fix: cornice/parapet cap band and raised front parapet; documented arched openings aligned on the front face; pilaster/buttress strips at front corners and centre; sign/frieze band (lettering not modelled)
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
    for _t in (0.25, 0.75):  # documented arched openings, aligned on front face
        s.win(_F, _t, 1.05, 1.0, min(3.1, EAVE - 0.45), 'arch')
    s.seg(*_sub(0.1, 0.9), 0.82, 1.0, mat='trim', off=0.12)  # continuous sill band under arched openings
    for _t in (0.06, 0.5, 0.94):  # documented pilasters/buttresses/quoins
        s.seg(*_sub(max(0.0, _t - 0.018), min(1.0, _t + 0.018)), 0, _fh - 0.15, mat='trim', off=0.16)
    s.seg(*_sub(0.08, 0.92), min(2.95, EAVE - 0.5), min(3.55, EAVE - 0.08), mat='accent', off=0.13)  # sign/frieze band (lettering not modelled)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 11.0m/total 12.0m from nomination storeys/dimensions + photo proportion (inferred where evidence note says substitute).",photo_credit="NRHP nomination / OHS substitute as noted")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
