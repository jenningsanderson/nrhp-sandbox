#!/usr/bin/env python3
"""Canadian Jail and Livery Stable (80003295), Off OK 113, Canadian.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-ok6-0), except where noted. Canadian Jail and Livery Stable: two structures 200ft apart - tiny 4.5x7ft brick/concrete jail (photo: brick, concrete flat roof, iron door, small barred window) and 35x20ft frame livery stable c.1900 with sheet-metal roof. Matched footprint is long/narrow, modelled as livery stable; jail not in this footprint and not modelled here.
MATCH: score 37.7 dist 2.3m area 87.5, 18.7x4.7m long narrow footprint - closer to livery (65m2) than jail (3m2) but elongated/truncated; identity_held, complex (two resources). Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 37.5deg from east; model rect u[-9.35,9.35] v[-2.34,2.35] m about anchor; front = +v unless feature code places entrance on an end face.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="80003295"; NAME='Canadian Jail and Livery Stable'; GERS="cca688a9-2cf1-4f0b-87e8-9553fbdf4253"
ANG=37.54; EAVE=3.6; TOTAL=5.2
U0,U1,V0,V1=-9.35,9.35,-2.34,2.35
WALL=[0.65, 0.55, 0.42, 1]; ROOF=[0.55, 0.57, 0.58, 1]; ACCENT=[0.35, 0.28, 0.2, 1]; TEXTURE="wood"
ANCHOR=(-95.65644528,35.17859457)
FOOTPRINTS=[
 {'gersId': 'cca688a9-2cf1-4f0b-87e8-9553fbdf4253', 'version': 4, 'outline': [[-95.6563481, 35.1786293], [-95.6563798, 35.1786628], [-95.6565424, 35.1785598], [-95.6565108, 35.1785264], [-95.6563481, 35.1786293]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000ac12769b01ea57c0becd2c53dd96414052b06b2002ea57c08281316cde964140fe1b6aca04ea57c0aeb02a0cdb96414022dedf4504ea57c07fbcfcf3d9964140ac12769b01ea57c0becd2c53dd964140",-95.65644528,35.17859457)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V1),(U0,V0)); Rt=((U1,V0),(U1,V1))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing / Stage 2: openings / Stage 3: materials+features
    s.walls(U0,U1,V0,V1,0,EAVE); s.roof_gable(U0,U1,V0,V1,EAVE,TOTAL,axis='u',over=0.3)
    s.win(F,0.5,3.2,0.2,3.0,'door'); [s.win(F,t,0.9,1.4,2.6) for t in (0.15,0.85)]; [s.win(Bk,t,0.9,1.4,2.6) for t in (0.2,0.5,0.8)]; s.win(Rt,0.5,0.8,2.6,3.8)
    s.band(U0,U1,V0,V1,3.3,3.6,mat='trim',off=0.06)
    # Stage 5 judge fix: vertical reveal strips and string course separating merged/addition masses on the front; entry steps at central door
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
    for _t in (0.33, 0.67):  # vertical reveals separating merged/addition masses
        s.seg(*_sub(_t - 0.012, _t + 0.012), 0, EAVE - 0.12, mat='trim', off=0.13)
    s.seg(*_F, max(1.2, EAVE * 0.52), max(1.45, EAVE * 0.52 + 0.25), mat='trim', off=0.1)  # string course tying separated masses
    s.steps(_F, 0.5, w=2.4, top=0.55, n=3)  # entry steps
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.6m/total 5.2m from nomination storeys/dimensions + photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
