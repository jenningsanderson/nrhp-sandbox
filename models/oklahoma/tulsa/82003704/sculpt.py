#!/usr/bin/env python3
"""Holy Family Cathedral, Rectory, and School (82003704), W. 8th St. and S. Boulder Ave., Tulsa.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-ok7-3), except where noted. Holy Family Cathedral (rectory+school also listed, cathedral modelled): Gothic Revival brick cathedral, twin front spires with light-colored spire roofs, rose window, pointed-arch portals/windows, clock gable detail, steep nave roof, side aisles; photos north/east + clock detail.
MATCH: score 56.3 dist 0.9m area 2091 name Holy Family Cathedral; school footprint separate, complex flagged, cathedral only modelled. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 22.2deg from east; model rect u[-40.67,41.99] v[-15.77,18.49] m about anchor; front = +v unless feature code places entrance on an end face.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="82003704"; NAME='Holy Family Cathedral, Rectory, and School'; GERS="48be5c43-b22e-4979-855f-60b15de70982"
ANG=22.16; EAVE=18; TOTAL=48
U0,U1,V0,V1=-40.67,41.99,-15.77,18.49
WALL=[0.58, 0.36, 0.3, 1]; ROOF=[0.42, 0.48, 0.46, 1]; ACCENT=[0.84, 0.8, 0.72, 1]; TEXTURE="brick"
ANCHOR=(-95.99018428,36.14769447)
FOOTPRINTS=[
 {'gersId': '48be5c43-b22e-4979-855f-60b15de70982', 'version': 3, 'outline': [[-95.9897661, 36.1478286], [-95.9897879, 36.1478708], [-95.9898096, 36.1479131], [-95.989794, 36.1479184], [-95.9898216, 36.1479719], [-95.9900747, 36.1478846], [-95.9900866, 36.1479074], [-95.9903069, 36.1478319], [-95.990293, 36.1478053], [-95.9904637, 36.1477471], [-95.9904726, 36.1477641], [-95.9906736, 36.1476962], [-95.9906066, 36.147567], [-95.9905986, 36.1475697], [-95.9905583, 36.1474918], [-95.9904488, 36.1475286], [-95.9904367, 36.1475089], [-95.9904218, 36.14748], [-95.9902925, 36.1475233], [-95.9903058, 36.1475493], [-95.9902943, 36.1475532], [-95.9903071, 36.1475781], [-95.9902407, 36.1476003], [-95.9902298, 36.1475787], [-95.9900355, 36.1476433], [-95.9900122, 36.1475975], [-95.9899406, 36.1476211], [-95.9899769, 36.1476927], [-95.9897214, 36.1477773], [-95.9897505, 36.1478338], [-95.9897661, 36.1478286]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000020000001f000000208ce95358ff57c0ec342d0cec1242407f1e59af58ff57c045042d6eed12424014515d0a59ff57c0329303d1ee124240bbf1eec858ff57c0033d79fdee124240f637b23c59ff57c00e9d43bef0124240354646625dff57c0804af0e1ed1242404dcd2f945dff57c00feb32a1ee1242403320313061ff57c01ce7db27ec1242404b1de4f560ff57c076d6b848eb12424003d8dbc163ff57c0174a8160e9124240622530e763ff57c0ee821cefe9124240ad403e3267ff57c02a5f86b5e7124240ea8c391966ff57c0037cb779e3124240a89dabf765ff57c0b5b05d90e312424002d2a34e65ff57c0ceb6e402e112424032175d8363ff57c0c21c9837e212424086d09c5063ff57c039af5692e1124240b50f1e1263ff57c03468e89fe0124240573ecbf360ff57c0f272220be21242408102942b61ff57c01b063de5e212424093fa57fb60ff57c0c735f405e3124240c8df073161ff57c08b8dd4d6e3124240c36a871a60ff57c09db00e91e412424093a1cfec5fff57c0080bdddbe31242404298dbbd5cff57c09c7cc4f9e51242400669215c5cff57c056bc9179e4124240e37ed12f5bff57c08b598a3fe5124240e95212c85bff57c0d12d2a98e7124240af496d9857ff57c0ac4bd75dea124240c72c7b1258ff57c0281fcc37ec124240208ce95358ff57c0ec342d0cec1242400700000051c3126a61ff57c0e4486760e4124240af66536463ff57c0927e56f4e2124240fda4daa763ff57c07f83f6eae31242409ecd4f1663ff57c0d9107750e4124240cd96074463ff57c097355607e51242409e46b5e361ff57c049ac7b1ae612424051c3126a61ff57c0e4486760e4124240",-95.99018428,36.14769447)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V1),(U0,V0)); Rt=((U1,V0),(U1,V1))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing / Stage 2: openings / Stage 3: materials+features
    s.walls(U0+10,U1-6,V0+8,V1-8,0,EAVE); s.roof_gable(U0+10,U1-6,V0+8,V1-8,EAVE,26,axis='u',over=0.35); s.walls(U0+2,U0+12,V0+2,V0+14,0,30); s.walls(U0+2,U0+12,V1-14,V1-2,0,30)
    [s.win(F,t,1.4,3,11,'arch') for t in (0.3,0.42,0.58,0.7)]; [s.win(Bk,t,1.4,3,11,'arch') for t in (0.3,0.45,0.6,0.75)]; s.win(Lf,0.5,3.2,0.2,7,'arch'); s.win(Lf,0.5,4.2,10,16,'disc')
    s.pyramid(U0+7,V0+8,5,6,30,48); s.pyramid(U0+7,V1-8,5,6,30,48); s.column(U0+7,V0+8,48,50.5,0.08,mat='trim'); s.column(U0+7,V1-8,48,50.5,0.08,mat='trim'); [s.pyramid(U0+7,vy,1.0,1.0,26,32) for vy in (V0+2,V0+14,V1-14,V1-2)]; s.steps(Lf,0.5,w=6,top=1.0,n=5)
    # Stage 5 judge fix: tower/belfry arched opening and pyramidal cap centred on front; vertical reveal strips and string course separating merged/addition masses on the front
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
    for _t in (0.33, 0.67):  # vertical reveals separating merged/addition masses
        s.seg(*_sub(_t - 0.012, _t + 0.012), 0, _fh - 0.12, mat='trim', off=0.13)
    s.seg(*_F, max(1.2, _fh * 0.52), max(1.45, _fh * 0.52 + 0.25), mat='trim', off=0.1)  # string course tying separated masses
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 18m/total 48m from nomination storeys/dimensions + photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
