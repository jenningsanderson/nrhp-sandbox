#!/usr/bin/env python3
"""Oklahoma County Courthouse (92000126), 321 Park Ave., Oklahoma City.
Evidence read/viewed: NPS nomination Section 7 text + Photos PDF first photo viewed (cache-ok7-6). Thirteen-story Indiana limestone Art Deco courthouse 1936-37, 203x132 ft base rising three stories then stepped-back 173x89 ft shaft ten more, granite wing walls/monumental steps, carved bands/dentils/medallions/inscriptions, vertical fenestration bands between limestone pilasters, embellished entrances.
MATCH: chosen GERS 30dbd77e-58b8-4487-896e-b1e76f1c3381 v1 score 25.0 dist 158.5 m area 2200.2 m2 name='Oklahoma County Courthouse'. Rejected point-in Municipal Building/City Hall footprint (NRHP point wrong); chose named Oklahoma County Courthouse footprint 158.5 m east.
Frame: u at -180 deg, front facade at +v (-90 deg math), modelled 62.1 x 42.3 m within footprint extents, centre offset (2.6,2.4) m from anchor. Anchor = footprint ring vertex-mean, never NRHP point.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="92000126"; NAME="Oklahoma County Courthouse"; GERS="30dbd77e-58b8-4487-896e-b1e76f1c3381"
ANG=-180; EAVE=48; TOTAL=50; W=62.09; D=42.34; UC=2.56; VC=2.42
U0=UC-W/2; U1=UC+W/2; V0=VC-D/2; V1=VC+D/2
WALL=[0.78, 0.72, 0.62, 1]; ROOF=[0.35, 0.35, 0.36, 1]; ACCENT=[0.16, 0.18, 0.22, 1]; TEXTURE="ashlar"
ANCHOR=(-97.51870276,35.46922871)
FOOTPRINTS=[
 {'gersId': '30dbd77e-58b8-4487-896e-b1e76f1c3381', 'version': 1, 'outline': [[-97.5189373, 35.4693419], [-97.5190566, 35.4693444], [-97.5190734, 35.4690336], [-97.5189538, 35.4690286], [-97.5189522, 35.4690586], [-97.5185214, 35.4690518], [-97.5185211, 35.4690224], [-97.5184011, 35.4690153], [-97.5183885, 35.4692765], [-97.5183888, 35.4693069], [-97.518389, 35.4693242], [-97.5185292, 35.4693286], [-97.518527, 35.4693913], [-97.5187317, 35.469395], [-97.5189357, 35.4693983], [-97.5189373, 35.4693419]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000100000002c0bcb44366158c03e92376513bc414078712c39386158c0c647307a13bc41404e4ea37f386158c0d25c024b09bc4140a3c8ff89366158c0c0f1102109bc4140fccb4983366158c02a74b91c0abc4140acd161742f6158c0a290aee309bc41404db21f732f6158c0b48b0eed08bc414078adce7b2d6158c06d697fb108bc4140d787f5462d6158c003249a4011bc414036a737482d6158c0c1a49d3f12bc4140cb660e492d6158c0561cbdd012bc4140590119952f6158c0ea09a6f512bc4140f4c5de8b2f6158c072439d0315bc414081b971e6326158c0f5f3a62215bc4140850e153e366158c025a6553e15bc41402c0bcb44366158c03e92376513bc4140",-97.51870276,35.46922871)
T,_th=uv_transform(ANG)
_thd=math.radians(ANG); UVPTS=[(x*math.cos(_thd)+y*math.sin(_thd),-x*math.sin(_thd)+y*math.cos(_thd)) for x,y in PTS]
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint-rooted massing 62.1 x 42.3 m, eave 48 m
    s.walls(U0,U1,V0,V1,0,EAVE*0.24); s.walls(U0+W*0.09,U1-W*0.09,V0+D*0.14,V1-D*0.14,EAVE*0.24,EAVE)
    s.box(U0+W*0.09,U1-W*0.09,V0+D*0.14,V1-D*0.14,EAVE,TOTAL,mat='roof')
    # Stage 2: openings / bay rhythm from nomination + photo
    for i in range(9):
        t=(i+0.5)/9
        if abs(t-0.5)>0.01 or 13>2: s.win(F,t,1.5,0.35,3.34,'rect')
        for fl in range(1,13): s.win(F,t,1.23,fl*3.69+0.55,fl*3.69+3.24,'rect')
    for i in range(7):
        t=(i+0.5)/7
        for fl in range(13): s.win(Lf,t,1.20,fl*3.69+0.55,fl*3.69+3.24,'rect'); s.win(Rt,t,1.20,fl*3.69+0.55,fl*3.69+3.24,'rect')
    for i in range(4): s.win(Bk,(i+0.5)/4,1.20,3.69+0.55,3.69+3.24,'rect')
    s.win(F,0.5,1.9,0.05,2.9,'door')
    # Stage 3: materials/refinement - documented identity features
    s.band(U0,U1,V0,V1,7.0-0.4,7.0,mat='trim',off=0.12)
    s.box(U0+W*0.12,U1-W*0.12,V1,V1+0.18,48.2,49.3,mat='accent')  # documented sign band, lettering not modelled
    s.steps(F,0.5,w=4.0,top=0.6,n=4)
    # Stage 5 judge fix: pilaster/buttress strips at front corners and centre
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
    for _t in (0.06, 0.5, 0.94):  # documented pilasters/buttresses/quoins
        s.seg(*_sub(max(0.0, _t - 0.018), min(1.0, _t + 0.018)), 0, _fh - 0.15, mat='trim', off=0.16)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 48 m/total 50 m from 13 documented floor(s)/photo proportion; Overture height not relied on.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
