#!/usr/bin/env python3
"""Sherman Machine and Iron Works Building (83002107), 26 E. Main St., Oklahoma City.
Evidence read/viewed: NPS nomination Section 7 text + Photos PDF first photo viewed (cache-ok7-6). Sherman Machine: 1899 one-story foundry with exaggerated arched windows/doors, corbelled brick/limestone wedge arches on shared pilasters, Romanesque symmetry, plus 1928 two-story red-brick east section; north facade altered, brick added above roofline.
MATCH: chosen GERS ded5346e-f91b-4e12-a4ea-48d213dec39b v2 score 36.5 dist 3.5 m area 964.6 m2 name=None. 
Frame: u at -180 deg, front facade at +v (-90 deg math), modelled 62.0 x 17.7 m within footprint extents, centre offset (6.2,1.4) m from anchor. Anchor = footprint ring vertex-mean, never NRHP point.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="83002107"; NAME="Sherman Machine and Iron Works Building"; GERS="ded5346e-f91b-4e12-a4ea-48d213dec39b"
ANG=-180; EAVE=6; TOTAL=7; W=62.01; D=17.74; UC=6.20; VC=1.36
U0=UC-W/2; U1=UC+W/2; V0=VC-D/2; V1=VC+D/2
WALL=[0.48, 0.22, 0.17, 1]; ROOF=[0.35, 0.35, 0.36, 1]; ACCENT=[0.88, 0.85, 0.78, 1]; TEXTURE="brick"
ANCHOR=(-97.51100016,35.46738866)
FOOTPRINTS=[
 {'gersId': 'ded5346e-f91b-4e12-a4ea-48d213dec39b', 'version': 2, 'outline': [[-97.5107266, 35.4674379], [-97.5114046, 35.4674566], [-97.5114105, 35.4673148], [-97.5107325, 35.4672961], [-97.5107266, 35.4674379]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000a00c9fbeaf6058c099b44e01d5bb414089015cdaba6058c051a62c9ed5bb41402f151bf3ba6058c0e877abf8d0bb414047205ed7af6058c03086cd5bd0bb4140a00c9fbeaf6058c099b44e01d5bb4140",-97.51100016,35.46738866)
T,_th=uv_transform(ANG)
_thd=math.radians(ANG); UVPTS=[(x*math.cos(_thd)+y*math.sin(_thd),-x*math.sin(_thd)+y*math.cos(_thd)) for x,y in PTS]
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint-rooted massing 62.0 x 17.7 m, eave 6 m
    s.walls(U0,U1-W*0.28,V0,V1,0,EAVE); s.walls(U1-W*0.28,U1,V0,V1,0,EAVE*1.55)
    s.box(U0,U1-W*0.28,V0,V1,EAVE,TOTAL,mat='roof'); s.box(U1-W*0.28,U1,V0,V1,EAVE*1.55,EAVE*1.65,mat='roof')
    # Stage 2: openings / bay rhythm from nomination + photo
    for i in range(8):
        t=(i+0.5)/8
        if abs(t-0.5)>0.01 or 1>2: s.win(F,t,1.5,0.35,3.40,'arch')
    for i in range(3):
        t=(i+0.5)/3
        for fl in range(1): s.win(Lf,t,1.20,fl*6.00+0.55,fl*6.00+5.55,'arch'); s.win(Rt,t,1.20,fl*6.00+0.55,fl*6.00+5.55,'arch')
    s.win(F,0.5,1.9,0.05,2.9,'door')
    # Stage 3: materials/refinement - documented identity features
    # Stage 5 judge fix: documented arched openings aligned on the front face; pilaster/buttress strips at front corners and centre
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
    for _t in (0.06, 0.5, 0.94):  # documented pilasters/buttresses/quoins
        s.seg(*_sub(max(0.0, _t - 0.018), min(1.0, _t + 0.018)), 0, _fh - 0.15, mat='trim', off=0.16)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6 m/total 7 m from 1 documented floor(s)/photo proportion; Overture height not relied on.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
