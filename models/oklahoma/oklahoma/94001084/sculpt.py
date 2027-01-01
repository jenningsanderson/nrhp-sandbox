#!/usr/bin/env python3
"""Edwards, Walter J. and Frances W., House (94001084), 1621 N.E. Grand Blvd., Oklahoma City.
Evidence read/viewed: NPS nomination Section 7 text + Photos PDF first photo viewed (cache-ok7-6). Tudor Revival brick house, complex steep roof: central clipped gable curving to SE eave, smaller projecting gables, south cutaway balcony with tall external chimney, shed/hipped sections, hipped dormer, tall end-wall chimneys, one-story front-gable foyer/entry bay, small hipped kitchen porch.
MATCH: chosen GERS a1b18ac5-ef07-4368-8647-6c87b4e6b4d0 v2 score 35.5 dist 4.5 m area 201.8 m2 name=None. 
Frame: u at -90 deg, front facade at +v (0 deg math), modelled 13.6 x 19.5 m within footprint extents, centre offset (0.7,-0.8) m from anchor. Anchor = footprint ring vertex-mean, never NRHP point.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="94001084"; NAME="Edwards, Walter J. and Frances W., House"; GERS="a1b18ac5-ef07-4368-8647-6c87b4e6b4d0"
ANG=-90; EAVE=7; TOTAL=10.8; W=13.56; D=19.52; UC=0.72; VC=-0.77
U0=UC-W/2; U1=UC+W/2; V0=VC-D/2; V1=VC+D/2
WALL=[0.48, 0.22, 0.17, 1]; ROOF=[0.35, 0.35, 0.36, 1]; ACCENT=[0.88, 0.85, 0.78, 1]; TEXTURE="brick"
ANCHOR=(-97.46577914,35.48567048)
FOOTPRINTS=[
 {'gersId': 'a1b18ac5-ef07-4368-8647-6c87b4e6b4d0', 'version': 2, 'outline': [[-97.4657065, 35.4856956], [-97.4657064, 35.4857251], [-97.4657647, 35.4857253], [-97.4657648, 35.4857132], [-97.4658836, 35.4857135], [-97.4658837, 35.4856884], [-97.4658953, 35.4856874], [-97.4658953, 35.4856711], [-97.4658819, 35.4856711], [-97.4658821, 35.4856164], [-97.4657517, 35.4856161], [-97.4657518, 35.4856028], [-97.4657055, 35.4856026], [-97.4657054, 35.4856392], [-97.4656802, 35.4856392], [-97.46568, 35.4856956], [-97.4657065, 35.4856956]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000001100000037c2a222ce5d58c0d2e7fe452bbe41406d623722ce5d58c055ac753d2cbe41406688be16cf5d58c07e2b233f2cbe414031e82917cf5d58c0259ea2d92bbe4140896f7209d15d58c0e4dc26dc2bbe414054cfdd09d15d58c0f60599092bbe41400c37853ad15d58c0268a35012bbe41400c37853ad15d58c0618e79782abe414018135102d15d58c0618e79782abe4140add22703d15d58c05c339ead28be41409ce337e0ce5d58c09ef419ab28be41406743a3e0ce5d58c04b6c883b28be41404f04711ece5d58c021edda3928be414085a4051ece5d58c0ebd3e06c29be4140435953b4cd5d58c0ebd3e06c29be4140af997cb3cd5d58c0d2e7fe452bbe414037c2a222ce5d58c0d2e7fe452bbe4140",-97.46577914,35.48567048)
T,_th=uv_transform(ANG)
_thd=math.radians(ANG); UVPTS=[(x*math.cos(_thd)+y*math.sin(_thd),-x*math.sin(_thd)+y*math.cos(_thd)) for x,y in PTS]
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint-rooted massing 13.6 x 19.5 m, eave 7 m
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.roof_hip(U0,U1,V0,V1,EAVE,TOTAL,4.6,over=0.4)
    # Stage 2: openings / bay rhythm from nomination + photo
    for i in range(5):
        t=(i+0.5)/5
        if abs(t-0.5)>0.01 or 2>2: s.win(F,t,1.0,0.35,3.15,'rect')
        for fl in range(1,2): s.win(F,t,0.82,fl*3.50+0.55,fl*3.50+3.05,'rect')
    for i in range(5):
        t=(i+0.5)/5
        for fl in range(2): s.win(Lf,t,0.80,fl*3.50+0.55,fl*3.50+3.05,'rect'); s.win(Rt,t,0.80,fl*3.50+0.55,fl*3.50+3.05,'rect')
    for i in range(2): s.win(Bk,(i+0.5)/2,0.80,3.50+0.55,3.50+3.05,'rect')
    s.win(F,0.5,1.9,0.05,2.9,'door')
    # Stage 3: materials/refinement - documented identity features
    s.box(U0+W*0.36,U1-W*0.36,V1,V1+2.0,2.9,3.25,mat='roof')
    for uu in (U0+W*0.38,U0+W*0.5,U1-W*0.38): s.column(uu,V1+1.75,0,2.9,0.16,mat='trim')
    s.steps(F,0.5,w=3.0,top=0.45,n=3)
    s.chimney(U1-W*0.18,VC,EAVE-1,TOTAL+0.9,0.95)
    s.dormer(UC,V1-D*0.22,'N',EAVE-1.1,w=1.5,h=1.5,depth=1.6)
    # Stage 5 judge fix: central entry-porch gable and entablature over existing porch columns; balcony/veranda/screen railing rhythm with head band; dormer/gable window on front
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
    s.rail(_F, 0.85, 1.85, n=max(7, int(_fl / 0.85)))  # balcony/veranda/screen railing rhythm
    s.seg(*_sub(0.06, 0.94), 1.85, 2.02, mat='trim', off=0.12)  # balcony/screen head band
    s.win(_F, 0.5, 0.95, max(1.8, EAVE - 1.35), max(2.9, EAVE - 0.2), 'rect')  # dormer/gable window on front
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7 m/total 10.8 m from 2 documented floor(s)/photo proportion; Overture height not relied on.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
