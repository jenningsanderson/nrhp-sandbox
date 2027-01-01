#!/usr/bin/env python3
"""Soldani Mansion (82003687), 819 E. Central St., Ponca City.
Evidence: NPS Text+Photos digitized, Section 7 read, photos viewed. Soldani Mansion brick beveled plate glass wide eaves green glazed tile roof Mediterranean porches/chimneys broad eaves tall Palladian windows east/stair music/dining rooms service porch; photo 2-story light stucco/brick low tile roof wraparound porch chimneys.
MATCH: score 39.3 dist 0.7 area 491; accepted. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at -1.8deg from east; model rect u[-15.44,12.8] v[-11.82,11.94] m about anchor; front = +v unless feature code places entrance on an end face (see evidence).
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="82003687"; NAME='Soldani Mansion'; GERS="6d437920-713d-4b0f-8787-68608292729a"
ANG=-1.75; EAVE=7.4; TOTAL=10.2
U0,U1,V0,V1=-15.44,12.8,-11.82,11.94
WALL=[0.8, 0.72, 0.6, 1]; ROOF=[0.42, 0.52, 0.44, 1]; ACCENT=[0.88, 0.84, 0.76, 1]; TEXTURE="stucco"
ANCHOR=(-97.07387811,36.70271704)
FOOTPRINTS=[
 {'gersId': '6d437920-713d-4b0f-8787-68608292729a', 'version': 4, 'outline': [[-97.0738861, 36.7028253], [-97.0739799, 36.7028276], [-97.0739844, 36.7027086], [-97.0740514, 36.7027103], [-97.0740539, 36.7026445], [-97.0739762, 36.7026426], [-97.0739774, 36.7026125], [-97.073763, 36.7026072], [-97.0737599, 36.7026889], [-97.0737358, 36.7026883], [-97.0737334, 36.7027506], [-97.0737532, 36.7027511], [-97.0737517, 36.7027889], [-97.0738873, 36.7027922], [-97.0738861, 36.7028253]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000f00000041c8c38cba4458c09426ef2df6594240edc33016bc4458c0f35c3a41f6594240829a1029bc4458c019cffb5af2594240464e1542bd4458c0fb873e69f25942400aa9914cbd4458c06d1b4641f0594240acebab06bc4458c061e35531f05942402969b40bbc4458c062a1d634ef594240e9297288b84458c092f76008ef5942406690717bb84458c09061bab5f1594240d7625c16b84458c013e4b1b0f1594240dd674b0cb84458c0481f4ebbf35942406c7e575fb84458c030dd7fbff359424090e10c59b84458c0f4be96fcf4594240be45cc91ba4458c023714518f559424041c8c38cba4458c09426ef2df6594240",-97.07387811,36.70271704)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V1),(U0,V0)); Rt=((U1,V0),(U1,V1))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing / Stage 2: openings / Stage 3: materials+features
    s.walls(U0+4,U1-3,V0+4,V1-4,0,EAVE); s.roof_hip(U0+4,U1-3,V0+4,V1-4,EAVE,TOTAL,5.0,over=0.8)
    [s.win(F,t,1.7,h,h+2.4,'arch') for t in (0.28,0.45,0.62,0.8) for h in (1.1,4.7)]; [s.win(Rt,t,1.7,h,h+2.4,'arch') for t in (0.3,0.55,0.8) for h in (1.1,4.7)]; s.win(F,0.54,1.8,0.2,3.3,'arch')
    s.box(U0+2,U1-1,V1-4,V1+0.6,3.8,4.25,mat='roof'); s.box(U1-3,U1+0.6,V0+2,V1+0.6,3.8,4.25,mat='roof'); [s.column(u,V1+0.2,0,3.8,0.14,mat='trim') for u in range(-10,11,5)]; [s.chimney(u,(V0+V1)/2,8.8,11.2,1.0) for u in (U0+7,U1-7)]; s.band(U0+4,U1-3,V0+4,V1-4,6.9,7.4,mat='trim',off=0.1)
    # Stage 5 judge fix: central entry-porch gable and entablature over existing porch columns; documented arched openings aligned on the front face; pilaster/buttress strips at front corners and centre; entry transom light and continuous sill band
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
    for _t in (0.25, 0.75):  # documented arched openings, aligned on front face
        s.win(_F, _t, 1.05, 1.0, min(3.1, EAVE - 0.45), 'arch')
    s.seg(*_sub(0.1, 0.9), 0.82, 1.0, mat='trim', off=0.12)  # continuous sill band under arched openings
    for _t in (0.06, 0.5, 0.94):  # documented pilasters/buttresses/quoins
        s.seg(*_sub(max(0.0, _t - 0.018), min(1.0, _t + 0.018)), 0, _fh - 0.15, mat='trim', off=0.16)
    s.seg(*_sub(0.4, 0.6), min(2.52, EAVE - 0.85), min(2.86, EAVE - 0.5), mat='accent', off=0.13)  # entry transom light
    s.seg(*_sub(0.1, 0.9), 0.82, 1.0, mat='trim', off=0.12)  # sill band
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.4m/total 10.2m from nomination storeys/dimensions + photo proportion (inferred where evidence note says substitute).",photo_credit="NRHP nomination / OHS substitute as noted")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
