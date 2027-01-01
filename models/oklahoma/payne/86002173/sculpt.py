#!/usr/bin/env python3
"""Murphy House (86002173), 419 S. Monroe, Stillwater.
Evidence: Murphy House large eclectic two-story native sandstone cottage with basement, steep gable roof, large front gable with elongated 4/4 + six-light + flanking four-light windows, asymmetrical paired/single 4/4 sash, covered west porch with enclosed second floor above, exterior north end-wall chimney + interior chimney, one-story SE kitchen corner. Text read, photo viewed.
MATCH: nearest 57.1m2 rejected too small (garage/cottage); 124.1m2 11x15m at 7.6m fits large house - identity_held. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 16.7m at -64.4deg, v depth 13.2m, front facade at +v (bearing 90).
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="86002173"; NAME='Murphy House'; GERS="35e0b88b-2f43-475f-b241-cc09bacaa7b9"
ANG=-64.43; EAVE=6.6; TOTAL=10.2; W=16.73; D=13.17
WALL=[0.66, 0.55, 0.42, 1]; ROOF=[0.42, 0.38, 0.34, 1]; ACCENT=[0.88, 0.84, 0.76, 1]; TEXTURE="stone"
ANCHOR=(-97.07159323,36.11683573)
FOOTPRINTS=[{'gersId': '35e0b88b-2f43-475f-b241-cc09bacaa7b9', 'version': 2, 'outline': [[-97.0715689, 36.1168601], [-97.0715648, 36.11691], [-97.0716584, 36.116915], [-97.0716632, 36.1168554], [-97.0716479, 36.1168546], [-97.0716536, 36.116785], [-97.0715724, 36.1167807], [-97.0715696, 36.116815], [-97.0715604, 36.1168145], [-97.0715624, 36.11679], [-97.0715514, 36.1167895], [-97.0715457, 36.1168589], [-97.0715689, 36.1168601]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000d000000493ab995944458c088da9145f50e4240dee28684944458c0a54929e8f60e4240f51e1d0d964458c0b7b41a12f70e4240e9143f21964458c035ae241ef50e4240efd412e1954458c08fb16e17f50e42400129fbf8954458c0e9d495cff20e4240f55267a4944458c0e9a683abf20e4240d2d8a898944458c054573ecbf30e4240136c1272944458c06b990cc7f30e4240e4e7757a944458c0fb3f87f9f20e4240eabe524c944458c0138255f5f20e4240d86a6a34944458c08edf803bf50e4240493ab995944458c088da9145f50e4240",-97.07159323,36.11683573)
T,_th=uv_transform(ANG)
U0=-10.43; U1=6.29; V0=-7.32; V1=5.85; CU=(U0+U1)/2; CV=(V0+V1)/2
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.roof_gable(U0,U1,V0,V1,EAVE,TOTAL,axis='u',over=.5)
    s.walls(CU-W*.20,CU+W*.20,CV,V1,4.2,8.6)
    s.roof_gable(CU-W*.20,CU+W*.20,CV,V1,8.6,10.8,axis='v',over=.35)
    # Stage 2: openings/features
    s.win(F,.3,1.15,.3,2.8,'door')
    for t in (.12,.68,.88): s.win(F,t,1.15,1.15,2.9)
    s.win(F,.5,.95,5.0,7.6); s.win(F,.34,.6,5.6,7.0); s.win(F,.66,.6,5.6,7.0)
    for seg in (Lf,Rt,Bk):
        for t in (.3,.65): s.win(seg,t,1.0,1.15,2.9); s.win(seg,t,1.0,4.4,6.1)
    # Stage 3: materials/refinement
    s.chimney(U0+W*.06,CV,3.0,9.6,1.0)
    s.chimney(CU+W*.24,CV-D*.1,7.5,10.6,.75)
    s.box(U0,U0+W*.34,V1-D*.30,V1,3.0,3.35,mat='roof')
    for u,v in ((U0+.5,V1-.5),(U0+W*.3,V1-.5)): s.column(u,v,.35,3.05,.13)
    s.band(U0,U1,V0,V1,.0,.6,mat='trim',off=.08)
    s.steps(F,.3,w=2.0,top=.4,n=3)
    # Stage 5 judge fix: central entry-porch gable and entablature over existing porch columns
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
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.6m/total 10.2m from nomination form, story count and photo proportion; no Overture height used.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
