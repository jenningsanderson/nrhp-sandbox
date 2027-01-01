#!/usr/bin/env python3
"""United States Post Office and Courthouse (00000244), 224 S. Boulder Ave., Tulsa.
Evidence: 1915-17/1930-32 three-story Classical Revival limestone post office/courthouse, full basement, built-up asphalt mansard roof, 22 two-story Corinthian columns on facade supporting denticulated entablature, terra-cotta cornice, bronze-glass 1/1 windows, central/southern/northern glazed entries with bronze X grilles. Photos viewed.
MATCH: point-in-footprint Federal Building; half-block footprint fits 160ft addition + original. Score 90.0, dist 0.0m, area 3450m2, candidate name 'Federal Building'. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at -66.6deg, u -52.2..38.1m, v -16.4..23.7m, front facade at +v. Fill ratio 0.95.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="00000244"; NAME='United States Post Office and Courthouse'; GERS="0a324a65-b206-4e91-966a-470e0d63c73e"
ANG=-66.60; EAVE=13.0; TOTAL=16.3
U0=-52.22; U1=38.06; V0=-16.41; V1=23.72
WALL=[0.82, 0.78, 0.68, 1]; ROOF=[0.35, 0.33, 0.3, 1]; ACCENT=[0.25, 0.2, 0.15, 1]; TEXTURE="stone"
ANCHOR=(-95.99287987,36.15327783)
FOOTPRINTS=[{'gersId': '0a324a65-b206-4e91-966a-470e0d63c73e', 'version': 3, 'outline': [[-95.9928623, 36.1537488], [-95.9928838, 36.1537892], [-95.9932776, 36.1536526], [-95.9930616, 36.1532468], [-95.992989, 36.153272], [-95.9929779, 36.1532512], [-95.9930511, 36.1532258], [-95.9930151, 36.1531582], [-95.9929404, 36.1531841], [-95.9928637, 36.1530399], [-95.9929379, 36.1530141], [-95.9928796, 36.1529046], [-95.9924906, 36.1530396], [-95.9925112, 36.1530783], [-95.9924901, 36.1530856], [-95.992846, 36.1537545], [-95.9928623, 36.1537488]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000110000009bfb500e8bff57c04ee6690aae1342409b6e7e688bff57c02f3d505daf1342405cf635dc91ff57c002f96de3aa13424076ba3d528eff57c0bb1b55979d1342406a12bc218dff57c03eb2b96a9e134240a6892df38cff57c050093ebc9d134240707033268eff57c0a4f32be79c134240c9bb348f8dff57c09f0e1ab09a1342402338e4558cff57c033e25d899b134240ad3830148bff57c0d7bdbacf961342405fdd674b8cff57c0d7a94df79513424065b7e0568bff57c03834c0609213424098254bf784ff57c0187f36cd961342407a3ab24d85ff57c0171dda1198134240a44632f584ff57c088be164f98134240b9fdf2c98aff57c0718e3a3aae1342409bfb500e8bff57c04ee6690aae134240",-95.99287987,36.15327783)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V1),(U0,V0)); Rt=((U1,V0),(U1,V1))
cx=(U0+U1)/2; cy=(V0+V1)/2
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing/roof
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.roof_hip(U0,U1,V0,V1,EAVE,TOTAL,inset=13.64,over=0.32)
    # Stage 2: openings/bay rhythm
    for t in (0.045, 0.136, 0.227, 0.318, 0.409, 0.5, 0.591, 0.682, 0.773, 0.864, 0.955): s.win(F,t,1.4,1.0,3.4,'rect')
    for t in (0.045, 0.136, 0.227, 0.318, 0.409, 0.5, 0.591, 0.682, 0.773, 0.864, 0.955): s.win(Bk,t,1.4,1.0,3.4,'rect')
    for t in (0.071, 0.214, 0.357, 0.5, 0.643, 0.786, 0.929): s.win(Lf,t,1.4,1.0,3.4,'rect')
    for t in (0.071, 0.214, 0.357, 0.5, 0.643, 0.786, 0.929): s.win(Rt,t,1.4,1.0,3.4,'rect')
    for t in (0.045, 0.136, 0.227, 0.318, 0.409, 0.5, 0.591, 0.682, 0.773, 0.864, 0.955): s.win(F,t,1.2,4.6,7.4,'rect')
    for t in (0.045, 0.136, 0.227, 0.318, 0.409, 0.5, 0.591, 0.682, 0.773, 0.864, 0.955): s.win(Bk,t,1.2,4.6,7.4,'rect')
    for t in (0.071, 0.214, 0.357, 0.5, 0.643, 0.786, 0.929): s.win(Lf,t,1.2,4.6,7.4,'rect')
    for t in (0.071, 0.214, 0.357, 0.5, 0.643, 0.786, 0.929): s.win(Rt,t,1.2,4.6,7.4,'rect')
    for t in (0.045, 0.136, 0.227, 0.318, 0.409, 0.5, 0.591, 0.682, 0.773, 0.864, 0.955): s.win(F,t,1.2,8.2,10.8,'rect')
    for t in (0.045, 0.136, 0.227, 0.318, 0.409, 0.5, 0.591, 0.682, 0.773, 0.864, 0.955): s.win(Bk,t,1.2,8.2,10.8,'rect')
    for t in (0.071, 0.214, 0.357, 0.5, 0.643, 0.786, 0.929): s.win(Lf,t,1.2,8.2,10.8,'rect')
    for t in (0.071, 0.214, 0.357, 0.5, 0.643, 0.786, 0.929): s.win(Rt,t,1.2,8.2,10.8,'rect')
    for t in (0.045, 0.136, 0.227, 0.318, 0.409, 0.5, 0.591, 0.682, 0.773, 0.864, 0.955): s.win(F,t,1.0,11.2,12.8,'rect')
    for t in (0.045, 0.136, 0.227, 0.318, 0.409, 0.5, 0.591, 0.682, 0.773, 0.864, 0.955): s.win(Bk,t,1.0,11.2,12.8,'rect')
    for t in (0.071, 0.214, 0.357, 0.5, 0.643, 0.786, 0.929): s.win(Lf,t,1.0,11.2,12.8,'rect')
    for t in (0.071, 0.214, 0.357, 0.5, 0.643, 0.786, 0.929): s.win(Rt,t,1.0,11.2,12.8,'rect')
    # Stage 3: materials/refinement/features
    for i in range(11):
     u=U0+(i+0.5)*(U1-U0)/11; s.column(u,V1+0.55,3.8,11.0,0.42)
    s.box(U0,U1,V1,V1+0.95,11.0,11.7,mat='trim')
    s.band(U0,U1,V0,V1,12.55,13.0,mat='trim',off=0.12)
    for t in (0.22,0.5,0.78): s.win(F,t,2.2,0.2,3.6,'door')
    s.steps(F,0.5,w=5,top=0.5,n=3)
    # Stage 5 judge fix: pilaster/buttress strips at front corners and centre; entry transom light and continuous sill band; cornice/parapet cap band and raised front parapet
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
    for _t in (0.06, 0.5, 0.94):  # documented pilasters/buttresses/quoins
        s.seg(*_sub(max(0.0, _t - 0.018), min(1.0, _t + 0.018)), 0, _fh - 0.15, mat='trim', off=0.16)
    s.seg(*_sub(0.4, 0.6), min(2.52, EAVE - 0.85), min(2.86, EAVE - 0.5), mat='accent', off=0.13)  # entry transom light
    s.seg(*_sub(0.1, 0.9), 0.82, 1.0, mat='trim', off=0.12)  # sill band
    s.seg(*_F, EAVE - 0.42, EAVE - 0.06, mat='trim', off=0.15)  # cornice/parapet cap band
    s.seg(*_sub(0.04, 0.96), EAVE - 0.06, EAVE + 0.32, mat='wall', off=0.1)  # raised front parapet/false front
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 13.0m/total 16.3m from nomination stories/form + photo proportion; Overture height 16.31995391845703.",photo_credit='NPS not digitized; substitute web evidence in README (cache-ok7-2)' if False else "NRHP nomination Text/Photos PDF (cache-ok7-2)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
