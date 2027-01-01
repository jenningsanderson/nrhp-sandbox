#!/usr/bin/env python3
"""Hales, W. T., House (78002245), 1521 N. Hudson Ave., Oklahoma City.
Evidence: 1916 W.T. Hales House, three-story Bedford stone + gray brick, formal east entrance portico on eight massive Corinthian columns, north portico over horseshoe carriage entrance, west service entrance, garden. Photo viewed: flat-roof classical mansion, tall portico right, bay window left, chimneys.
MATCH: chosen GERS 11591ee8-b8be-4736-aedb-1e03a1109b9d v2, score 35.9, dist 4.1m, area 482m2, sources ['Esri Community Maps', 'Microsoft ML Buildings'], evidence ['dist 4.1m'], margin 28.8 over next candidate. awaiting judge; score 35.9 nearest 4.1m
Frame: u axis -0.0deg from east, model 30.2x21.5m centred (-1.9,0.5) in footprint frame; anchor = footprint ring vertex-mean, never NRHP point.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="78002245"; NAME='Hales, W. T., House'; GERS="11591ee8-b8be-4736-aedb-1e03a1109b9d"
ANG=-0.03; EAVE=10.8; TOTAL=12.4; W=30.23; D=21.49; CU=-1.87; CV=0.55
U0=CU-W/2; U1=CU+W/2; V0=CV-D/2; V1=CV+D/2
WALL=[0.76, 0.72, 0.66, 1]; ROOF=[0.42, 0.4, 0.38, 1]; ACCENT=[0.85, 0.82, 0.76, 1]; TEXTURE="ashlar"
ANCHOR=(-97.51931592,35.48565273)
FOOTPRINTS=[{'gersId': '11591ee8-b8be-4736-aedb-1e03a1109b9d', 'version': 2, 'outline': [[-97.5192059, 35.4857373], [-97.5192059, 35.4857548], [-97.5194255, 35.4857549], [-97.5194255, 35.4856977], [-97.5195033, 35.4856977], [-97.5195034, 35.4855901], [-97.5193852, 35.48559], [-97.5193851, 35.4856124], [-97.5193611, 35.4856123], [-97.5193611, 35.4855605], [-97.5192697, 35.4855605], [-97.5192697, 35.4856135], [-97.5192069, 35.4856134], [-97.5192068, 35.4856556], [-97.5191698, 35.4856556], [-97.5191698, 35.4857373], [-97.5192059, 35.4857373]]}]
OUTLINE_UV=[[9.97, 9.35], [9.97, 11.29], [-9.94, 11.29], [-9.94, 4.97], [-16.99, 4.96], [-16.99, -6.93], [-6.28, -6.94], [-6.27, -4.46], [-4.09, -4.47], [-4.09, -10.2], [4.2, -10.19], [4.19, -4.33], [9.88, -4.34], [9.89, 0.32], [13.24, 0.33], [13.24, 9.36]]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000011000000fa1862ab3a6158c042f9cca32cbe4140fa1862ab3a6158c001f099362dbe414057cd73443e6158c096af70372dbe414057cd73443e6158c0089f9c572bbe414080eac48a3f6158c0089f9c572bbe41404b4a308b3f6158c07561ffd027be4140b1016c9b3d6158c0e0a128d027be4140e6a1009b3d6158c01b44108c28be414022d456363d6158c08684398b28be414022d456363d6158c05dddb1d826be414070d3fab63b6158c05dddb1d826be414070d3fab63b6158c0807f4a9528be4140e2d693af3a6158c0ebbf739428be4140187728af3a6158c0448f73f629be41408904f8133a6158c0448f73f629be41408904f8133a6158c042f9cca32cbe4140fa1862ab3a6158c042f9cca32cbe4140",-97.51931592,35.48565273)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def bays(s,seg,n,w,h0,h1,kind='rect',skip=()):
    for i in range(n):
        if i in skip: continue
        s.win(seg,(i+0.5)/n,w,h0,h1,kind)
def build():
    s=UVSculptor(PTS,T,_th)
    def flat(u0=U0,u1=U1,v0=V0,v1=V1,h=EAVE):
        s.box(u0,u1,v0,v1,h-0.18,h,mat='roof'); s.band(u0,u1,v0,v1,h-0.55,h,mat='trim',off=0.07)
    s.prism(OUTLINE_UV,0,EAVE,cap='roof')
    # STAGE2
    for lv in (1.4,4.8,8.0): bays(s,Rt,5,1.2,lv,lv+2.1); bays(s,F,7,1.2,lv,lv+2.1); bays(s,Bk,7,1.2,lv,lv+2.1); bays(s,Lf,5,1.2,lv,lv+2.1)
    s.win(Rt,0.5,2.0,0.3,3.6,'door')
    # STAGE3
    s.box(U1,U1+3.6,CV-5.5,CV+5.5,9.2,10.0,mat='trim')
    for i in range(6): s.column(U1+3.2,CV-5+i*2.0,0.4,9.2,0.34)
    s.box(CU-4,CU+4,V1,V1+3.0,4.4,5.0,mat='trim')
    for u in (CU-3.4,CU,CU+3.4): s.column(u,V1+2.7,0.3,4.4,0.26)
    s.band(U0,U1,V0,V1,10.0,10.8,mat='trim',off=0.11); s.chimney(CU-7,CV,10.8,12.8,0.9); s.chimney(CU+6,CV-4,10.8,12.8,0.9)
    s.steps(Rt,0.5,w=4.4,top=0.6,n=3)
    # Stage 5 judge fix: central entry-porch gable and entablature over existing porch columns; service/garage bay door with header on front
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
    s.win(_F, 0.74, 3.0, 0.1, min(2.85, EAVE - 0.45), 'door')  # service/garage bay door
    s.seg(*_sub(0.6, 0.88), min(2.95, EAVE - 0.35), min(3.2, EAVE - 0.1), mat='trim', off=0.12)  # bay header
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave {}m/total {}m from nomination stories/dimensions + photo proportion.".format(EAVE,TOTAL),photo_credit="NRHP nomination Text/Photos PDFs (cache-ok7-5)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
