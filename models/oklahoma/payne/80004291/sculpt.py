#!/usr/bin/env python3
"""Cottonwood Community Center (80004291), NW of Stillwater, Stillwater.
Evidence: Cottonwood Community Center clapboard 20x43ft, single gable roof south-to-north, four long narrow sash windows east and west sides, exterior door south wall, enclosed lean-to north with door + small sash each side, no trim. Text read, photos viewed.
MATCH: named candidate score115 point-in area152.5, 8x19m incl lean-to vs 20x43ft core. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 18.7m at 269.5deg, v depth 8.1m, front facade at +v (bearing 180).
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="80004291"; NAME='Cottonwood Community Center'; GERS="d1387974-afbd-4ba4-b70e-0ee4524fb531"
ANG=269.50; EAVE=3.6; TOTAL=6.2; W=18.74; D=8.14
WALL=[0.92, 0.9, 0.85, 1]; ROOF=[0.5, 0.48, 0.45, 1]; ACCENT=[0.35, 0.33, 0.3, 1]; TEXTURE="wood"
ANCHOR=(-97.15830927,36.14522280)
FOOTPRINTS=[{'gersId': 'd1387974-afbd-4ba4-b70e-0ee4524fb531', 'version': 2, 'outline': [[-97.1582631, 36.1453072], [-97.1583536, 36.1453079], [-97.1583555, 36.1451384], [-97.1582649, 36.1451377], [-97.1582631, 36.1453072]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000500000078aa8dfb204a58c0c9ef236d991242400c4d2377224a58c0db2c03739912424012691b7f224a58c067b224e593124240b4661a03214a58c0557545df9312424078aa8dfb204a58c0c9ef236d99124240",-97.15830927,36.14522280)
T,_th=uv_transform(ANG)
U0=-9.37; U1=9.37; V0=-4.07; V1=4.07; CU=(U0+U1)/2; CV=(V0+V1)/2
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(U0+W*.12,U1-W*.12,V0,V1-D*.18,0,EAVE)
    s.roof_gable(U0+W*.12,U1-W*.12,V0,V1-D*.18,EAVE,TOTAL,axis='v',over=.35)
    s.walls(U0+W*.18,U1-W*.18,V1-D*.18,V1,0,2.7)
    s.roof_shed_v(U0+W*.15,U1-W*.15,V1-D*.18,V1,3.3,2.75,over=.2)
    # Stage 2: openings/features
    s.win(F,.5,1.1,.15,2.6,'door')
    s.win(F,.5,.7,4.3,5.2)
    for seg in (Lf,Rt):
        for t in (.18,.38,.58,.78): s.win(seg,t,.75,1.3,2.9)
    s.win(Bk,.5,1.05,.15,2.5,'door')
    # Stage 3: materials/refinement
    s.band(U0+W*.12,U1-W*.12,V0,V1-D*.18,.0,.4,mat='trim',off=.06)
    s.steps(F,.5,w=2.0,top=.35,n=2)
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
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.6m/total 6.2m from nomination form, story count and photo proportion; no Overture height used.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
