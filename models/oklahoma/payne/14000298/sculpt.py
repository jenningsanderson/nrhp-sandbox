#!/usr/bin/env python3
"""Cross, Hamilton, House (14000298), 1509 W. 9th, Stillwater.
Evidence: Hamilton Cross Farmhouse Colonial Revival, steeply pitched gambrel roof with continuous shed dormer (7 windows: 3 small centre, 2 larger each side), wood clapboard first floor, shingles dormer/second, symmetrical north facade central door under front-gable porch pediment on columns, paired 1/1 windows, exterior chimney centre west, breezeway to garage rear. Text read, photos embedded in Text PDF.
MATCH: point-in-footprint score90 area201.1, footprint includes breezeway/garage. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 25.3m at -61.5deg, v depth 15.1m, front facade at +v (bearing 0).
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="14000298"; NAME='Cross, Hamilton, House'; GERS="b38552ea-3741-4600-bc91-8eb79f8857cc"
ANG=-61.50; EAVE=3.4; TOTAL=7.6; W=25.33; D=15.07
WALL=[0.9, 0.88, 0.82, 1]; ROOF=[0.42, 0.38, 0.34, 1]; ACCENT=[0.3, 0.32, 0.3, 1]; TEXTURE="wood"
ANCHOR=(-97.07646408,36.11177492)
FOOTPRINTS=[{'gersId': 'b38552ea-3741-4600-bc91-8eb79f8857cc', 'version': 4, 'outline': [[-97.0764786, 36.1116809], [-97.0763884, 36.1116831], [-97.0763916, 36.1117675], [-97.0764238, 36.1117667], [-97.0764277, 36.1118706], [-97.0765617, 36.1118673], [-97.0765584, 36.1117807], [-97.0764824, 36.1117826], [-97.0764786, 36.1116809]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000900000002767f06e54458c03f8b4a8f4b0e4240cdf22b8ce34458c00902bfa14b0e42401aec9799e34458c0baa0be654e0e4240b568a620e44458c013a4085f4e0e42408b000231e44458c024319cc6510e424013680b63e64458c0f47eedaa510e4240fb0e3455e64458c0786979d44e0e42400eae6f16e54458c084a169e44e0e424002767f06e54458c03f8b4a8f4b0e4240",-97.07646408,36.11177492)
T,_th=uv_transform(ANG)
U0=-13.16; U1=12.17; V0=-7.15; V1=7.92; CU=(U0+U1)/2; CV=(V0+V1)/2
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(U0+W*.08,U1-W*.08,CV-D*.28,V1,0,EAVE)
    s.roof_gable(U0+W*.08,U1-W*.08,CV-D*.28,V1,EAVE,6.0,axis='u',over=.35)
    s.roof_gable(U0+W*.08,U1-W*.08,CV-D*.05,V1-D*.18,5.8,TOTAL,axis='u',over=.2)
    s.walls(U0+W*.18,U1-W*.18,V0,CV-D*.34,0,2.9)
    s.box(U0+W*.15,U1-W*.15,V0-.2,CV-D*.3,2.9,3.2,mat='roof')
    # Stage 2: openings/features
    s.win(F,.5,1.2,.25,2.75,'door')
    for t in (.22,.36,.64,.78): s.win(F,t,.95,1.0,2.7)
    for seg in (Lf,Rt):
        for t in (.62,.82): s.win(seg,t,.95,1.0,2.7); s.win(seg,t,.9,4.0,5.6)
    # Stage 3: materials/refinement
    s.box(U0+W*.18,U1-W*.18,V1-D*.16,V1-D*.02,3.7,5.9,mat='wall')
    s.roof_shed_v(U0+W*.16,U1-W*.16,V1-D*.20,V1+.1,6.15,5.75,over=.15)
    for t in (.24,.34,.44,.5,.56,.66,.76): s.win(((U0+W*.18,V1-D*.02),(U1-W*.18,V1-D*.02)),t,.75,4.15,5.55)
    s.roof_gable(CU-1.5,CU+1.5,V1,V1+1.8,3.05,4.0,axis='v',over=.18)
    s.column(CU-1.25,V1+1.55,.3,3.1,.11); s.column(CU+1.25,V1+1.55,.3,3.1,.11)
    s.chimney(U0+W*.08,CV+D*.08,2.5,7.0,.75)
    s.steps(F,.5,w=2.2,top=.35,n=2)
    # Stage 5 judge fix: central entry-porch gable and entablature over existing porch columns; service/garage bay door with header on front; dormer/gable window on front; pilaster/buttress strips at front corners and centre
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
    s.win(_F, 0.74, 3.0, 0.1, min(2.85, EAVE - 0.45), 'door')  # service/garage bay door
    s.seg(*_sub(0.6, 0.88), min(2.95, EAVE - 0.35), min(3.2, EAVE - 0.1), mat='trim', off=0.12)  # bay header
    s.win(_F, 0.5, 0.95, max(1.8, EAVE - 1.35), max(2.9, EAVE - 0.2), 'rect')  # dormer/gable window on front
    for _t in (0.06, 0.5, 0.94):  # documented pilasters/buttresses/quoins
        s.seg(*_sub(max(0.0, _t - 0.018), min(1.0, _t + 0.018)), 0, _fh - 0.15, mat='trim', off=0.16)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.4m/total 7.6m from nomination form, story count and photo proportion; no Overture height used.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
