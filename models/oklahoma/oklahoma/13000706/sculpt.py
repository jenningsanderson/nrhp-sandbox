#!/usr/bin/env python3
"""Wesley Hospital (13000706), 300 NW 12th St., Oklahoma City.
Evidence: 1911/1927/1931/1947 three-story red brick Classical Revival hospital, cast-stone trim, belt courses/cornices, medical medallions, W-shaped footprint of three wings + entrance block, faces north to NW 12th, basement raised at rear. Photos PDF not digitized; text only.
MATCH: chosen GERS e041c35a-0202-47cf-91e1-77e83013869b v2, score 32.9, dist 7.1m, area 4180m2, sources ['OpenStreetMap', 'Microsoft ML Buildings'], evidence ['dist 7.1m'], margin 17.4 over next candidate. identity_held: score 32.9, nearest footprint 7.1m, W-plan/size converge but footprint is merged/oversize (4180m2). Awaiting judge.
Frame: u axis -0.5deg from east, model 92.7x50.7m centred (-5.3,16.3) in footprint frame; anchor = footprint ring vertex-mean, never NRHP point.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="13000706"; NAME='Wesley Hospital'; GERS="e041c35a-0202-47cf-91e1-77e83013869b"
ANG=-0.45; EAVE=11.5; TOTAL=12.2; W=92.74; D=50.70; CU=-5.30; CV=16.29
U0=CU-W/2; U1=CU+W/2; V0=CV-D/2; V1=CV+D/2
WALL=[0.55, 0.3, 0.24, 1]; ROOF=[0.35, 0.34, 0.33, 1]; ACCENT=[0.82, 0.78, 0.7, 1]; TEXTURE="brick"
ANCHOR=(-97.51802933,35.48258259)
FOOTPRINTS=[{'gersId': 'e041c35a-0202-47cf-91e1-77e83013869b', 'version': 2, 'outline': [[-97.5175726, 35.4829563], [-97.5185784, 35.4829628], [-97.5185999, 35.482526], [-97.5185838, 35.4825042], [-97.5184443, 35.4825042], [-97.5184309, 35.4825216], [-97.5184255, 35.482574], [-97.5180661, 35.4825828], [-97.5178918, 35.4825806], [-97.5178918, 35.4825456], [-97.5178757, 35.4825282], [-97.5178569, 35.4825129], [-97.5178301, 35.4825085], [-97.517645, 35.4825063], [-97.5176208, 35.4825151], [-97.5176021, 35.4825304], [-97.5175829, 35.4825446], [-97.5175726, 35.4829563]]}]
OUTLINE_UV=[[41.07, 41.63], [-50.1, 41.63], [-51.67, -6.66], [-50.19, -9.06], [-37.55, -8.96], [-36.35, -7.03], [-35.9, -1.23], [-3.33, -0.0], [12.47, -0.12], [12.5, -3.99], [13.97, -5.9], [15.69, -7.58], [18.12, -8.05], [34.9, -8.16], [37.09, -7.17], [38.77, -5.46], [40.5, -3.88]]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000120000009093d3e81f6158c0d6f21483d1bd41405e1a7563306158c0a1979bb9d1bd41405e8da2bd306158c01fbc7669c3bd4140114f1b7a306158c0619797b2c2bd41400c5300312e6158c0619797b2c2bd4140182fccf82d6158c08ace8d44c3bd414066fa25e22d6158c030f31dfcc4bd4140a42ab7fe276158c05aceef45c5bd414076f7a523256158c08f577b33c5bd414076f7a523256158c0136ae10dc4bd414029b91ee0246158c0e932eb7bc3bd414082604491246158c0f6b292fbc2bd41409a18dc20246158c061c5a9d6c2bd4140077c7e18216158c0964e35c4c2bd4140aeeefdb2206158c0c029070ec3bd4140d2f58e64206158c0b4a95f8ec3bd4140011e0714206158c042ee7d05c4bd41409093d3e81f6158c0d6f21483d1bd4140",-97.51802933,35.48258259)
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
    for lv in (1.2,4.8,8.4): bays(s,F,14,1.1,lv,lv+2.2)
    for lv in (1.2,4.8,8.4): bays(s,Bk,12,1.1,lv,lv+2.2); bays(s,Lf,6,1.1,lv,lv+2.2); bays(s,Rt,6,1.1,lv,lv+2.2)
    s.win(F,0.5,2.4,0.1,3.4,'door')
    # STAGE3
    s.band(U0,U1,V0,V1,10.9,11.5,mat='trim',off=0.09); s.band(U0,U1,V0,V1,4.2,4.55,mat='trim',off=0.07)
    s.box(CU-4,CU+4,V1-1,V1+1.2,0,3.8,mat='trim'); s.steps(F,0.5,w=4,top=0.5,n=3)
    for t in (0.2,0.5,0.8): s.win(F,t,0.9,9.6,10.5,'disc')  # medical medallions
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
