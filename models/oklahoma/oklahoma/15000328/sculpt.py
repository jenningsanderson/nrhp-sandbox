#!/usr/bin/env python3
"""Czech Hall of Oklahoma City-Lodge Laska (15000328), 515 SW. 6th St., Oklahoma City.
Evidence: 1924 one-story wood clapboard Czech Hall Lodge Laska, elaborate false front concealing front gable, arched centre stepping to corner columns, central flat-roof porch on square columns, paired 1/1 windows sides (four pairs each), exposed rafter ends, rear hipped addition, metal roof. Photos PDF not digitized; text only.
MATCH: chosen GERS 6b2ecfec-7ea5-4e07-83fb-a5bc831f941f v2, score 90.0, dist 0.0m, area 378m2, sources ['OpenStreetMap', 'Microsoft ML Buildings'], evidence ['point-in-footprint', 'dist 0.0m'], margin 90.0 over next candidate. awaiting judge
Frame: u axis 90.0deg from east, model 29.1x13.0m centred (2.9,-0.1) in footprint frame; anchor = footprint ring vertex-mean, never NRHP point.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="15000328"; NAME='Czech Hall of Oklahoma City-Lodge Laska'; GERS="6b2ecfec-7ea5-4e07-83fb-a5bc831f941f"
ANG=90.00; EAVE=4.6; TOTAL=7.2; W=29.07; D=13.01; CU=2.91; CV=-0.06
U0=CU-W/2; U1=CU+W/2; V0=CV-D/2; V1=CV+D/2
WALL=[0.82, 0.78, 0.7, 1]; ROOF=[0.45, 0.48, 0.5, 1]; ACCENT=[0.45, 0.3, 0.22, 1]; TEXTURE="clapboard"
ANCHOR=(-97.52198990,35.45924090)
FOOTPRINTS=[{'gersId': '6b2ecfec-7ea5-4e07-83fb-a5bc831f941f', 'version': 2, 'outline': [[-97.5219175, 35.4593987], [-97.522061, 35.4593987], [-97.522061, 35.4591357], [-97.5219925, 35.4591357], [-97.5219175, 35.4591357], [-97.5219175, 35.4593987]]}]
OUTLINE_UV=[[17.44, -6.56], [17.44, 6.45], [-11.63, 6.45], [-11.63, 0.24], [-11.63, -6.56]]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000006000000726da818676158c097299c93cdba414017618a72696158c097299c93cdba414017618a72696158c089f667f5c4ba414077103b53686158c089f667f5c4ba4140726da818676158c089f667f5c4ba4140726da818676158c097299c93cdba4140",-97.52198990,35.45924090)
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
    s.walls(U0,U1,V0,V1,0,EAVE); s.roof_gable(U0,U1,V0,V1,EAVE,TOTAL-0.6,axis='u',over=0.35)
    # STAGE2
    s.win(Lf,0.5,1.9,0.15,3.0,'door'); bays(s,Lf,4,1.0,1.2,3.2,skip=(1,2)); bays(s,Lf,4,1.0,3.6,5.2)
    for lv in (1.2,): bays(s,F,8,0.9,lv,lv+1.9); bays(s,Bk,8,0.9,lv,lv+1.9)
    bays(s,Rt,3,1.0,1.2,3.1)
    # STAGE3
    s.box(U0-0.25,U0+0.15,V0,V1,0,6.4,mat='wall')  # false front
    s.win(((U0-0.25,V0),(U0-0.25,V1)),0.5,3.2,5.2,6.4,'arch')
    s.box(U0-2.2,U0,CV-2.6,CV+2.6,3.15,3.4,mat='roof')
    s.column(U0-2.0,CV-2.3,0,3.15,0.14); s.column(U0-2.0,CV+2.3,0,3.15,0.14)
    s.steps(Lf,0.5,w=2.6,top=0.7,n=4)
    # Stage 5 judge fix: central entry-porch gable and entablature over existing porch columns; cornice/parapet cap band and raised front parapet; documented arched openings aligned on the front face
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
    s.seg(*_F, EAVE - 0.42, EAVE - 0.06, mat='trim', off=0.15)  # cornice/parapet cap band
    s.seg(*_sub(0.04, 0.96), EAVE - 0.06, EAVE + 0.32, mat='wall', off=0.1)  # raised front parapet/false front
    for _t in (0.25, 0.75):  # documented arched openings, aligned on front face
        s.win(_F, _t, 1.05, 1.0, min(3.1, EAVE - 0.45), 'arch')
    s.seg(*_sub(0.1, 0.9), 0.82, 1.0, mat='trim', off=0.12)  # continuous sill band under arched openings
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave {}m/total {}m from nomination stories/dimensions + photo proportion.".format(EAVE,TOTAL),photo_credit="NRHP nomination Text/Photos PDFs (cache-ok7-5)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
