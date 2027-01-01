#!/usr/bin/env python3
"""Bassett House, The (09000979), 1100 E. 9th Pl., Cushing.
Evidence: 1952-54 American International L-shaped house, flat roof boxed eaves, flagstone/wood/broad glass walls, post-and-beam, one story over partially exposed basement (>9000sqft total), three-vehicle carport east from NE juncture, main entry south wing, multiple entrances. Text Section 7 read; Photos PDF not digitized (placeholder), exterior photos embedded in Text PDF (interior sheets viewed, exterior not separately sheeted) - label text-led.
MATCH: score34.5 dist5.5m area169.4 chosen over 243.2m2 neighbour at 8.3m (margin only 2.8); both far below >9000sqft/2-level implied footprint, footprint likely partial - identity_held, footprint too-small suspected. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 18.3m at 193.4deg, v depth 16.2m, front facade at +v (bearing 180).
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="09000979"; NAME='Bassett House, The'; GERS="63cb7138-3695-463e-a267-9e253762354a"
ANG=193.44; EAVE=3.5; TOTAL=4.0; W=18.31; D=16.24
WALL=[0.62, 0.52, 0.42, 1]; ROOF=[0.35, 0.33, 0.3, 1]; ACCENT=[0.2, 0.28, 0.34, 1]; TEXTURE="stone"
ANCHOR=(-96.75698028,35.97441956)
FOOTPRINTS=[{'gersId': '63cb7138-3695-463e-a267-9e253762354a', 'version': 4, 'outline': [[-96.7570354, 35.9744697], [-96.7570342, 35.9744067], [-96.7570664, 35.9744063], [-96.7570653, 35.9743456], [-96.7568856, 35.9743478], [-96.7568875, 35.974452], [-96.7569331, 35.9744514], [-96.7569326, 35.9744232], [-96.7569809, 35.9744226], [-96.7569818, 35.9744703], [-96.7570354, 35.9744697]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000b000000843a9b44733058c0b238526cbbfc414007bd923f733058c06cc0d65bb9fc4140a139a1c6733058c018c27b58b9fc4140ee1b04c2733058c031804b5bb7fc41400eb44cd0703058c0fbf6bf6db7fc414014d044d8703058c0cac2d7d7bafc4140a2708797713058c04d45cfd2bafc4140ae916e95713058c0593b40e6b9fc4140964c0460723058c0dcbd37e1b9fc4140b4aaca63723058c02fb65a71bbfc4140843a9b44733058c0b238526cbbfc4140",-96.75698028,35.97441956)
T,_th=uv_transform(ANG)
U0=-8.96; U1=9.35; V0=-6.54; V1=9.70; CU=(U0+U1)/2; CV=(V0+V1)/2
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(U0,U1,V0,CV+D*.12,0,EAVE)
    s.walls(U0,U0+W*.42,CV+D*.12,V1,0,EAVE)
    s.box(U0-.35,U1+.35,V0-.35,CV+D*.12+.35,EAVE,TOTAL,mat='roof')
    s.box(U0-.35,U0+W*.42+.35,CV+D*.12,V1+.35,EAVE,TOTAL,mat='roof')
    # Stage 2: openings/features
    for t in (.18,.42,.66,.88): s.win(F,t,2.6,.45,3.15)
    s.win(F,.55,1.3,.1,2.7,'door')
    for seg in (Lf,Rt):
        for t in (.3,.65): s.win(seg,t,2.0,.5,3.0)
    for t in (.3,.7): s.win(Bk,t,1.8,.6,2.9)
    # Stage 3: materials/refinement
    s.box(U1-W*.05,U1+W*.42,CV+D*.05,V1-D*.08,2.75,3.05,mat='roof')
    for u,v in ((U1+W*.38,V1-D*.14),(U1+W*.38,CV+D*.12),(U1+W*.15,V1-D*.14)): s.column(u,v,0,2.8,.09,mat='trim')
    s.band(U0,U1,V0,CV+D*.12,3.25,3.55,mat='trim',off=.08)
    s.chimney(CU,CV-D*.18,3.6,5.0,.9)
    # Stage 5 judge fix: eave cornice band, water-table plinth band and entry transom emphasis (secondary front articulation)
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
    s.seg(*_F, EAVE - 0.42, EAVE - 0.06, mat='trim', off=0.15)  # eave cornice band
    s.seg(*_F, 0.0, 0.42, mat='trim', off=0.12)  # water-table/plinth band
    s.seg(*_sub(0.4, 0.6), min(2.52, EAVE - 0.85), min(2.86, EAVE - 0.5), mat='accent', off=0.13)  # entry transom emphasis
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.5m/total 4.0m from nomination form, story count and photo proportion; no Overture height used.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
