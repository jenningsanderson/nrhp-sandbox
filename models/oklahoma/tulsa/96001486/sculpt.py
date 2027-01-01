#!/usr/bin/env python3
"""Sinclair Service Station (96001486), 3501 E. 11th St., Tulsa.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-ok7-3), except where noted. Sinclair Service Station: one-story stucco station, office + double-bay service garage, stepped/Art Deco parapet, canopy over pumps area, large garage doors, flat roof; photo looking north.
MATCH: nearest 7.0m score 33.0 area 123 - assumptive identity_held; Rossi Bros neighbour rejected. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 0.5deg from east; model rect u[-7.11,7.12] v[-4.31,4.31] m about anchor; front = +v unless feature code places entrance on an end face.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="96001486"; NAME='Sinclair Service Station'; GERS="24919055-9196-4191-a7d7-11752840face"
ANG=0.53; EAVE=4.5; TOTAL=6
U0,U1,V0,V1=-7.11,7.12,-4.31,4.31
WALL=[0.88, 0.86, 0.8, 1]; ROOF=[0.35, 0.35, 0.36, 1]; ACCENT=[0.2, 0.45, 0.35, 1]; TEXTURE="stucco"
ANCHOR=(-95.93786773,36.14827028)
FOOTPRINTS=[
 {'gersId': '24919055-9196-4191-a7d7-11752840face', 'version': 4, 'outline': [[-95.9377881, 36.1482319], [-95.9377891, 36.1483099], [-95.9379473, 36.1483086], [-95.9379464, 36.1482307], [-95.9377881, 36.1482319]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000fe0461b804fc57c0aa5c4d43f9124240e6c292bc04fc57c026169dd1fb124240c7b71c5407fc57c0975bb5c6fb124240a959565007fc57c0b0613c39f9124240fe0461b804fc57c0aa5c4d43f9124240",-95.93786773,36.14827028)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V1),(U0,V0)); Rt=((U1,V0),(U1,V1))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing / Stage 2: openings / Stage 3: materials+features
    s.walls(U0,U1,V0,V1,0,EAVE); s.box(U0,U1,V0,V1,EAVE,EAVE+0.35,mat='roof'); s.box(U0-1,U0+7,V1,V1+4,4.2,4.55,mat='trim')
    [s.win(F,t,2.8,0.3,3.4,'door') for t in (0.55,0.85)]; s.win(F,0.22,2.6,0.6,3.4); s.win(F,0.38,1.2,0.2,3.2,'door')
    s.box(U0+1,U1-1,V1-0.15,V1+0.3,4.5,5.6,mat='trim'); [s.column(u,V1+3.7,0,4.2,0.12,mat='trim') for u in (U0,U0+6)]; s.band(U0,U1,V0,V1,3.9,4.3,mat='accent',off=0.07)
    # Stage 5 judge fix: documented canopy/awning slab on brackets over entry with sign/frieze band; service/garage bay door with header on front; cornice/parapet cap band and raised front parapet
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
    s.win(_F, 0.74, 3.0, 0.1, min(2.85, EAVE - 0.45), 'door')  # service/garage bay door
    s.seg(*_sub(0.6, 0.88), min(2.95, EAVE - 0.35), min(3.2, EAVE - 0.1), mat='trim', off=0.12)  # bay header
    s.seg(*_F, EAVE - 0.42, EAVE - 0.06, mat='trim', off=0.15)  # cornice/parapet cap band
    s.seg(*_sub(0.04, 0.96), EAVE - 0.06, EAVE + 0.32, mat='wall', off=0.1)  # raised front parapet/false front
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.5m/total 6m from nomination storeys/dimensions + photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
