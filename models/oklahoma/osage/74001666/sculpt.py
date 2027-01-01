#!/usr/bin/env python3
"""Osage Agency (74001666), Agency Hill, Pawhuska.
Evidence read/viewed: Section 7 + photo: Osage Agency complex on Agency Hill; modelled building is the named footprint 'Osage Nation Superintendent's Home' immediately south of present Agency building: two-story sandstone, wrap-around open porch east/north with semi-enclosed sleeping porch above (later), roof line with widow's walk unchanged since 1870s. Other agency buildings (dormitory, 1922 agency) not modelled - complex flagged.
MATCH: score 24.3 dist 15.7m area 223.3m2 name 'Osage Nation Superintendent's Home'; complex identity_held, modelled named building only. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 15.2m at 80.0deg, v depth 20.5m, front facade at -v.
No procedural generator; explicit dimensions/features from evidence above."""
import sys
from pathlib import Path
REF="74001666"; NAME='Osage Agency'; GERS="0d6fb0b0-cb01-477e-99a1-cb77f19716ea"
ANG=80.0; EAVE=6.8; TOTAL=9.4; W=15.2; D=20.5
WALL=[0.62, 0.55, 0.45, 1]; ROOF=[0.45, 0.45, 0.46, 1]; ACCENT=[0.2, 0.2, 0.22, 1]; TEXTURE="stone"
ANCHOR=(-96.34058045,36.66584005)
FOOTPRINTS=[
 {'gersId': '0d6fb0b0-cb01-477e-99a1-cb77f19716ea', 'version': 2, 'outline': [[-96.3405814, 36.6658584], [-96.3407035, 36.6658756], [-96.3407197, 36.6658018], [-96.3405957, 36.6657844], [-96.3405992, 36.6657682], [-96.3404975, 36.6657539], [-96.3404679, 36.6658894], [-96.3405281, 36.6658979], [-96.3405336, 36.6658732], [-96.3405769, 36.6658793], [-96.3405814, 36.6658584]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000b0000000fa8ed15cc1558c029e219d93a5542407f880d16ce1558c0299a62693b5542409626005ace1558c0184f4efe38554240202ae851cc1558c0ef17586c38554240cd429660cc1558c0c0db72e437554240aab706b6ca1558c09cd77d6c375542409ef5df39ca1558c064e025dd3b5542409e375f36cb1558c0cf7c73243c5542401bcc704dcb1558c035a440553b5542407ad10d03cc1558c0ac4a6c883b5542400fa8ed15cc1558c029e219d93a554240",-96.34058045,36.66584005)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_hip(-W2,W2,-D2,D2,EAVE,TOTAL,inset=6.5,over=0.4)
    # Stage 2: openings/features (bay rhythm from evidence)
    F=((-W2,-D2),(W2,-D2)); Bk=((W2,D2),(-W2,D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
    for t in (0.167, 0.333, 0.5, 0.667, 0.833): s.win(F,t,1.05,0.95,3.05,'rect')
    for t in (0.2, 0.4, 0.6, 0.8): s.win(Lf,t,0.95,0.95,3.05,'rect'); s.win(Rt,t,0.95,0.95,3.05,'rect')
    for t in (0.25, 0.5, 0.75): s.win(Bk,t,0.95,0.95,3.05,'rect')
    for t in (0.167, 0.333, 0.5, 0.667, 0.833): s.win(F,t,1.05,4.35,6.35,'rect')
    for t in (0.2, 0.4, 0.6, 0.8): s.win(Lf,t,0.95,4.35,6.35,'rect'); s.win(Rt,t,0.95,4.35,6.35,'rect')
    for t in (0.25, 0.5, 0.75): s.win(Bk,t,0.95,4.35,6.35,'rect')
    s.win(F,0.5,1.7,0.2,3.0,'door')  # principal entry
    # Stage 3: materials/refinement
    s.band(-W2,W2,-D2,D2,EAVE-0.42,EAVE-0.12,mat='trim',off=0.08)  # cornice/eave band
    s.box(-W2-0.12,W2+0.12,-D2-0.12,D2+0.12,0,0.45,mat='trim')  # foundation plinth
    s.box(-W2,W2,-D2-1.8,-D2,0,0.35,mat='trim'); s.box(-W2,W2,-D2-1.8,-D2,3.1,3.35,mat='roof')  # wrap porch deck/roof front
    for i in range(7): s.column(-W2+0.6+i*(W-1.2)/6,-D2-1.6,0.35,3.1,0.11)
    s.box(-W2-1.8,-W2,-D2,D2,0,0.35,mat='trim'); s.box(-W2-1.8,-W2,-D2,D2,3.1,3.35,mat='roof')  # side porch
    s.rail(((-3.5,0),(3.5,0)),9.0,9.9,n=11)  # widow's walk rail (simplified, on ridge)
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
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.8m/total 9.4m from nomination stories/dimensions + photo proportion; Overture height 4.606014251708984 noted, not used as total.",photo_credit="NRHP nomination Photos PDF / cited sources in docstring")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
