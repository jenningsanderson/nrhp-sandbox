#!/usr/bin/env python3
"""Electric Park Pavilion (76001563), 300 S. Main, Blackwell.
Evidence: NPS Text+Photos digitized, Section 7 read, night photos viewed. 1912-13 Spanish Electric Park Pavilion brick/stucco main ~80x160ft rear addition 40x60ft kitchen ribbed dome center arched openings arcade wall-top lighting; long low pavilion central dome arched bays.
MATCH: score 90 point-in area 2740 merged/too-big vs main+addition ~1411m2; pavilion+dome modelled inside rect subset. identity merged flag. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at -89.7deg from east; model rect u[-41.83,32.95] v[-19.4,20.67] m about anchor; front = +v unless feature code places entrance on an end face (see evidence).
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="76001563"; NAME='Electric Park Pavilion'; GERS="70dda86d-cd7b-4567-8f63-373ecd1ffdc5"
ANG=-89.66; EAVE=6.5; TOTAL=13.5
U0,U1,V0,V1=-41.83,32.95,-19.4,20.67
WALL=[0.8, 0.72, 0.6, 1]; ROOF=[0.62, 0.38, 0.28, 1]; ACCENT=[0.88, 0.84, 0.76, 1]; TEXTURE="stucco"
ANCHOR=(-97.28204205,36.80167650)
FOOTPRINTS=[
 {'gersId': '70dda86d-cd7b-4567-8f63-373ecd1ffdc5', 'version': 4, 'outline': [[-97.2822598, 36.8016879], [-97.2822437, 36.801688], [-97.2822414, 36.8013775], [-97.281808, 36.8013795], [-97.2818095, 36.8015848], [-97.281854, 36.8015846], [-97.2818575, 36.8020558], [-97.2822625, 36.8020539], [-97.2822598, 36.8016879]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000090000006f7e688b105258c0a90c88b59d6642402140e147105258c03ecc5eb69d664240f2a43b3e105258c00820b5899366424013f06b24095258c0a9177c9a93664240ef8cb62a095258c0407caa549a664240cb0f5ce5095258c016fdfc529a66424078280af4095258c09748b3c3a9664240c898bb96105258c08b10c3b3a96642406f7e688b105258c0a90c88b59d664240",-97.28204205,36.80167650)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V1),(U0,V0)); Rt=((U1,V0),(U1,V1))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing / Stage 2: openings / Stage 3: materials+features
    s.walls(U0+8,U1-8,V0+7,V1-7,0,EAVE); s.roof_hip(U0+8,U1-8,V0+7,V1-7,EAVE,9.0,10.0,over=0.4); s.walls(U1-14,U1-2,V0+11,V1-11,0,4.8); s.cyl((U0+U1)/2,(V0+V1)/2,7.5,6.5,9.2,mat='trim')
    [s.win(F,t,2.2,0.8,5.2,'arch') for t in (0.18,0.3,0.42,0.58,0.7,0.82)]; [s.win(Bk,t,2.2,0.8,5.2,'arch') for t in (0.18,0.3,0.42,0.58,0.7,0.82)]; s.win(F,0.5,3.2,0.4,5.6,'arch')
    s.cone((U0+U1)/2,(V0+V1)/2,7.8,9.2,13.5,mat='roof'); s.column((U0+U1)/2,(V0+V1)/2,13.5,14.6,0.09,mat='trim'); s.band(U0+8,U1-8,V0+7,V1-7,6.0,6.5,mat='trim',off=0.09)
    # Stage 5 judge fix: sill band and central arched opening aligned on front face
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
    s.seg(*_sub(0.1, 0.9), 0.82, 1.0, mat='trim', off=0.12)  # continuous sill band under arched openings
    s.win(_F, 0.5, 1.15, min(2.55, EAVE - 1.15), min(3.6, EAVE - 0.25), 'arch')  # central arched opening/keystone emphasis
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.5m/total 13.5m from nomination storeys/dimensions + photo proportion (inferred where evidence note says substitute).",photo_credit="NRHP nomination / OHS substitute as noted")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
