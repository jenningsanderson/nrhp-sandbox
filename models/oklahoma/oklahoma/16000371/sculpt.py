#!/usr/bin/env python3
"""Edmond Ice Company (16000371), 101-109 W. 2nd St., Edmond.
Evidence: Edmond Ice Co complex from 1909: east asymmetrical single-story brick/stone creamery+ice house (4000sqft) attached to two-story brick bottling works, west rock-face concrete-block stable, modern metal building far west. Photos in nomination text viewed (interior/stable).
MATCH: chosen GERS 949de9bc-013c-4e60-ad4f-f4283e0c792e v4, score 31.3, dist 8.7m, area 429m2, sources ['Microsoft ML Buildings'], evidence ['dist 8.7m'], margin 11.3 over next candidate. identity_held: score 31.3 nearest 8.7m, complex/partial footprint 429m2; stable/metal building not modelled. Awaiting judge.
Frame: u axis 84.9deg from east, model 24.1x24.5m centred (-1.4,-1.2) in footprint frame; anchor = footprint ring vertex-mean, never NRHP point.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="16000371"; NAME='Edmond Ice Company'; GERS="949de9bc-013c-4e60-ad4f-f4283e0c792e"
ANG=84.90; EAVE=7.5; TOTAL=8.2; W=24.13; D=24.54; CU=-1.41; CV=-1.21
U0=CU-W/2; U1=CU+W/2; V0=CV-D/2; V1=CV+D/2
WALL=[0.58, 0.36, 0.28, 1]; ROOF=[0.4, 0.38, 0.36, 1]; ACCENT=[0.82, 0.78, 0.7, 1]; TEXTURE="brick"
ANCHOR=(-97.48419549,35.65365414)
FOOTPRINTS=[{'gersId': '949de9bc-013c-4e60-ad4f-f4283e0c792e', 'version': 4, 'outline': [[-97.4842455, 35.6536444], [-97.4842573, 35.6535363], [-97.4840603, 35.6535221], [-97.4840366, 35.6537393], [-97.4841631, 35.6537484], [-97.4841693, 35.6536913], [-97.4843131, 35.6537016], [-97.4843187, 35.6536497], [-97.4842455, 35.6536444]]}]
OUTLINE_UV=[[-1.47, 4.41], [-13.47, 4.41], [-13.45, -13.48], [10.65, -13.48], [10.64, -1.99], [4.3, -1.99], [4.28, 11.06], [-1.48, 11.06]]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000090000000d6fd6e0fd5e58c0559ba49eaad341405a965412fe5e58c0da9fd513a7d34140af720dd8fa5e58c04c5bb79ca6d341404ac4a574fa5e58c012ceb8baadd34140851b3a87fc5e58c0fae70e07aed341408b4e3ba1fc5e58c001971128acd341408f615ffcfe5e58c0e3ab787eacd34140d755dc13ff5e58c026451acbaad341400d6fd6e0fd5e58c0559ba49eaad34140",-97.48419549,35.65365414)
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
    s.walls(U0,U1,V0,CV+2,0,4.2); s.walls(U0,U1,CV+2,V1,0,EAVE); flat(U0,U1,CV+2,V1); s.box(U0,U1,V0,CV+2,3.9,4.2,mat='roof')
    # STAGE2
    bays(s,Lf,5,1.6,0.8,3.4); bays(s,F,4,1.4,0.9,3.2); bays(s,F,4,1.4,4.8,6.8); bays(s,Bk,5,1.4,1.0,3.4); bays(s,Rt,4,1.4,4.8,6.8)
    s.win(Lf,0.5,2.2,0.1,3.4,'door')
    # STAGE3
    s.band(U0,U1,CV+2,V1,6.9,7.5,mat='trim',off=0.09); s.chimney(CU-6,CV+6,7.5,11.5,1.0)  # detached iron chimney as brick stack
    # Stage 5 judge fix: service/garage bay door with header on front; vertical reveal strips and string course separating merged/addition masses on the front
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
    for _t in (0.33, 0.67):  # vertical reveals separating merged/addition masses
        s.seg(*_sub(_t - 0.012, _t + 0.012), 0, _fh - 0.12, mat='trim', off=0.13)
    s.seg(*_F, max(1.2, _fh * 0.52), max(1.45, _fh * 0.52 + 0.25), mat='trim', off=0.1)  # string course tying separated masses
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave {}m/total {}m from nomination stories/dimensions + photo proportion.".format(EAVE,TOTAL),photo_credit="NRHP nomination Text/Photos PDFs (cache-ok7-5)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
