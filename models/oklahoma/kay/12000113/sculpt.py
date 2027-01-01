#!/usr/bin/env python3
"""Santa Fe Depot (12000113), Near jct. of S. 1st & W. Oklahoma, Ponca City.
Evidence: NPS Text+Photos digitized, Section 7 read, photos viewed. 1911 Mission/Spanish Colonial Revival Santa Fe Depot stucco concrete foundation cruciform plan green tile cross-gabled roof narrow overhang shaped parapets arched openings front gabled projection flat porticos both sides boarded openings louvered gable vent overhead door stucco chimney flared base. Lettering not modelled.
MATCH: identity_held: chosen cand2 dist 37.5 score 2.5 area 1203 west of point depot-scale; cand0/cand1 1978/3421m2 east rejected as milling/industrial merged footprints. Size/road/track convergence only. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 88.8deg from east; model rect u[-21.7,21.7] v[-13.87,13.87] m about anchor; front = +v unless feature code places entrance on an end face (see evidence).
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="12000113"; NAME='Santa Fe Depot'; GERS="82e03386-f1b9-4d58-8347-cea03d8e5ad2"
ANG=88.82; EAVE=5.2; TOTAL=8.2
U0,U1,V0,V1=-21.7,21.7,-13.87,13.87
WALL=[0.84, 0.78, 0.68, 1]; ROOF=[0.36, 0.48, 0.42, 1]; ACCENT=[0.6, 0.42, 0.32, 1]; TEXTURE="stucco"
ANCHOR=(-97.08571513,36.70340160)
FOOTPRINTS=[
 {'gersId': '82e03386-f1b9-4d58-8347-cea03d8e5ad2', 'version': 2, 'outline': [[-97.0858754, 36.7032079], [-97.0855648, 36.7032028], [-97.0855548, 36.7035953], [-97.0858655, 36.7036004], [-97.0858754, 36.7032079]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000fba188fb7e4558c0f9646ab7025a4240156cc8e4794558c0523aa28c025a42400301d7ba794558c0468f29690f5a4240b39602d27e4558c0ecb9f1930f5a4240fba188fb7e4558c0f9646ab7025a4240",-97.08571513,36.70340160)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V1),(U0,V0)); Rt=((U1,V0),(U1,V1))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing / Stage 2: openings / Stage 3: materials+features
    s.walls(U0+8,U1-8,V0+6,V1-6,0,EAVE); s.roof_gable(U0+8,U1-8,V0+6,V1-6,EAVE,TOTAL,axis='u',over=0.25); s.walls(-5,5,V0+4,V1-4,0,6.2); s.roof_gable(-5,5,V0+4,V1-4,6.2,9.0,axis='v',over=0.25); s.box(U0+8,U1-8,V1-6,V1-2.5,3.8,4.1,mat='roof'); s.box(U0+8,U1-8,V0+2.5,V0+6,3.8,4.1,mat='roof')
    [s.win(F,t,1.4,1.0,3.8,'arch') for t in (0.3,0.42,0.58,0.7)]; [s.win(Bk,t,1.4,1.0,3.8,'arch') for t in (0.3,0.42,0.58,0.7)]; s.win(F,0.5,2.0,0.2,3.8,'arch'); s.win(Rt,0.5,3.0,0.2,3.8,'door')
    [s.column(u,V1-3.0,0,3.8,0.11,mat='trim') for u in range(-14,15,7)]; s.chimney(U1-12,(V0+V1)/2,7.0,9.2,0.9); s.band(U0+8,U1-8,V0+6,V1-6,4.8,5.2,mat='trim',off=0.08)
    # Stage 5 judge fix: central entry-porch gable and entablature over existing porch columns; cornice/parapet cap band and raised front parapet; sill band and central arched opening aligned on front face; sign/frieze band (lettering not modelled)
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
    s.seg(*_sub(0.04, 0.96), EAVE - 0.06, EAVE + 0.32, mat='wall', off=0.1)  # raised front parapet/false front
    s.seg(*_sub(0.1, 0.9), 0.82, 1.0, mat='trim', off=0.12)  # continuous sill band under arched openings
    s.win(_F, 0.5, 1.15, min(2.55, EAVE - 1.15), min(3.6, EAVE - 0.25), 'arch')  # central arched opening/keystone emphasis
    s.seg(*_sub(0.08, 0.92), min(2.95, EAVE - 0.5), min(3.55, EAVE - 0.08), mat='accent', off=0.13)  # sign/frieze band (lettering not modelled)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 5.2m/total 8.2m from nomination storeys/dimensions + photo proportion (inferred where evidence note says substitute).",photo_credit="NRHP nomination / OHS substitute as noted")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
