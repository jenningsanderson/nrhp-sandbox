#!/usr/bin/env python3
"""Berry, James E., House (80003294), 502 S. Duck St., Stillwater.
Evidence: Berry House picturesque two-story rectangular wood-frame lapped siding, three Tuscan columns front supporting upper story separated by belt course, double-hipped roof, three low dormers (front + each side), corner bay. Text read, exterior photo viewed.
MATCH: nearest 982m2/24x51m rejected as wrong building; 212.1m2 21x10m at 28.2m is only house-scale candidate - identity_held. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 21.1m at 178.9deg, v depth 10.1m, front facade at +v (bearing 270).
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="80003294"; NAME='Berry, James E., House'; GERS="0611b338-a939-4d68-95f1-3ff4232c6546"
ANG=178.91; EAVE=6.4; TOTAL=9.4; W=21.10; D=10.06
WALL=[0.88, 0.84, 0.74, 1]; ROOF=[0.42, 0.38, 0.34, 1]; ACCENT=[0.3, 0.32, 0.3, 1]; TEXTURE="wood"
ANCHOR=(-97.06305608,36.11625757)
FOOTPRINTS=[{'gersId': '0611b338-a939-4d68-95f1-3ff4232c6546', 'version': 4, 'outline': [[-97.0629399, 36.1162103], [-97.0629377, 36.1163012], [-97.0631723, 36.1163049], [-97.0631744, 36.1162139], [-97.0629399, 36.1162103]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000500000044071335074458c0abfaa6fadf0e4240dfcbd82b074458c0273e2df5e20e4240d7a0d4030b4458c0aaee3614e30e4240717ca30c0b4458c099ebd918e00e424044071335074458c0abfaa6fadf0e4240",-97.06305608,36.11625757)
T,_th=uv_transform(ANG)
U0=-10.55; U1=10.55; V0=-5.03; V1=5.03; CU=(U0+U1)/2; CV=(V0+V1)/2
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.roof_hip(U0,U1,V0,V1,EAVE,TOTAL,3.4,over=.5)
    s.roof_hip(U0+W*.18,U1-W*.18,V0+D*.18,V1-D*.18,8.2,9.8,2.2,over=.2)
    # Stage 2: openings/features
    s.win(F,.5,1.3,.3,2.9,'door')
    for t in (.18,.82): s.win(F,t,1.5,1.0,3.0); s.win(F,t,1.2,4.2,6.0)
    s.win(F,.5,1.2,4.2,6.0)
    for seg in (Lf,Rt,Bk):
        for t in (.3,.7): s.win(seg,t,1.05,1.1,3.0); s.win(seg,t,1.05,4.2,6.0)
    # Stage 3: materials/refinement
    for u in (CU-2.6,CU,CU+2.6): s.column(u,V1+1.1,.35,3.35,.17)
    s.box(CU-3.4,CU+3.4,V1,V1+1.5,3.3,3.62,mat='roof')
    s.band(U0,U1,V0,V1,3.35,3.68,mat='trim',off=.09)
    s.dormer(CU,V1-D*.12,'N',EAVE-.3,w=1.2,h=1.2,depth=1.3)
    s.dormer(U0+W*.08,CV,'W',EAVE-.3,w=1.1,h=1.1,depth=1.2)
    s.dormer(U1-W*.08,CV,'E',EAVE-.3,w=1.1,h=1.1,depth=1.2)
    s.chimney(CU-W*.25,CV,8.0,10.2,.75)
    s.steps(F,.5,w=2.6,top=.4,n=3)
    # Stage 5 judge fix: dormer/gable window on front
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
    s.win(_F, 0.5, 0.95, max(1.8, EAVE - 1.35), max(2.9, EAVE - 0.2), 'rect')  # dormer/gable window on front
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.4m/total 9.4m from nomination form, story count and photo proportion; no Overture height used.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
