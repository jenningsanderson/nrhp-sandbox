#!/usr/bin/env python3
"""Hooper Brothers Coffee Company Building (78002272), 731--733 E. Admiral Blvd., Tulsa.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-ok7-3), except where noted. Hooper Brothers Coffee Co. 1920s two-story red brick commercial/industrial, relieved arch windows north elevation, brick sign HOOPER BROS. COFFEE CO. on front parapet (lettering not modelled), loading dock foundation, regular segmental-arch sash, flat roof; photos south/west + west wall sign.
MATCH: exact-name candidate dist 32.8m area 365 chosen over nearer 890m2 unnamed block (too large, likely merged neighbour); identity_held. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at -67.3deg from east; model rect u[-12.51,14.04] v[-7.39,7.36] m about anchor; front = +v unless feature code places entrance on an end face.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="78002272"; NAME='Hooper Brothers Coffee Company Building'; GERS="18095103-30f2-492a-b95e-783c36132cbb"
ANG=-67.28; EAVE=8; TOTAL=9
U0,U1,V0,V1=-12.51,14.04,-7.39,7.36
WALL=[0.55, 0.32, 0.26, 1]; ROOF=[0.35, 0.35, 0.36, 1]; ACCENT=[0.85, 0.8, 0.7, 1]; TEXTURE="brick"
ANCHOR=(-95.98272443,36.15923693)
FOOTPRINTS=[
 {'gersId': '18095103-30f2-492a-b95e-783c36132cbb', 'version': 1, 'outline': [[-95.982854, 36.1593155], [-95.9827532, 36.1591212], [-95.9825886, 36.1591455], [-95.9827019, 36.1593655], [-95.982854, 36.1593155]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000008aaf7614e7fe57c0791f4773641442408582ad6de5fe57c0d60c5f155e144240099b4bbbe2fe57c01de736e15e144240e48d8296e4fe57c02b4eb516661442408aaf7614e7fe57c0791f477364144240",-95.98272443,36.15923693)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V1),(U0,V0)); Rt=((U1,V0),(U1,V1))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing / Stage 2: openings / Stage 3: materials+features
    s.walls(U0,U1,V0,V1,0,EAVE); s.box(U0,U1,V0,V1,EAVE,EAVE+0.45,mat='roof')
    [s.win(F,t,1.2,h,h+2.0,'arch') for t in (0.12,0.28,0.44,0.6,0.76,0.9) for h in (1.0,4.8)]; [s.win(Rt,t,1.2,h,h+2.0,'arch') for t in (0.2,0.45,0.7,0.9) for h in (1.0,4.8)]; s.win(F,0.5,2.4,0.2,3.4,'door')
    s.box(U0+2,U1-2,V1-0.15,V1+0.3,8.0,9.4,mat='accent'); s.band(U0,U1,V0,V1,4.2,4.55,mat='trim',off=0.07); s.box(U0,U1,V1,V1+1.2,0,1.1,mat='trim')
    # Stage 5 judge fix: service/garage bay door with header on front; cornice/parapet cap band and raised front parapet; sign/frieze band (lettering not modelled); vertical reveal strips and string course separating merged/addition masses on the front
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
    s.win(_F, 0.74, 3.0, 0.1, min(2.85, EAVE - 0.45), 'door')  # service/garage bay door
    s.seg(*_sub(0.6, 0.88), min(2.95, EAVE - 0.35), min(3.2, EAVE - 0.1), mat='trim', off=0.12)  # bay header
    s.seg(*_F, EAVE - 0.42, EAVE - 0.06, mat='trim', off=0.15)  # cornice/parapet cap band
    s.seg(*_sub(0.04, 0.96), EAVE - 0.06, EAVE + 0.32, mat='wall', off=0.1)  # raised front parapet/false front
    s.seg(*_sub(0.08, 0.92), min(2.95, EAVE - 0.5), min(3.55, EAVE - 0.08), mat='accent', off=0.13)  # sign/frieze band (lettering not modelled)
    for _t in (0.33, 0.67):  # vertical reveals separating merged/addition masses
        s.seg(*_sub(_t - 0.012, _t + 0.012), 0, _fh - 0.12, mat='trim', off=0.13)
    s.seg(*_F, max(1.2, _fh * 0.52), max(1.45, _fh * 0.52 + 0.25), mat='trim', off=0.1)  # string course tying separated masses
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 8m/total 9m from nomination storeys/dimensions + photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
