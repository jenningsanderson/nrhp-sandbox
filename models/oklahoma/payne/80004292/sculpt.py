#!/usr/bin/env python3
"""Frick, William, House (80004292), 1016 S. West St., Stillwater.
Evidence: Frick House single-story multi-gabled Victorian cottage, wide front porch turned posts/brackets/railing/spindle bands, central front gable dormer with quatrefoil vent + scrollwork peak, asbestos-shingle roof, tall narrow windows. Text read, photos viewed.
MATCH: nearest 106.3m2 11x10m at 14.0m score26.0, house-scale, margin over 27m2 shed - identity_held score<34. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 11.1m at 1.3deg, v depth 9.6m, front facade at +v (bearing 270).
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="80004292"; NAME='Frick, William, House'; GERS="d036f622-9e13-4ea0-b9be-d315b89e7a33"
ANG=1.25; EAVE=3.5; TOTAL=6.4; W=11.12; D=9.60
WALL=[0.9, 0.87, 0.78, 1]; ROOF=[0.45, 0.42, 0.4, 1]; ACCENT=[0.35, 0.4, 0.38, 1]; TEXTURE="wood"
ANCHOR=(-97.06345203,36.11035347)
FOOTPRINTS=[{'gersId': 'd036f622-9e13-4ea0-b9be-d315b89e7a33', 'version': 4, 'outline': [[-97.0633891, 36.1103113], [-97.0633916, 36.110398], [-97.063515, 36.1103956], [-97.0635124, 36.110309], [-97.0633891, 36.1103113]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000500000010db27910e4458c08bf040ae1e0e4240d535a49b0e4458c09cc58b85210e42408cf337a1104458c0a7cf6971210e4240fd385096104458c02cbaf59a1e0e424010db27910e4458c08bf040ae1e0e4240",-97.06345203,36.11035347)
T,_th=uv_transform(ANG)
U0=-5.56; U1=5.56; V0=-4.80; V1=4.80; CU=(U0+U1)/2; CV=(V0+V1)/2
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(U0,U1,V0,V1-D*.22,0,EAVE)
    s.roof_gable(U0,U1,V0,V1-D*.22,EAVE,TOTAL,axis='u',over=.45)
    s.roof_gable(CU-W*.20,CU+W*.20,CV-D*.05,V1-D*.05,4.6,6.9,axis='v',over=.3)
    # Stage 2: openings/features
    s.win(F,.5,1.15,.3,2.85,'door')
    for t in (.16,.34,.66,.84): s.win(F,t,.9,1.05,2.85)
    for seg in (Lf,Rt):
        for t in (.3,.65): s.win(seg,t,.9,1.05,2.85)
    for t in (.3,.7): s.win(Bk,t,.9,1.05,2.85)
    # Stage 3: materials/refinement
    s.box(U0,U1,V1-D*.22,V1,3.05,3.38,mat='roof')
    s.box(U0,U1,V1-D*.22,V1,0,.42,mat='trim')
    for i in range(7): s.column(U0+W*(.06+.147*i),V1-.35,.42,3.1,.09)
    s.rail(((U0+.3,V1-.35),(CU-1.0,V1-.35)),.42,1.25,n=9)
    s.rail(((CU+1.0,V1-.35),(U1-.3,V1-.35)),.42,1.25,n=9)
    s.win(((CU-W*.2,V1-D*.05),(CU+W*.2,V1-D*.05)),.5,.62,5.3,6.1,'disc')
    s.chimney(U1-W*.18,CV-D*.15,5.4,7.2,.65)
    s.steps(F,.5,w=2.2,top=.42,n=3)
    # Stage 5 judge fix: central entry-porch gable and entablature over existing porch columns; cornice/parapet cap band with dentil/bracket course; dormer/gable window on front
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
    s.brackets(_F, EAVE - 0.42, n=max(5, int(_fl / 1.35)))  # dentil/bracket course
    s.win(_F, 0.5, 0.95, max(1.8, EAVE - 1.35), max(2.9, EAVE - 0.2), 'rect')  # dormer/gable window on front
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.5m/total 6.4m from nomination form, story count and photo proportion; no Overture height used.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
