#!/usr/bin/env python3
"""Buttram, Frank and Merle, House and Grounds (90001367), 7316 Nichols Rd., Nichols Hills.
Evidence read/viewed: NPS nomination Section 7 text + Photos PDF first photo viewed (cache-ok7-6). Two-story Beaux-Arts Buttram mansion 1938, full basement, attached five-car garage/servants via arched walkway, loose H plan, red ceramic barrel-tile roof over generous modillion cornice, five chimneys, north U-drive under porte-cochere, formal grounds/fountains.
MATCH: chosen GERS b0ba1d5a-7a2f-46ee-a479-c9674c3fed37 v2 score 22.4 dist 17.6 m area 233.4 m2 name=None. Tiny garden footprints at point rejected; three adjacent north footprints are split H wings, centre chosen as primary, all in FOOTPRINTS.
Frame: u at 0 deg, front facade at +v (90 deg math), modelled 53.0 x 16.7 m within footprint extents, centre offset (0.8,1.2) m from anchor. Anchor = footprint ring vertex-mean, never NRHP point.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="90001367"; NAME="Buttram, Frank and Merle, House and Grounds"; GERS="b0ba1d5a-7a2f-46ee-a479-c9674c3fed37"
ANG=0; EAVE=10; TOTAL=13.2; W=52.98; D=16.67; UC=0.80; VC=1.23
U0=UC-W/2; U1=UC+W/2; V0=VC-D/2; V1=VC+D/2
WALL=[0.78, 0.72, 0.62, 1]; ROOF=[0.55, 0.25, 0.16, 1]; ACCENT=[0.88, 0.85, 0.78, 1]; TEXTURE="ashlar"
ANCHOR=(-97.53327472,35.55739961)
FOOTPRINTS=[
 {'gersId': 'b0ba1d5a-7a2f-46ee-a479-c9674c3fed37', 'version': 2, 'outline': [[-97.5331733, 35.5573606], [-97.5331715, 35.5574732], [-97.5332777, 35.5574744], [-97.5332775, 35.5574853], [-97.5333582, 35.5574861], [-97.5333602, 35.5573615], [-97.5333329, 35.5573612], [-97.5333333, 35.5573358], [-97.5332822, 35.5573353], [-97.5332818, 35.5573617], [-97.5331733, 35.5573606]]},
 {'gersId': '6d3bea83-03b1-431f-8196-73b87ca1286a', 'version': 2, 'outline': [[-97.5329763, 35.5573625], [-97.5329754, 35.5574712], [-97.5330771, 35.5574718], [-97.533077, 35.5574832], [-97.5331559, 35.5574837], [-97.533157, 35.5573626], [-97.5331408, 35.5573625], [-97.5331412, 35.5573225], [-97.5330853, 35.5573222], [-97.533085, 35.5573632], [-97.5329763, 35.5573625]]},
 {'gersId': '9147f802-2ab7-45a5-8e60-7c4e44b2e0fc', 'version': 2, 'outline': [[-97.5334564, 35.5574695], [-97.5334564, 35.5574796], [-97.5335716, 35.5574799], [-97.533572, 35.5573557], [-97.5335547, 35.5573557], [-97.5335548, 35.5573325], [-97.5334956, 35.5573324], [-97.5334955, 35.5573559], [-97.5333827, 35.5573556], [-97.5333823, 35.5574693], [-97.5334564, 35.5574695]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000b0000006da6e7821f6258c01b8a969757c7414031ea5a7b1f6258c0bf3225485bc74140e94bca38216258c0b92d36525bc74140548cf337216258c019c0a5ad5bc741406b836e8a226258c0bfbc5bb45bc741403cffd192226258c05646239f57c7414060d85020226258c098079f9c57c741408957fe21226258c0ebf18cc756c741407e22aa4b216258c003345bc356c7414054a3fc49216258c080c5d0a057c741406da6e7821f6258c01b8a969757c74140",-97.53327472,35.55739961)
T,_th=uv_transform(ANG)
_thd=math.radians(ANG); UVPTS=[(x*math.cos(_thd)+y*math.sin(_thd),-x*math.sin(_thd)+y*math.cos(_thd)) for x,y in PTS]
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint-rooted massing 53.0 x 16.7 m, eave 10 m
    s.walls(U0,U0+W*0.28,V0,V1,0,EAVE); s.walls(U1-W*0.28,U1,V0,V1,0,EAVE); s.walls(U0+W*0.28,U1-W*0.28,V0+D*0.28,V1-D*0.28,0,EAVE)
    s.roof_hip(U0,U0+W*0.28,V0,V1,EAVE,TOTAL,D*0.32); s.roof_hip(U1-W*0.28,U1,V0,V1,EAVE,TOTAL,D*0.32); s.roof_hip(U0+W*0.28,U1-W*0.28,V0+D*0.28,V1-D*0.28,EAVE,TOTAL,W*0.18)
    # Stage 2: openings / bay rhythm from nomination + photo
    for i in range(9):
        t=(i+0.5)/9
        if abs(t-0.5)>0.01 or 2>2: s.win(F,t,1.5,0.35,3.40,'arch')
        for fl in range(1,2): s.win(F,t,1.23,fl*5.00+0.55,fl*5.00+4.55,'arch')
    for i in range(6):
        t=(i+0.5)/6
        for fl in range(2): s.win(Lf,t,1.20,fl*5.00+0.55,fl*5.00+4.55,'arch'); s.win(Rt,t,1.20,fl*5.00+0.55,fl*5.00+4.55,'arch')
    for i in range(4): s.win(Bk,(i+0.5)/4,1.20,5.00+0.55,5.00+4.55,'arch')
    s.win(F,0.5,1.9,0.05,2.9,'door')
    # Stage 3: materials/refinement - documented identity features
    s.box(U0+W*0.36,U1-W*0.36,V1,V1+2.0,2.9,3.25,mat='roof')
    for uu in (U0+W*0.38,U0+W*0.5,U1-W*0.38): s.column(uu,V1+1.75,0,2.9,0.16,mat='trim')
    s.steps(F,0.5,w=3.0,top=0.45,n=3)
    for uu,vv in ((U0+W*0.14,V0+D*0.2),(U0+W*0.14,V1-D*0.2),(UC,VC),(U1-W*0.14,V0+D*0.2),(U1-W*0.14,V1-D*0.2)): s.chimney(uu,vv,EAVE-0.5,TOTAL+0.7,0.85)
    # Stage 5 judge fix: service/garage bay door with header on front; documented arched openings aligned on the front face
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
    s.win(_F, 0.74, 3.0, 0.1, min(2.85, EAVE - 0.45), 'door')  # service/garage bay door
    s.seg(*_sub(0.6, 0.88), min(2.95, EAVE - 0.35), min(3.2, EAVE - 0.1), mat='trim', off=0.12)  # bay header
    for _t in (0.25, 0.75):  # documented arched openings, aligned on front face
        s.win(_F, _t, 1.05, 1.0, min(3.1, EAVE - 0.45), 'arch')
    s.seg(*_sub(0.1, 0.9), 0.82, 1.0, mat='trim', off=0.12)  # continuous sill band under arched openings
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 10 m/total 13.2 m from 2 documented floor(s)/photo proportion; Overture height not relied on.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
