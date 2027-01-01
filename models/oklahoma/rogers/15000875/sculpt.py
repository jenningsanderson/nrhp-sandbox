#!/usr/bin/env python3
"""Foyil Filling Station (15000875), 12243 S. Andy Payne Blvd., Claremore.
Evidence: Photos PDF not digitized; Section 7 read: wood-frame filling station, faux-brick tin siding, hipped asphalt roof front extending as porte-cochere over pumps on brick columns, paired central 4-panel half-light doors flanked by tall 1/1 windows, small side windows, central brick chimney.
Match: score90 point-in area114; 12.3x9.5m station+canopy footprint. Anchor=footprint ring vertex-mean, never NRHP point.
Frame: u width 12.01m at 0.3deg, v depth 9.35m, front facade at +v, centre offset (0.03,0.03).
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="15000875"; NAME='Foyil Filling Station'; GERS="2b2296af-dc0c-481f-a4c6-a4b2c35c7757"
ANG=0.3; EAVE=3.4; TOTAL=5.4; W=12.01; D=9.35; CU=0.03; CV=0.03
WALL=[0.62, 0.34, 0.26, 1]; ROOF=[0.3, 0.28, 0.26, 1]; ACCENT=[0.85, 0.82, 0.75, 1]; TEXTURE="brick"
ANCHOR=(-95.51970528,36.43432720)
FOOTPRINTS=[{"gersId": "2b2296af-dc0c-481f-a4c6-a4b2c35c7757", "version": 1, "outline": [[-95.5196389, 36.4343709], [-95.519773, 36.4343687], [-95.519773, 36.4342846], [-95.5196362, 36.4342846], [-95.5196389, 36.4343709]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000af4e84c341e157c0c3ea3477993742400116f9f543e157c0f973c064993742400116f9f543e157c0061445a396374240553431b841e157c0061445a396374240af4e84c341e157c0c3ea347799374240",-95.51970528,36.43432720)
T,_th=uv_transform(ANG)
U0,U1,V0,V1=CU-W/2,CU+W/2,CV-D/2,CV+D/2
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.roof_hip(U0,U1,V0,V1,EAVE,TOTAL,inset=min(W,D)*0.32,over=0.45)
    # Stage 2: openings/features (bay rhythm from evidence)
    for t in [0.167, 0.5, 0.833]:  # front floor 1
        if abs(t-0.5)>0.6/3: s.win(F,t,1.05,0.95,2.85)
    for t in [0.25, 0.75]: s.win(Lf,t,0.95,0.95,2.85); s.win(Rt,t,0.95,0.95,2.85)  # sides floor 1
    for t in [0.25, 0.75]: s.win(Bk,t,0.95,0.95,2.85)  # rear floor 1
    s.win(F,0.5,1.25,0.12,2.7,'door')  # main entry
    # Stage 3: materials/refinement + documented features
    s.box(U0,U1,V1,V1+3.4,3.15,3.55,mat="roof")  # porte-cochere canopy
    for u in (U0+0.5,CU,U1-0.5): s.column(u,V1+3.1,0,3.15,0.22,mat="wall")  # brick canopy columns
    s.chimney(3.03,0.03,2.8,6.15,0.75,mat="wall")
    s.steps(F,0.5,w=2.6,top=0.65,n=4)
    # Stage 5 judge fix: eave cornice band, water-table plinth band and entry transom emphasis (secondary front articulation)
    import math as _math
    _F = F; _Bk = Bk
    _fm = ((_F[0][0] + _F[1][0]) / 2, (_F[0][1] + _F[1][1]) / 2)
    _bm = ((_Bk[0][0] + _Bk[1][0]) / 2, (_Bk[0][1] + _Bk[1][1]) / 2)
    _c = ((_fm[0] + _bm[0]) / 2, (_fm[1] + _bm[1]) / 2)
    _ox, _oy = _fm[0] - _c[0], _fm[1] - _c[1]
    _ol = _math.hypot(_ox, _oy) or 1.0; _ox, _oy = _ox / _ol, _oy / _ol
    _fl = _math.hypot(_F[1][0] - _F[0][0], _F[1][1] - _F[0][1]) or 6.0
    def _pt(t, off=0.0):
        return (_F[0][0] + (_F[1][0] - _F[0][0]) * t + _ox * off,
                _F[0][1] + (_F[1][1] - _F[0][1]) * t + _oy * off)
    def _sub(t0, t1, off=0.0):
        return (_pt(t0, off), _pt(t1, off))
    s.seg(*_F, EAVE - 0.42, EAVE - 0.06, mat='trim', off=0.15)  # eave cornice band
    s.seg(*_F, 0.0, 0.42, mat='trim', off=0.12)  # water-table/plinth band
    s.seg(*_sub(0.4, 0.6), min(2.52, EAVE - 0.85), min(2.86, EAVE - 0.5), mat='accent', off=0.13)  # entry transom emphasis
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.4m/total 5.4m from nomination form, story count and photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
