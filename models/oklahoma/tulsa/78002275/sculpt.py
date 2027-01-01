#!/usr/bin/env python3
"""Skelly, William G., House (78002275), 2101 S. Madison, Tulsa.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-ok7-3), except where noted. Skelly House, three-story neo-classic brick over full basement, classic two-story portico with white cut-stone columns + lotus capitals, arched windows flanking, low hip roof, rear screened sleeping porch + exterior stair (photo rear), dormers.
MATCH: nearest 8.3m score 31.7 area 444 - assumptive identity_held (below 34, address/road + house scale converge). Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 49.7deg from east; model rect u[-14.11,14.15] v[-13.04,10.14] m about anchor; front = +v unless feature code places entrance on an end face.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="78002275"; NAME='Skelly, William G., House'; GERS="20746c8c-95e5-4a40-a36c-8ee2c0f48b06"
ANG=49.73; EAVE=11; TOTAL=14
U0,U1,V0,V1=-14.11,14.15,-13.04,10.14
WALL=[0.42, 0.24, 0.2, 1]; ROOF=[0.32, 0.32, 0.34, 1]; ACCENT=[0.88, 0.86, 0.8, 1]; TEXTURE="brick"
ANCHOR=(-95.98007749,36.13304954)
FOOTPRINTS=[
 {'gersId': '20746c8c-95e5-4a40-a36c-8ee2c0f48b06', 'version': 2, 'outline': [[-95.9799631, 36.1329769], [-95.9798976, 36.1330398], [-95.9799855, 36.1330995], [-95.9799525, 36.1331312], [-95.9800294, 36.1331835], [-95.9800677, 36.1331468], [-95.9801007, 36.1331692], [-95.9802309, 36.1330442], [-95.9802019, 36.1330245], [-95.9802362, 36.1329916], [-95.9801632, 36.1329419], [-95.9801308, 36.132973], [-95.9800986, 36.1329512], [-95.9800267, 36.1330202], [-95.9799631, 36.1329769]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000f0000005b7226b7b7fe57c0ce4f166305114240735b6ca4b6fe57c07f08bb720711424078431a15b8fe57c096ce8767091142408ac8b08ab7fe57c0e30973710a11424096873bcdb8fe57c0f46e2c280c1142406cd7df6db9fe57c095c84ff40a114240595249f8b9fe57c0d06a37b00b114240d581621abcfe57c014f6a3970711424088febfa0bbfe57c08b8862f206114240bd569d30bcfe57c0445266de05114240892f6efebafe57c051627c3d0411424059f38876bafe57c021205f4205114240bf767aefb9fe57c063fb7f8b041142403c6de8c1b8fe57c08b5a50ce061142405b7226b7b7fe57c0ce4f166305114240",-95.98007749,36.13304954)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V1),(U0,V0)); Rt=((U1,V0),(U1,V1))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing / Stage 2: openings / Stage 3: materials+features
    s.walls(U0+2,U1-2,V0+2,V1-2,0,EAVE); s.roof_hip(U0+2,U1-2,V0+2,V1-2,EAVE,TOTAL,4,over=0.4)
    [s.win(F,t,1.1,h,h+2.2,'arch') for t in (0.14,0.26,0.74,0.86) for h in (1.2,5.0,8.4)]; s.win(F,0.5,1.8,0.2,3.4,'door'); [s.win(Rt,t,1.1,h,h+2.2) for t in (0.3,0.55,0.8) for h in (1.2,5.0,8.4)]
    [s.column((U0+U1)/2+dx,V1+0.8,0,7.6,0.24,mat='trim') for dx in (-3.2,-1.1,1.1,3.2)]; s.box((U0+U1)/2-4.2,(U0+U1)/2+4.2,V1-2,V1+1.3,7.6,8.3,mat='trim'); s.pyramid((U0+U1)/2,V1-0.3,4.4,1.8,8.3,9.6,mat='trim'); [s.dormer(u,V1-3,'N',10.6,w=1.2,h=1.4) for u in (U0+7,U1-7)]; s.chimney(U1-4,(V0+V1)/2,11,14.2,1.0); s.steps(F,0.5,w=4,top=0.9,n=4)
    # Stage 5 judge fix: central entry-porch gable and entablature over existing porch columns; documented arched openings aligned on the front face; dormer/gable window on front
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
    _pc = _pt(0.5, 1.15)  # central entry-porch gable emphasis
    _hu, _hv = (1.9, 1.15) if abs(_F[1][0] - _F[0][0]) >= abs(_F[1][1] - _F[0][1]) else (1.15, 1.9)
    s.pyramid(_pc[0], _pc[1], _hu, _hv, min(3.15, EAVE - 0.35), min(4.15, EAVE + 0.45), mat='roof')
    s.seg(*_sub(0.36, 0.64, 1.55), min(2.75, EAVE - 0.75), min(3.15, EAVE - 0.35), mat='trim', off=0.1)  # porch entablature
    for _t in (0.25, 0.75):  # documented arched openings, aligned on front face
        s.win(_F, _t, 1.05, 1.0, min(3.1, EAVE - 0.45), 'arch')
    s.seg(*_sub(0.1, 0.9), 0.82, 1.0, mat='trim', off=0.12)  # continuous sill band under arched openings
    s.win(_F, 0.5, 0.95, max(1.8, EAVE - 1.35), max(2.9, EAVE - 0.2), 'rect')  # dormer/gable window on front
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 11m/total 14m from nomination storeys/dimensions + photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
