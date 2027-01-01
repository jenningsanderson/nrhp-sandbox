#!/usr/bin/env python3
"""St. Cloud Hotel (84003131), 1216 Manvel Ave., Chandler.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-ok6-5). 1903-04/1929 two-story St Cloud Hotel, native sandstone side/back arched windows, red brick+pressed tin front, thirteen pairs cast-iron Corinthian engaged columns separating front windows, ornate parapet/cornice (photo).
MATCH: NRHP point ~500m east of Manvel Ave; corrected point in merged block footprint, identity_held merged/corrected-point; GERS 70d0b8c9-2598-4d2b-b6df-3100fa85fdfb v2. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 0.0deg, rect u -20.2..22.3 v -6.2..16.8, front E.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="84003131"; NAME="St. Cloud Hotel"; GERS="70d0b8c9-2598-4d2b-b6df-3100fa85fdfb"
ANG=0.00; EAVE=7.8; TOTAL=8.8
U0=-20.2; U1=22.3; V0=-6.2; V1=16.8
WALL=[0.58, 0.34, 0.28, 1]; ROOF=[0.4, 0.38, 0.36, 1]; ACCENT=[0.78, 0.7, 0.58, 1]; TEXTURE="brick"
ANCHOR=(-96.88115360,35.69818200)
FOOTPRINTS=[{'gersId': '70d0b8c9-2598-4d2b-b6df-3100fa85fdfb', 'version': 2, 'outline': [[-96.88096, 35.698334], [-96.881378, 35.698334], [-96.881378, 35.698122], [-96.881311, 35.698122], [-96.88131, 35.698042], [-96.881214, 35.698042], [-96.881214, 35.698126], [-96.880906, 35.698126], [-96.880906, 35.698286], [-96.880959, 35.698286], [-96.88096, 35.698334]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000b00000063450da6613858c0aad72d0263d941407d5a457f683858c0aad72d0263d941407d5a457f683858c01e4fcb0f5cd94140b9a64066673858c01e4fcb0f5cd94140d1e80e62673858c0029eb47059d94140c0b167cf653858c0029eb47059d94140c0b167cf653858c0603e59315cd9414069368fc3603858c0603e59315cd9414069368fc3603858c099a0866f61d941407b87dba1613858c099a0866f61d9414063450da6613858c0aad72d0263d94140",-96.88115360,35.69818200)
T,_th=uv_transform(ANG)
N=((U0,V1),(U1,V1)); S=((U1,V0),(U0,V0)); W=((U0,V1),(U0,V0)); E=((U1,V0),(U1,V1))
F,Bk,Lf,Rt=E,W,N,S
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.box(U0+0.15,U1-0.15,V0+0.15,V1-0.15,EAVE-0.18,EAVE+0.12,mat='roof')
    s.band(U0,U1,V0,V1,EAVE-0.05,EAVE+0.55,mat='wall',off=0.09)
    s.win(Lf,0.062,1.0,1.05,2.95); s.win(Lf,0.062,1.0,4.15,6.95)
    s.win(Lf,0.188,1.0,1.05,2.95); s.win(Lf,0.188,1.0,4.15,6.95)
    s.win(Lf,0.312,1.0,1.05,2.95); s.win(Lf,0.312,1.0,4.15,6.95)
    s.win(Lf,0.438,1.0,1.05,2.95); s.win(Lf,0.438,1.0,4.15,6.95)
    s.win(Lf,0.562,1.0,1.05,2.95); s.win(Lf,0.562,1.0,4.15,6.95)
    s.win(Lf,0.688,1.0,1.05,2.95); s.win(Lf,0.688,1.0,4.15,6.95)
    s.win(Lf,0.812,1.0,1.05,2.95); s.win(Lf,0.812,1.0,4.15,6.95)
    s.win(Lf,0.938,1.0,1.05,2.95); s.win(Lf,0.938,1.0,4.15,6.95)
    s.win(Rt,0.062,1.0,1.05,2.95); s.win(Rt,0.062,1.0,4.15,6.95)
    s.win(Rt,0.188,1.0,1.05,2.95); s.win(Rt,0.188,1.0,4.15,6.95)
    s.win(Rt,0.312,1.0,1.05,2.95); s.win(Rt,0.312,1.0,4.15,6.95)
    s.win(Rt,0.438,1.0,1.05,2.95); s.win(Rt,0.438,1.0,4.15,6.95)
    s.win(Rt,0.562,1.0,1.05,2.95); s.win(Rt,0.562,1.0,4.15,6.95)
    s.win(Rt,0.688,1.0,1.05,2.95); s.win(Rt,0.688,1.0,4.15,6.95)
    s.win(Rt,0.812,1.0,1.05,2.95); s.win(Rt,0.812,1.0,4.15,6.95)
    s.win(Rt,0.938,1.0,1.05,2.95); s.win(Rt,0.938,1.0,4.15,6.95)
    s.win(Bk,0.062,1.0,1.05,2.95); s.win(Bk,0.062,1.0,4.15,6.95)
    s.win(Bk,0.188,1.0,1.05,2.95); s.win(Bk,0.188,1.0,4.15,6.95)
    s.win(Bk,0.312,1.0,1.05,2.95); s.win(Bk,0.312,1.0,4.15,6.95)
    s.win(Bk,0.438,1.0,1.05,2.95); s.win(Bk,0.438,1.0,4.15,6.95)
    s.win(Bk,0.562,1.0,1.05,2.95); s.win(Bk,0.562,1.0,4.15,6.95)
    s.win(Bk,0.688,1.0,1.05,2.95); s.win(Bk,0.688,1.0,4.15,6.95)
    s.win(Bk,0.812,1.0,1.05,2.95); s.win(Bk,0.812,1.0,4.15,6.95)
    s.win(Bk,0.938,1.0,1.05,2.95); s.win(Bk,0.938,1.0,4.15,6.95)
    for i in range(8):
     t=(i+0.5)/8; s.win(F,t,1.25,4.45,7.3); s.win(F,t,1.5,0.6,3.5)
    for i in range(9):
     v=V0+0.7+i*(V1-V0-1.4)/8; s.column(U1+0.22,v,3.7,7.8,0.17,mat='trim')
    s.band(U0,U1,V0,V1,7.8,8.65,mat='trim',off=0.16)
    s.win(F,0.5,1.7,0.25,3.5,'door')
    # Stage 5 judge fix: documented arched openings aligned on the front face; cornice/parapet cap band with dentil/bracket course and raised front parapet; vertical reveal strips and string course separating merged/addition masses on the front
    import math as _math
    _F = E; _Bk = W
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
    for _t in (0.25, 0.75):  # documented arched openings, aligned on front face
        s.win(_F, _t, 1.05, 1.0, min(3.55, EAVE - 0.35), 'arch')
    s.seg(*_F, EAVE - 0.42, EAVE - 0.06, mat='trim', off=0.15)  # cornice/parapet cap band
    s.brackets(_F, EAVE - 0.42, n=max(5, int(_fl / 1.35)))  # dentil/bracket course
    s.seg(*_sub(0.04, 0.96), EAVE - 0.06, EAVE + 0.32, mat='wall', off=0.1)  # raised front parapet/false front
    for _t in (0.33, 0.67):  # vertical reveals separating merged/addition masses
        s.seg(*_sub(_t - 0.012, _t + 0.012), 0, EAVE - 0.12, mat='trim', off=0.13)
    s.seg(*_F, max(1.2, EAVE * 0.52), max(1.45, EAVE * 0.52 + 0.25), mat='trim', off=0.1)  # string course tying separated masses
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.8m/total 8.8m from nomination form, photo proportion and footprint height 4.811779975891113.",photo_credit="NRHP nomination Text/Photos PDF (cache-ok6-5)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
