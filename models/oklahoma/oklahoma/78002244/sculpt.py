#!/usr/bin/env python3
"""Calvary Baptist Church (78002244), 2nd and Walnut Sts., Oklahoma City.
Evidence: Calvary Baptist Church, almost-square three-story box, sanctuary two stories, symmetrical Walnut St (west) facade English Tudor fenestration, low arches white stone against red brick, stained glass with cross mullions, flanking portals, three low Greco-Roman parapets. Photo viewed.
MATCH: chosen GERS 187a689d-5031-4aa2-9dda-4082a2d7d665 v2, score 90.0, dist 0.0m, area 680m2, sources ['OpenStreetMap', 'Microsoft ML Buildings'], evidence ['point-in-footprint', 'dist 0.0m'], margin 87.4 over next candidate. awaiting judge
Frame: u axis 87.2deg from east, model 28.7x24.6m centred (-0.0,4.0) in footprint frame; anchor = footprint ring vertex-mean, never NRHP point.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="78002244"; NAME='Calvary Baptist Church'; GERS="187a689d-5031-4aa2-9dda-4082a2d7d665"
ANG=87.18; EAVE=11.5; TOTAL=13.0; W=28.75; D=24.55; CU=-0.05; CV=3.97
U0=CU-W/2; U1=CU+W/2; V0=CV-D/2; V1=CV+D/2
WALL=[0.55, 0.32, 0.26, 1]; ROOF=[0.4, 0.38, 0.36, 1]; ACCENT=[0.85, 0.82, 0.76, 1]; TEXTURE="brick"
ANCHOR=(-97.50862131,35.46992087)
FOOTPRINTS=[{'gersId': '187a689d-5031-4aa2-9dda-4082a2d7d665', 'version': 2, 'outline': [[-97.5088081, 35.4697978], [-97.5085818, 35.4697888], [-97.5085802, 35.4698156], [-97.508536, 35.4698139], [-97.5085236, 35.4700214], [-97.5085749, 35.4700234], [-97.5085734, 35.4700487], [-97.5087925, 35.4700574], [-97.5088081, 35.4697978]]}]
OUTLINE_UV=[[-14.42, 16.24], [-14.41, -4.3], [-11.44, -4.3], [-11.43, -8.31], [11.53, -8.3], [11.53, -3.64], [14.33, -3.64], [14.31, 16.24]]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000009000000275cd94f906058c0cb5d955522bc4140d095ad9a8c6058c07803160a22bc41402999f7938c6058c04793e6ea22bc4140ad3594da8b6058c065daa3dc22bc4140a1cf91a68b6058c0c7b546a929bc414041c4bc7d8c6058c068ad0dba29bc4140652772778c6058c07f03498e2abc4140cefc6a0e906058c0141f44d72abc4140275cd94f906058c0cb5d955522bc4140",-97.50862131,35.46992087)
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
    s.walls(U0,U1,V0,V1,0,EAVE); flat()
    # STAGE2
    bays(s,F,6,2.0,5.8,10.2,'arch'); bays(s,F,6,1.7,1.2,4.6,'arch')
    bays(s,Bk,6,1.8,2.0,6.4,'arch'); bays(s,Lf,5,1.8,2.0,6.4,'arch'); bays(s,Rt,5,1.8,2.0,6.4,'arch')
    s.win(F,0.14,1.9,0.1,4.4,'arch'); s.win(F,0.86,1.9,0.1,4.4,'arch')
    # STAGE3
    for cu in (CU-9,CU,CU+9): s.box(cu-4.2,cu+4.2,V1,V1+0.35,11.5,13.0,mat='wall'); s.band(cu-4.2,cu+4.2,V1,V1+0.35,12.6,13.0,mat='trim',off=0.06)
    s.band(U0,U1,V0,V1,5.1,5.6,mat='trim',off=0.08); s.steps(F,0.14,w=2.8,top=0.7,n=3); s.steps(F,0.86,w=2.8,top=0.7,n=3)
    # Stage 5 judge fix: cornice/parapet cap band and raised front parapet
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
    s.seg(*_F, EAVE - 0.42, EAVE - 0.06, mat='trim', off=0.15)  # cornice/parapet cap band
    s.seg(*_sub(0.04, 0.96), EAVE - 0.06, EAVE + 0.32, mat='wall', off=0.1)  # raised front parapet/false front
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave {}m/total {}m from nomination stories/dimensions + photo proportion.".format(EAVE,TOTAL),photo_credit="NRHP nomination Text/Photos PDFs (cache-ok7-5)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
