#!/usr/bin/env python3
"""Kelley Club (14000594), 2300 N. Kelley Ave., Oklahoma City.
Evidence: One-story brick Kelley Club, faces west on N Kelley, central double wood doors with 9-pane lights, metal canopy with KELLEY CLUB sign, two round stone ornaments above, 9/9 windows flanking, stone coping, knee-high brick planter patio; similar south entry, shorter SE wing. Photos PDF not digitized; text only.
MATCH: chosen GERS c5d133b4-0e2d-4882-ba3e-e2dad6030673 v2, score 90.0, dist 0.0m, area 513m2, sources ['OpenStreetMap', 'Microsoft ML Buildings'], evidence ['point-in-footprint', 'dist 0.0m'], margin 79.0 over next candidate. awaiting judge
Frame: u axis -89.4deg from east, model 24.8x21.6m centred (-0.1,0.3) in footprint frame; anchor = footprint ring vertex-mean, never NRHP point.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="14000594"; NAME='Kelley Club'; GERS="c5d133b4-0e2d-4882-ba3e-e2dad6030673"
ANG=-89.43; EAVE=4.0; TOTAL=4.4; W=24.82; D=21.63; CU=-0.12; CV=0.30
U0=CU-W/2; U1=CU+W/2; V0=CV-D/2; V1=CV+D/2
WALL=[0.58, 0.36, 0.28, 1]; ROOF=[0.4, 0.38, 0.36, 1]; ACCENT=[0.85, 0.82, 0.76, 1]; TEXTURE="brick"
ANCHOR=(-97.49421615,35.49255258)
FOOTPRINTS=[{'gersId': 'c5d133b4-0e2d-4882-ba3e-e2dad6030673', 'version': 2, 'outline': [[-97.4943335, 35.492665], [-97.4943308, 35.4924423], [-97.4941055, 35.4924423], [-97.4940948, 35.4926607], [-97.4943335, 35.492665]]}]
OUTLINE_UV=[[-12.53, -10.51], [12.09, -10.51], [12.29, 9.91], [-11.84, 11.12]]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000004df4f928a35f58c022718fa50fbf4140f4d9a61da35f58c061d56a5908bf414085d1ac6c9f5f58c061d56a5908bf4140eac7cb3f9f5f58c022437d810fbf41404df4f928a35f58c022718fa50fbf4140",-97.49421615,35.49255258)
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
    s.walls(U0,U1,V0,V1,0,EAVE); flat()
    # STAGE2
    s.win(F,0.5,2.0,0.15,3.0,'door'); bays(s,F,4,1.2,1.0,3.2,skip=(1,2))
    s.win(Lf,0.5,2.0,0.15,3.0,'door'); bays(s,Lf,6,1.2,1.0,3.2,skip=(2,3))
    bays(s,Bk,4,1.2,1.0,3.2); bays(s,Rt,4,1.2,1.0,3.2)
    # STAGE3
    s.box(CU-3.5,CU+3.5,V1,V1+1.6,3.05,3.25,mat='accent')  # west canopy/sign band (lettering not modelled)
    s.box(U0-1.6,U0,CV-3.5,CV+3.5,3.05,3.25,mat='accent')
    s.win(F,0.38,0.7,3.35,4.0,'disc'); s.win(F,0.62,0.7,3.35,4.0,'disc')
    s.band(U0,U1,V0,V1,3.8,4.05,mat='trim',off=0.08); s.steps(F,0.5,w=2.6,top=0.35,n=2)
    # Stage 5 judge fix: documented canopy/awning slab on brackets over entry with sign/frieze band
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
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave {}m/total {}m from nomination stories/dimensions + photo proportion.".format(EAVE,TOTAL),photo_credit="NRHP nomination Text/Photos PDFs (cache-ok7-5)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
