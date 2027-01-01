#!/usr/bin/env python3
"""Municipal Auditorium (16000850), 201 North Walker Ave., Oklahoma City.
Evidence: 1936-37 Municipal Auditorium, five-story limestone+blond brick Art Deco, Civic Center, 6000-seat main auditorium, plaza in front (east, Walker Ave), Hall of Mirrors/Little Theatre wings. Nomination photos in text (interior viewed).
MATCH: chosen GERS 83b097ff-5078-4a0f-bd1f-1277c96a4e4e v3, score 90.0, dist 0.0m, area 6895m2, sources ['OpenStreetMap', 'Microsoft ML Buildings'], evidence ['point-in-footprint', 'dist 0.0m'], margin 76.5 over next candidate. awaiting judge; merged/complex footprint modelled as prism
Frame: u axis -1.7deg from east, model 111.7x74.5m centred (-14.9,-2.1) in footprint frame; anchor = footprint ring vertex-mean, never NRHP point.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="16000850"; NAME='Municipal Auditorium'; GERS="83b097ff-5078-4a0f-bd1f-1277c96a4e4e"
ANG=-1.72; EAVE=17.0; TOTAL=21.0; W=111.69; D=74.48; CU=-14.90; CV=-2.13
U0=CU-W/2; U1=CU+W/2; V0=CV-D/2; V1=CV+D/2
WALL=[0.78, 0.7, 0.56, 1]; ROOF=[0.42, 0.4, 0.38, 1]; ACCENT=[0.35, 0.4, 0.42, 1]; TEXTURE="brick"
ANCHOR=(-97.52338839,35.46908620)
FOOTPRINTS=[{'gersId': '83b097ff-5078-4a0f-bd1f-1277c96a4e4e', 'version': 3, 'outline': [[-97.5240133, 35.4692746], [-97.5241619, 35.4692783], [-97.5241666, 35.4691528], [-97.5240192, 35.4691491], [-97.5240326, 35.4687901], [-97.5239588, 35.4687883], [-97.5239604, 35.468744], [-97.5233869, 35.4687299], [-97.5230668, 35.468722], [-97.5229877, 35.4687856], [-97.5229857, 35.468838], [-97.522959, 35.4688373], [-97.5229459, 35.468837], [-97.5229427, 35.4689237], [-97.522941, 35.4689674], [-97.5229394, 35.4690118], [-97.5229382, 35.4690441], [-97.5229365, 35.4690892], [-97.5229348, 35.4691343], [-97.5229317, 35.469218], [-97.5229469, 35.4692183], [-97.5229725, 35.469219], [-97.5229704, 35.4692751], [-97.5230422, 35.4693392], [-97.5234254, 35.4693489], [-97.5236032, 35.4693534], [-97.5236011, 35.469409], [-97.5239338, 35.4694174], [-97.5239365, 35.4693442], [-97.5240106, 35.469346], [-97.5240133, 35.4692746]]}]
OUTLINE_UV=[[-57.25, 19.12], [-70.73, 19.12], [-70.74, 5.24], [-57.37, 5.24], [-57.4, -34.47], [-50.7, -34.46], [-50.7, -39.36], [1.32, -39.36], [30.35, -39.37], [37.31, -32.12], [37.31, -26.33], [39.74, -26.33], [40.92, -26.33], [40.93, -16.74], [40.94, -11.91], [40.93, -7.0], [40.94, -3.43], [40.94, 1.56], [40.95, 6.55], [40.95, 15.8], [39.57, 15.8], [37.25, 15.8], [37.25, 22.01], [30.53, 28.89], [-4.22, 28.93], [-20.35, 28.94], [-20.35, 35.09], [-50.52, 35.11], [-50.53, 27.02], [-57.25, 27.02]]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000001f000000d18a146f896158c0f7eba93011bc4140ca935ade8b6158c07a9cb34f11bc4140f42911f28b6158c0d669ee320dbc4140789ed387896158c053b9e4130dbc41406cc207c0896158c02318625001bc4140e49c7d8a886158c0ac9f484101bc41408b993391886158c01e19abcdffbb4140e9a9c42b7f6158c024946357ffbb4140e5e72bed796158c036751e15ffbb414075ed66a1786158c0f96aa22a01bc4140a5710399786158c09f8f32e202bc414087890629786158c08d5253dc02bc4140f28414f2776158c0cf13cfd902bc4140a58ba8e4776158c0dfe819b105bc4140342f87dd776158c0f0f1ae1f07bc41408d32d1d6776158c01338239408bc414010b5c8d1776158c0ddf016a309bc41409f58a7ca776158c012746a1d0bbc41402efc85c3776158c047f7bd970cbc4140ab6285b6776158c0e658de550fbc4140da4246f6776158c0a59762580fbc4140450da661786158c0b7d4415e0fbc4140ab31d758786158c0dfa9db3411bc414063dbfd85796158c08b5d914e13bc414053b93fcd7f6158c0f0f4ef9f13bc41402e05ffb6826158c01aa2afc513bc4140932930ae826158c05ab9179815bc41403711a221886158c030968ede15bc4140912bf52c886158c09dc8827813bc41407870c163896158c014419c8713bc4140d18a146f896158c0f7eba93011bc4140",-97.52338839,35.46908620)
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
    s.walls(CU-26,CU+20,CV-18,CV+18,EAVE,20.2); s.box(CU-26,CU+20,CV-18,CV+18,19.9,20.5,mat='roof')
    # STAGE2
    for lv in (2.0,6.2,10.4): bays(s,Rt,10,1.8,lv,lv+3.0); bays(s,F,14,1.8,lv,lv+3.0); bays(s,Bk,14,1.8,lv,lv+3.0)
    bays(s,Rt,5,2.6,0.4,5.4,'arch')
    # STAGE3
    s.band(U0,U1,V0,V1,15.8,17.0,mat='trim',off=0.12)
    for i in range(11): s.box(U1-0.1,U1+0.35,V0+3+i*(D-6)/10-0.4,V0+3+i*(D-6)/10+0.4,0,17.0,mat='trim')
    s.steps(Rt,0.5,w=16,top=0.9,n=4); s.box(CU-6,CU+6,CV-6,CV+6,20.2,21.0,mat='trim')
    # Stage 5 judge fix: vertical reveal strips and string course separating merged/addition masses on the front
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
    for _t in (0.33, 0.67):  # vertical reveals separating merged/addition masses
        s.seg(*_sub(_t - 0.012, _t + 0.012), 0, _fh - 0.12, mat='trim', off=0.13)
    s.seg(*_F, max(1.2, _fh * 0.52), max(1.45, _fh * 0.52 + 0.25), mat='trim', off=0.1)  # string course tying separated masses
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave {}m/total {}m from nomination stories/dimensions + photo proportion.".format(EAVE,TOTAL),photo_credit="NRHP nomination Text/Photos PDFs (cache-ok7-5)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
