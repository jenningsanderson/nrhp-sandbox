#!/usr/bin/env python3
"""Tuton's Drugstore (80003278), 1st and Main Sts., Arcadia.
Evidence: 1917 Tuton's Drugstore, two-story sandstone territorial commercial 25x70ft, symmetrical lower floor arched doorways SE corner + larger arched windows, repeated western south half, rectangular window row south, two arched second-floor east windows, keystoned voussoirs, wood stair west end to apartment.
MATCH: chosen GERS aa5ff3a1-044c-44f3-b79b-d3681125dc64 v4, score 38.4, dist 1.6m, area 63m2, sources ['Microsoft ML Buildings'], evidence ['dist 1.6m'], margin 27.9 over next candidate. identity_held: point-nearest footprint only 63m2 (partial); modelled full 25x70ft at NRHP point. Awaiting judge.
Frame: u axis 89.8deg from east, model 21.3x7.6m centred (-6.3,2.7) in footprint frame; anchor = footprint ring vertex-mean, never NRHP point.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="80003278"; NAME="Tuton's Drugstore"; GERS="aa5ff3a1-044c-44f3-b79b-d3681125dc64"
ANG=89.83; EAVE=7.4; TOTAL=8.1; W=21.30; D=7.60; CU=-6.33; CV=2.72
U0=CU-W/2; U1=CU+W/2; V0=CV-D/2; V1=CV+D/2
WALL=[0.68, 0.5, 0.38, 1]; ROOF=[0.42, 0.4, 0.38, 1]; ACCENT=[0.8, 0.72, 0.6, 1]; TEXTURE="stone"
ANCHOR=(-97.32537850,35.66330430)
FOOTPRINTS=[{'gersId': 'aa5ff3a1-044c-44f3-b79b-d3681125dc64', 'version': 4, 'outline': [[-97.3253414, 35.6633467], [-97.3254153, 35.6633469], [-97.3254156, 35.6632619], [-97.3253417, 35.6632617], [-97.3253414, 35.6633467]]}]
OUTLINE_UV=[[4.7, -3.34], [4.7, 3.34], [-4.7, 3.34], [-4.7, -3.34]]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000003b42bc64d25458c06b346f8be8d441408ec7b19ad35458c095b31c8de8d44140ede6f39bd35458c0679714c4e5d441409a61fe65d25458c03d1867c2e5d441403b42bc64d25458c06b346f8be8d44140",-97.32537850,35.66330430)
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
    bays(s,Bk,6,1.7,0.9,3.8,'arch'); bays(s,Bk,7,1.1,4.8,6.7); bays(s,Rt,2,1.5,0.9,3.8,'arch'); bays(s,Rt,2,1.4,4.8,6.7,'arch')
    bays(s,F,7,1.1,1.4,3.4); bays(s,F,7,1.1,4.8,6.7); s.win(Bk,0.82,1.7,0.1,3.8,'arch'); s.win(Bk,0.3,1.5,0.1,3.8,'arch')
    # STAGE3
    s.band(U0,U1,V0,V1,6.8,7.4,mat='trim',off=0.1); s.band(U0,U1,V0,V1,4.25,4.6,mat='trim',off=0.07)
    for i in range(7): s.box(U0-1.8,U0,V0+0.6+i*0.85, V0+1.25+i*0.85,0.3+i*0.52,0.55+i*0.52,mat='accent')  # west wood stair
    # Stage 5 judge fix: documented arched openings aligned on the front face; entry steps at central door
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
    for _t in (0.25, 0.75):  # documented arched openings, aligned on front face
        s.win(_F, _t, 1.05, 1.0, min(3.1, EAVE - 0.45), 'arch')
    s.seg(*_sub(0.1, 0.9), 0.82, 1.0, mat='trim', off=0.12)  # continuous sill band under arched openings
    s.steps(_F, 0.5, w=2.4, top=0.55, n=3)  # entry steps
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave {}m/total {}m from nomination stories/dimensions + photo proportion.".format(EAVE,TOTAL),photo_credit="NRHP nomination Text/Photos PDFs (cache-ok7-5)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
