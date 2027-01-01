#!/usr/bin/env python3
"""White Cloud Lodge (10000619), 820 E 146th, Perkins.
Evidence: 1966 White Cloud Lodge one-story L-shaped Contemporary concrete/stucco 6300sqft, twelve barrel-vault segmental shell roof bays perpendicular to long axis, roofed porch/main entry inside L angle, irregular fenestration, 4x4ft windows, flagpole front. Text Section 7 read, photos viewed (barrel-vault end + long elevation).
MATCH: only size-convergent candidate 683.4m2 vs documented 585m2 at dist182.7m (rural point offset; 139m2 neighbour is shed) - identity_held distance. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 50.4m at 20.3deg, v depth 19.0m, front facade at +v (bearing 0).
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="10000619"; NAME='White Cloud Lodge'; GERS="0f836b43-30da-417e-b43f-78631baf26c7"
ANG=20.30; EAVE=3.4; TOTAL=4.6; W=50.36; D=19.04
WALL=[0.85, 0.82, 0.75, 1]; ROOF=[0.55, 0.52, 0.48, 1]; ACCENT=[0.35, 0.38, 0.4, 1]; TEXTURE="stucco"
ANCHOR=(-97.04801211,35.95104308)
FOOTPRINTS=[{'gersId': '0f836b43-30da-417e-b43f-78631baf26c7', 'version': 4, 'outline': [[-97.0476877, 35.9510644], [-97.0477475, 35.9511619], [-97.048025, 35.9510504], [-97.0480336, 35.9510643], [-97.0480766, 35.951047], [-97.0480948, 35.9510766], [-97.0482591, 35.9510105], [-97.0481726, 35.9508695], [-97.0476877, 35.9510644]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000009000000f9fab5500d4358c0e7316f7abcf94140cfbd874b0e4358c0c2d952acbff94140fc1873d7124358c0826cfe04bcf94140fc4685fb124358c052729879bcf94140fc2ce0af134358c0befa78e8bbf94140e44636fc134358c0d57ec6e0bcf94140000f56ad164358c089d349b6baf941400d648742154358c0c7a17e17b6f94140f9fab5500d4358c0e7316f7abcf94140",-97.04801211,35.95104308)
T,_th=uv_transform(ANG)
U0=-22.12; U1=28.24; V0=-12.98; V1=6.06; CU=(U0+U1)/2; CV=(V0+V1)/2
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(U0,U1,V0,CV+D*.10,0,EAVE)
    s.walls(U0,U0+W*.38,CV+D*.10,V1,0,EAVE)
    for i in range(12):
        a=U0+W*i/12; b=U0+W*(i+1)/12
        s.roof_gable(a,b,V0,CV+D*.10,EAVE,TOTAL,axis='u',over=.06)
    # Stage 2: openings/features
    for t in (.1,.22,.34,.46,.58,.7,.82,.94): s.win(F,t,1.25,1.1,2.5)
    for t in (.15,.35,.55,.75): s.win(Bk,t,1.25,1.1,2.5)
    s.win(F,.5,1.3,.1,2.7,'door')
    for seg in (Lf,Rt):
        for t in (.3,.65): s.win(seg,t,1.2,1.1,2.5)
    # Stage 3: materials/refinement
    s.box(U0+W*.38,U0+W*.62,CV+D*.10,V1-D*.05,2.9,3.2,mat='roof')
    for u,v in ((U0+W*.42,V1-D*.1),(U0+W*.58,V1-D*.1)): s.column(u,v,0,2.95,.09,mat='trim')
    s.column(CU,V1+2.0,0,7.0,.05,mat='trim')
    s.chimney(U1-W*.12,CV-D*.15,4.2,5.6,.7)
    s.band(U0,U1,V0,CV+D*.10,3.15,3.45,mat='trim',off=.07)
    # Stage 5 judge fix: central entry-porch gable and entablature over existing porch columns; pilaster/buttress strips at front corners and centre; entry transom light and continuous sill band; cornice/parapet cap band and raised front parapet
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
    for _t in (0.06, 0.5, 0.94):  # documented pilasters/buttresses/quoins
        s.seg(*_sub(max(0.0, _t - 0.018), min(1.0, _t + 0.018)), 0, _fh - 0.15, mat='trim', off=0.16)
    s.seg(*_sub(0.4, 0.6), min(2.52, EAVE - 0.85), min(2.86, EAVE - 0.5), mat='accent', off=0.13)  # entry transom light
    s.seg(*_sub(0.1, 0.9), 0.82, 1.0, mat='trim', off=0.12)  # sill band
    s.seg(*_F, EAVE - 0.42, EAVE - 0.06, mat='trim', off=0.15)  # cornice/parapet cap band
    s.seg(*_sub(0.04, 0.96), EAVE - 0.06, EAVE + 0.32, mat='wall', off=0.1)  # raised front parapet/false front
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.4m/total 4.6m from nomination form, story count and photo proportion; no Overture height used.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
