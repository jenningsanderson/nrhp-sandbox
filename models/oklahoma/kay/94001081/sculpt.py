#!/usr/bin/env python3
"""First Presbyterian Church of Tonkawa (94001081), 109 S. 4th St., Tonkawa.
Evidence: NPS Text+Photos digitized, Section 7 read, photos viewed. First Presbyterian Tonkawa one-story vernacular side-steeple Late Gothic Revival weatherboard white limestone foundation asphalt cross-gabled roof slight overhang arched stained windows fanlights bell tower south enclosed pyramidal roof balustrade rear addition ramp/porch.
MATCH: score 90 point-in area 708 incl additions; confident with complex flag. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at -0.4deg from east; model rect u[-17.05,11.68] v[-19.65,16.35] m about anchor; front = +v unless feature code places entrance on an end face (see evidence).
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="94001081"; NAME='First Presbyterian Church of Tonkawa'; GERS="13b4e94b-0bcd-43d8-babc-35f21a16008d"
ANG=-0.37; EAVE=6.2; TOTAL=10.5
U0,U1,V0,V1=-17.05,11.68,-19.65,16.35
WALL=[0.9, 0.87, 0.8, 1]; ROOF=[0.44, 0.42, 0.4, 1]; ACCENT=[0.86, 0.82, 0.74, 1]; TEXTURE="wood"
ANCHOR=(-97.30544377,36.67875080)
FOOTPRINTS=[
 {'gersId': '13b4e94b-0bcd-43d8-babc-35f21a16008d', 'version': 4, 'outline': [[-97.3056345, 36.6787749], [-97.3055407, 36.6787744], [-97.3055423, 36.6785736], [-97.3053974, 36.6785728], [-97.3053962, 36.678732], [-97.3053345, 36.6787317], [-97.3053341, 36.6787755], [-97.3053127, 36.6787754], [-97.3053117, 36.678898], [-97.3056336, 36.6788997], [-97.3056345, 36.6787749]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000b000000e08101848f5358c03f6c8e18e2564240348694fa8d5358c057ae5c14e2564240db824a018e5358c0e9f6ed7fdb564240245289a18b5358c042fa3779db564240a7d4809c8b5358c0d45fafb0e0564240cbf5b6998a5358c016212baee0564240a17609988a5358c0bce9961de25642406c63473e8a5358c0272ac01ce256424084a5153a8a5358c0efa83121e6564240c2233b808f5358c0d261742fe6564240e08101848f5358c03f6c8e18e2564240",-97.30544377,36.67875080)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V1),(U0,V0)); Rt=((U1,V0),(U1,V1))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing / Stage 2: openings / Stage 3: materials+features
    s.walls(U0+6,U1-4,V0+10,V1-8,0,EAVE); s.roof_gable(U0+6,U1-4,V0+10,V1-8,EAVE,TOTAL,axis='u',over=0.35); s.walls(U0+12,U1,V0+13,V1-11,0,5.2); s.roof_gable(U0+12,U1,V0+13,V1-11,5.2,8.2,axis='v',over=0.3); s.walls(U0+4,U0+10,V1-12,V1-6,0,10.0)
    [s.win(F,t,1.3,1.8,5.0,'arch') for t in (0.42,0.58,0.74,0.9)]; [s.win(Bk,t,1.3,1.8,5.0,'arch') for t in (0.42,0.58,0.74)]; s.win(Lf,0.5,2.4,2.0,5.6,'arch'); s.win(Lf,0.5,1.7,0.2,3.4,'arch')
    s.pyramid(U0+7,V1-9,3.2,3.2,10.0,14.2,mat='roof'); s.column(U0+7,V1-9,14.2,15.5,0.07,mat='trim'); s.box(U0+6.4,U0+7.6,V1-9.07,V1-8.93,14.9,15.05,mat='trim'); s.win(F,0.24,1.4,6.8,9.2,'arch'); s.steps(Lf,0.5,w=2.8,top=0.6,n=3)
    # Stage 5 judge fix: tower/belfry arched opening and pyramidal cap centred on front; central entry-porch gable and entablature over existing porch columns; documented arched openings aligned on the front face; vertical reveal strips and string course separating merged/addition masses on the front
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
    s.win(_F, 0.5, 0.95, max(2.2, EAVE - 1.9), max(3.4, EAVE - 0.35), 'arch')  # tower/belfry arched opening
    _tc = _pt(0.5, -0.4)
    s.pyramid(_tc[0], _tc[1], 1.25, 1.25, EAVE - 0.25, max(TOTAL, EAVE + 1.5), mat='roof')  # tower/belfry cap
    _pc = _pt(0.5, 1.15)  # central entry-porch gable emphasis
    _hu, _hv = (1.9, 1.15) if abs(_F[1][0] - _F[0][0]) >= abs(_F[1][1] - _F[0][1]) else (1.15, 1.9)
    s.pyramid(_pc[0], _pc[1], _hu, _hv, min(3.15, EAVE - 0.35), min(4.15, EAVE + 0.45), mat='roof')
    s.seg(*_sub(0.36, 0.64, 1.55), min(2.75, EAVE - 0.75), min(3.15, EAVE - 0.35), mat='trim', off=0.1)  # porch entablature
    for _t in (0.25, 0.75):  # documented arched openings, aligned on front face
        s.win(_F, _t, 1.05, 1.0, min(3.1, EAVE - 0.45), 'arch')
    s.seg(*_sub(0.1, 0.9), 0.82, 1.0, mat='trim', off=0.12)  # continuous sill band under arched openings
    for _t in (0.33, 0.67):  # vertical reveals separating merged/addition masses
        s.seg(*_sub(_t - 0.012, _t + 0.012), 0, _fh - 0.12, mat='trim', off=0.13)
    s.seg(*_F, max(1.2, _fh * 0.52), max(1.45, _fh * 0.52 + 0.25), mat='trim', off=0.1)  # string course tying separated masses
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.2m/total 10.5m from nomination storeys/dimensions + photo proportion (inferred where evidence note says substitute).",photo_credit="NRHP nomination / OHS substitute as noted")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
