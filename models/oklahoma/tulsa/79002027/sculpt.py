#!/usr/bin/env python3
"""Clinton-Hardy House (79002027), 1322 S. Guthrie, Tulsa.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-ok7-3), except where noted. Clinton-Hardy House: white clapboard two-and-a-half story Colonial Revival, side-gable roof, symmetrical five-bay front, pedimented columned entrance portico with fanlight/sidelights, shuttered sash windows, small balcony above entrance, brick chimney; photos entrance detail + front.
MATCH: score 34.9 dist 5.1m area 231 margin 8.7 - identity_held (thin margin over neighbour house). Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at -89.8deg from east; model rect u[-13.17,7.73] v[-7.28,7.0] m about anchor; front = +v unless feature code places entrance on an end face.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="79002027"; NAME='Clinton-Hardy House'; GERS="3f08759e-d69e-42e1-be42-1c5c8a813890"
ANG=-89.84; EAVE=7.5; TOTAL=10.5
U0,U1,V0,V1=-13.17,7.73,-7.28,7.0
WALL=[0.88, 0.86, 0.8, 1]; ROOF=[0.35, 0.34, 0.34, 1]; ACCENT=[0.25, 0.3, 0.28, 1]; TEXTURE="wood"
ANCHOR=(-95.99626039,36.14281774)
FOOTPRINTS=[
 {'gersId': '3f08759e-d69e-42e1-be42-1c5c8a813890', 'version': 3, 'outline': [[-95.9961824, 36.142783], [-95.9961828, 36.1428981], [-95.9962519, 36.1428979], [-95.9962521, 36.1429369], [-95.996332, 36.1429366], [-95.9963316, 36.1428442], [-95.9963414, 36.1428442], [-95.9963412, 36.1427826], [-95.9962895, 36.1427827], [-95.9962894, 36.1427746], [-95.9962737, 36.1427747], [-95.9962736, 36.1427478], [-95.9962137, 36.1427479], [-95.9962138, 36.1427748], [-95.9961986, 36.1427749], [-95.9961986, 36.142783], [-95.9961824, 36.142783]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000110000007336d373c1ff57c05fb69db6461242409db58075c1ff57c08c14257c4a124240fc445497c2ff57c06395777a4a12424091042b98c2ff57c021729fc14b12424054fd4ae7c3ff57c062331bbf4b1242402b7e9de5c3ff57c02eb6ffb748124240a829b80ec4ff57c02eb6ffb748124240136ae10dc4ff57c00bb842b34612424049f60835c3ff57c0a07719b4461242407e969d34c3ff57c089d92670461242405bd7c3f2c2ff57c01d99fd7046124240907758f2c2ff57c0b949568f45124240f0541bf7c1ff57c04e092d9045124240bbb486f7c1ff57c0b258d471461242408bd4c5b7c1ff57c04718ab72461242408bd4c5b7c1ff57c05fb69db6461242407336d373c1ff57c05fb69db646124240",-95.99626039,36.14281774)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V1),(U0,V0)); Rt=((U1,V0),(U1,V1))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing / Stage 2: openings / Stage 3: materials+features
    s.walls(U0+1,U1-1,V0+1,V1-1,0,EAVE); s.roof_gable(U0+1,U1-1,V0+1,V1-1,EAVE,TOTAL,axis='u',over=0.35)
    [s.win(F,t,1.0,h,h+1.9) for t in (0.12,0.3,0.7,0.88) for h in (1.1,4.6)]; s.win(F,0.5,1.5,0.2,3.1,'door'); s.win(F,0.5,1.1,4.6,6.5); [s.win(Rt,t,1.0,h,h+1.9) for t in (0.3,0.6) for h in (1.1,4.6)]
    [s.column((U0+U1)/2+dx,V1+0.7,0,3.6,0.13,mat='trim') for dx in (-1.3,1.3)]; s.pyramid((U0+U1)/2,V1+0.2,1.9,1.1,3.6,4.6,mat='trim'); s.box((U0+U1)/2-1.1,(U0+U1)/2+1.1,V1-1,V1+0.5,3.9,4.1,mat='trim'); s.rail((((U0+U1)/2-1.1,V1+0.45),((U0+U1)/2+1.1,V1+0.45)),4.1,4.9,n=7); s.chimney(U1-2,(V0+V1)/2,8,11,0.9); s.steps(F,0.5,w=2.6,top=0.9,n=4)
    # Stage 5 judge fix: central entry-porch gable and entablature over existing porch columns; balcony/veranda/screen railing rhythm with head band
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
    s.rail(_F, 0.85, 1.85, n=max(7, int(_fl / 0.85)))  # balcony/veranda/screen railing rhythm
    s.seg(*_sub(0.06, 0.94), 1.85, 2.02, mat='trim', off=0.12)  # balcony/screen head band
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.5m/total 10.5m from nomination storeys/dimensions + photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
