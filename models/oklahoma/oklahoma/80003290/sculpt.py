#!/usr/bin/env python3
"""Plaza Court (80003290), 1100 Classen Dr., Oklahoma City.
Evidence read/viewed: NPS nomination Section 7 text + Photos PDF first photo viewed (cache-ok7-6). Two-story brick/stucco wedge shopping court c.300 ft along Classen, 60 ft ends/160 ft mid with triangular rear projection and later roof parking; clay-tile roof painted gold, flame-top finials/knob peaks, curved entry canopies, classical urn relief, arched openings, large ground glass; PLAZA COURT roof sign in photo.
MATCH: chosen GERS 144c592e-2726-4b77-9b1a-0540a35b1e8f v1 score 90.0 dist 0.0 m area 1290.8 m2 name=None. Wedge footprint only partly captures 300 ft court/parking addition; flagged complex.
Frame: u at -205 deg, front facade at +v (-115 deg math), modelled 63.1 x 42.6 m within footprint extents, centre offset (2.3,-0.1) m from anchor. Anchor = footprint ring vertex-mean, never NRHP point.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="80003290"; NAME="Plaza Court"; GERS="144c592e-2726-4b77-9b1a-0540a35b1e8f"
ANG=-205; EAVE=8; TOTAL=10.5; W=63.10; D=42.60; UC=2.28; VC=-0.15
U0=UC-W/2; U1=UC+W/2; V0=VC-D/2; V1=VC+D/2
WALL=[0.82, 0.74, 0.6, 1]; ROOF=[0.55, 0.25, 0.16, 1]; ACCENT=[0.72, 0.55, 0.22, 1]; TEXTURE="brick"
ANCHOR=(-97.52148004,35.47972282)
FOOTPRINTS=[
 {'gersId': '144c592e-2726-4b77-9b1a-0540a35b1e8f', 'version': 1, 'outline': [[-97.5213404, 35.4798835], [-97.5218004, 35.4798835], [-97.5217937, 35.4798616], [-97.5215805, 35.4796836], [-97.5215926, 35.4796716], [-97.5215175, 35.4796159], [-97.5213042, 35.4794444], [-97.521264, 35.4794761], [-97.5212667, 35.4798245], [-97.5213404, 35.4798835]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000a000000590520a45d6158c0ec3191d26cbd41408b42812d656158c0ec3191d26cbd414091306711656158c0994ddb1a6cbd4140ce6e2d93616158c0ba36af4566bd41407bb5edc5616158c0f66805e165bd4140abb2ef8a606158c02092c60d64bd41401e914a0c5d6158c00b20216f5ebd41404225ae635c6158c0585b0c795fbd41409b3f016f5c6158c0e7a8a3e36abd4140590520a45d6158c0ec3191d26cbd4140",-97.52148004,35.47972282)
T,_th=uv_transform(ANG)
_thd=math.radians(ANG); UVPTS=[(x*math.cos(_thd)+y*math.sin(_thd),-x*math.sin(_thd)+y*math.cos(_thd)) for x,y in PTS]
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint-rooted massing 63.1 x 42.6 m, eave 8 m
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.roof_hip(U0,U1,V0,V1,EAVE,TOTAL,14.5,over=0.4)
    # Stage 2: openings / bay rhythm from nomination + photo
    for i in range(12):
        t=(i+0.5)/12
        if abs(t-0.5)>0.01 or 2>2: s.win(F,t,1.5,0.35,3.40,'arch')
        for fl in range(1,2): s.win(F,t,1.23,fl*4.00+0.55,fl*4.00+3.55,'arch')
    for i in range(5):
        t=(i+0.5)/5
        for fl in range(2): s.win(Lf,t,1.20,fl*4.00+0.55,fl*4.00+3.55,'arch'); s.win(Rt,t,1.20,fl*4.00+0.55,fl*4.00+3.55,'arch')
    for i in range(6): s.win(Bk,(i+0.5)/6,1.20,4.00+0.55,4.00+3.55,'arch')
    s.win(F,0.5,1.9,0.05,2.9,'door')
    # Stage 3: materials/refinement - documented identity features
    s.box(U0+W*0.12,U1-W*0.12,V1,V1+0.18,8.2,9.3,mat='accent')  # documented sign band, lettering not modelled
    for i in range(12): s.box(U0+W*i/12+0.3,U0+W*(i+1)/12-0.3,V1,V1+1.0,3.1,3.32,mat='accent')
    for i in range(7): s.cone(U0+W*(i+0.5)/7,V1,0.42,EAVE+0.6,EAVE+2.0,mat='accent',seg=8)
    # Stage 5 judge fix: sill band and central arched opening aligned on front face; sign/frieze band (lettering not modelled); vertical reveal strips and string course separating merged/addition masses on the front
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
    s.seg(*_sub(0.1, 0.9), 0.82, 1.0, mat='trim', off=0.12)  # continuous sill band under arched openings
    s.win(_F, 0.5, 1.15, min(2.55, EAVE - 1.15), min(3.6, EAVE - 0.25), 'arch')  # central arched opening/keystone emphasis
    s.seg(*_sub(0.08, 0.92), min(2.95, EAVE - 0.5), min(3.55, EAVE - 0.08), mat='accent', off=0.13)  # sign/frieze band (lettering not modelled)
    for _t in (0.33, 0.67):  # vertical reveals separating merged/addition masses
        s.seg(*_sub(_t - 0.012, _t + 0.012), 0, _fh - 0.12, mat='trim', off=0.13)
    s.seg(*_F, max(1.2, _fh * 0.52), max(1.45, _fh * 0.52 + 0.25), mat='trim', off=0.1)  # string course tying separated masses
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 8 m/total 10.5 m from 2 documented floor(s)/photo proportion; Overture height not relied on.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
