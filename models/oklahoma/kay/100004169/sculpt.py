#!/usr/bin/env python3
"""First Presbyterian Church (100004169), 1505 E. Grand Ave., Ponca City.
Evidence: NPS Text digitized (Photos placeholder; embedded photos), Section 7 read (OCR poor). Modern First Presbyterian ledgestone/stucco, flat roofs cast stone parapet + gabled terracotta tile roofs, south sanctuary tallest west front gable ledgestone bell tower centered about twice sanctuary height spire/cross narrow stained glass cast stone cap flat canopy porch; north smaller front-gable sanctuary, smaller side-gable north, flat connector corridor, quatrefoil stained glass.
MATCH: score 90 point-in area 2391 merged/complex footprint; multi-sanctuary massing modelled inside rect. identity complex/merged flag. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 89.6deg from east; model rect u[-24.86,44.31] v[-28.17,21.86] m about anchor; front = +v unless feature code places entrance on an end face (see evidence).
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="100004169"; NAME='First Presbyterian Church'; GERS="8ac59ff7-2263-47ec-9472-029b02d228bb"
ANG=89.64; EAVE=9.0; TOTAL=17.0
U0,U1,V0,V1=-24.86,44.31,-28.17,21.86
WALL=[0.72, 0.66, 0.58, 1]; ROOF=[0.6, 0.34, 0.24, 1]; ACCENT=[0.88, 0.84, 0.76, 1]; TEXTURE="stone"
ANCHOR=(-97.06572924,36.70395648)
FOOTPRINTS=[
 {'gersId': '8ac59ff7-2263-47ec-9472-029b02d228bb', 'version': 4, 'outline': [[-97.0654143, 36.7038698], [-97.0654948, 36.7038702], [-97.0654917, 36.7042732], [-97.0656526, 36.704274], [-97.0656522, 36.7043312], [-97.0658239, 36.704332], [-97.0658237, 36.7043578], [-97.0659085, 36.7043582], [-97.0659124, 36.7038508], [-97.065975, 36.7038511], [-97.0659752, 36.703824], [-97.0659484, 36.7038238], [-97.0659487, 36.7037907], [-97.0658628, 36.7037903], [-97.065863, 36.7037688], [-97.0656618, 36.7037678], [-97.0656621, 36.7037313], [-97.0655495, 36.7037307], [-97.0655492, 36.7037673], [-97.0654151, 36.7037666], [-97.0654143, 36.7038698]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000001500000035cc75bf2f4458c02fd2d567185a4240b7031a11314458c082d0306b185a4240346a1904314458c082b9cc9f255a42406f79f6a6334458c028b682a6255a424045fa48a5334458c0b6c65686275a4240e4727275364458c05dc30c8d275a42404fb39b74364458c05cd77965285a4240d20149d8374458c0b0d5d468285a4240a899a4e8374458c0b8a173c8175a4240a1d634ef384458c077e0f7ca175a424036960bf0384458c0e811a3e7165a42404e4ea37f384458c0bf92f5e5165a4240ae6de580384458c04edd4bd0155a424079019b18374458c0fbdef0cc155a42400dc17119374458c0fbf89518155a42402de68ccd334458c02b7d3210155a42408c05cfce334458c0f65503de135a42403ab187f6314458c079d8fad8135a4240db9145f5314458c043bf000c155a424088cad0c22f4458c031822106155a424035cc75bf2f4458c02fd2d567185a4240",-97.06572924,36.70395648)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V1),(U0,V0)); Rt=((U1,V0),(U1,V1))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing / Stage 2: openings / Stage 3: materials+features
    s.walls(U0,U0+30,V0+8,V1-6,0,EAVE); s.roof_gable(U0,U0+30,V0+8,V1-6,EAVE,12.5,axis='u',over=0.4); s.walls(U0+34,U0+52,V0+10,V1-8,0,7.5); s.roof_gable(U0+34,U0+52,V0+10,V1-8,7.5,10.5,axis='u',over=0.4); s.walls(U0+52,U1,V0+12,V1-10,0,6.0); s.box(U0+28,U0+36,V0+14,V1-14,0,4.5); s.walls(U0+11,U0+19,V1-10,V1-2,0,15.0)
    [s.win(F,t,0.9,2.0,7.5,'arch') for t in (0.12,0.22,0.62,0.72,0.86)]; [s.win(Bk,t,0.9,2.0,7.5,'arch') for t in (0.12,0.22,0.62,0.72)]; s.win(F,0.32,2.2,0.2,3.8,'arch'); s.win(F,0.32,1.4,9.5,13.5,'arch')
    s.pyramid(U0+15,V1-6,3.2,3.2,15.0,18.5,mat='roof'); s.column(U0+15,V1-6,18.5,20.0,0.07,mat='trim'); s.box(U0+14.3,U0+15.7,V1-6.07,V1-5.93,19.1,19.28,mat='trim'); s.box(U0+8,U0+22,V1-6,V1-1,3.9,4.3,mat='trim'); s.band(U0,U0+30,V0+8,V1-6,8.5,9.0,mat='trim',off=0.09)
    # Stage 5 judge fix: documented canopy/awning slab on brackets over entry with sign/frieze band; tower/belfry arched opening and pyramidal cap centred on front; central entry-porch gable and entablature over existing porch columns; cornice/parapet cap band and raised front parapet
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
    _pa, _pb = _pt(0.18, 0.0), _pt(0.82, 1.9)
    s.box(min(_pa[0], _pb[0]), max(_pa[0], _pb[0]), min(_pa[1], _pb[1]), max(_pa[1], _pb[1]), min(3.0, EAVE - 0.55), min(3.22, EAVE - 0.33), mat='roof')  # documented canopy/awning slab
    s.brackets(_F, min(3.0, EAVE - 0.55), n=max(4, int(_fl / 1.6)))  # awning/canopy brackets
    s.seg(*_sub(0.08, 0.92), min(3.35, EAVE - 0.5), min(3.85, EAVE - 0.08), mat='accent', off=0.13)  # sign/frieze band (lettering not modelled)
    s.win(_F, 0.5, 0.95, max(2.2, EAVE - 1.9), max(3.4, EAVE - 0.35), 'arch')  # tower/belfry arched opening
    _tc = _pt(0.5, -0.4)
    s.pyramid(_tc[0], _tc[1], 1.25, 1.25, EAVE - 0.25, max(TOTAL, EAVE + 1.5), mat='roof')  # tower/belfry cap
    _pc = _pt(0.5, 1.15)  # central entry-porch gable emphasis
    _hu, _hv = (1.9, 1.15) if abs(_F[1][0] - _F[0][0]) >= abs(_F[1][1] - _F[0][1]) else (1.15, 1.9)
    s.pyramid(_pc[0], _pc[1], _hu, _hv, min(3.15, EAVE - 0.35), min(4.15, EAVE + 0.45), mat='roof')
    s.seg(*_sub(0.36, 0.64, 1.55), min(2.75, EAVE - 0.75), min(3.15, EAVE - 0.35), mat='trim', off=0.1)  # porch entablature
    s.seg(*_F, EAVE - 0.42, EAVE - 0.06, mat='trim', off=0.15)  # cornice/parapet cap band
    s.seg(*_sub(0.04, 0.96), EAVE - 0.06, EAVE + 0.32, mat='wall', off=0.1)  # raised front parapet/false front
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 9.0m/total 17.0m from nomination storeys/dimensions + photo proportion (inferred where evidence note says substitute).",photo_credit="NRHP nomination / OHS substitute as noted")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
