#!/usr/bin/env python3
"""St. John Vianney Training School for Girls (83002139), 4001 E. 101st St., Tulsa.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-ok7-3), except where noted. St. John Vianney Training School: three-story red brick+limestone simplified Jacobethan Revival, T-plan east-west axis, central entrance tower with cross + arched openings, grouped sash windows, stone coping, chapel wing + gym/convent additions (complex); photo front facing NW + chapel wing.
MATCH: score 90 point-in-footprint but area only 376 - footprint is a fragment of the large school complex, too-small/complex identity_held; central tower block modelled within frame. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 1.0deg from east; model rect u[-13.61,12.47] v[-10.31,9.11] m about anchor; front = +v unless feature code places entrance on an end face.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="83002139"; NAME='St. John Vianney Training School for Girls'; GERS="d6889eee-d93d-415e-9ac8-b24c4dc57e1e"
ANG=0.97; EAVE=12; TOTAL=17
U0,U1,V0,V1=-13.61,12.47,-10.31,9.11
WALL=[0.42, 0.24, 0.2, 1]; ROOF=[0.34, 0.33, 0.33, 1]; ACCENT=[0.84, 0.8, 0.72, 1]; TEXTURE="brick"
ANCHOR=(-95.93731830,36.01788018)
FOOTPRINTS=[
 {'gersId': 'd6889eee-d93d-415e-9ac8-b24c4dc57e1e', 'version': 4, 'outline': [[-95.9374711, 36.0179605], [-95.9374674, 36.0177848], [-95.9373038, 36.0177871], [-95.937306, 36.0178912], [-95.93718, 36.017893], [-95.9371815, 36.0179645], [-95.9374711, 36.0179605]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000070000007ddcc886fffb57c0560f98874c0242403c044477fffb57c0d62eb7c546024240a8da13c9fcfb57c0356502d9460242400e164ed2fcfb57c06f7143424a024240c79dd2c1fafb57c0e6e95c514a024240a33a1dc8fafb57c097fe25a94c0242407ddcc886fffb57c0560f98874c024240",-95.93731830,36.01788018)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V1),(U0,V0)); Rt=((U1,V0),(U1,V1))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing / Stage 2: openings / Stage 3: materials+features
    s.walls(U0,U1,V0+3,V1-3,0,EAVE); s.box(U0,U1,V0+3,V1-3,EAVE,EAVE+0.5,mat='roof'); s.walls((U0+U1)/2-3.5,(U0+U1)/2+3.5,V1-6,V1,0,15)
    [s.win(F,t,1.2,h,h+2.1) for t in (0.1,0.24,0.76,0.9) for h in (1.4,5.2,9.0)]; s.win(F,0.5,2.0,0.2,3.8,'arch'); s.win(F,0.5,1.6,6,10,'arch'); s.win(F,0.5,1.4,11.5,14.2,'arch')
    s.pyramid((U0+U1)/2,V1-3,3.6,3.2,15,17.5); s.column((U0+U1)/2,V1-3,17.5,19.2,0.07,mat='trim'); s.box((U0+U1)/2-0.7,(U0+U1)/2+0.7,V1-3.08,V1-2.92,18.3,18.5,mat='trim'); s.band(U0,U1,V0+3,V1-3,11.4,12.0,mat='trim',off=0.1); s.steps(F,0.5,w=4,top=0.9,n=4)
    # Stage 5 judge fix: tower/belfry arched opening and pyramidal cap centred on front; documented arched openings aligned on the front face; vertical reveal strips and string course separating merged/addition masses on the front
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
    for _t in (0.25, 0.75):  # documented arched openings, aligned on front face
        s.win(_F, _t, 1.05, 1.0, min(3.1, EAVE - 0.45), 'arch')
    s.seg(*_sub(0.1, 0.9), 0.82, 1.0, mat='trim', off=0.12)  # continuous sill band under arched openings
    for _t in (0.33, 0.67):  # vertical reveals separating merged/addition masses
        s.seg(*_sub(_t - 0.012, _t + 0.012), 0, _fh - 0.12, mat='trim', off=0.13)
    s.seg(*_F, max(1.2, _fh * 0.52), max(1.45, _fh * 0.52 + 0.25), mat='trim', off=0.1)  # string course tying separated masses
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 12m/total 17m from nomination storeys/dimensions + photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
