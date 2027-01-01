#!/usr/bin/env python3
"""American Legion Hut (06000798), Tehlequah City Park, jct. of E Shawnee St. and N. Brookside Ave., Oklahoma.
Evidence: 1937 WPA American Legion Hut, rectangular native stone, side-gabled asphalt roof exposed rafters, stone entry porch front-gabled soldier-arch keystone, 1/1 + 4/1 ribbon windows stone sills/headers, stepped stone chimney north, rear cinder-block addition. Photos p1 front/p3 rear viewed.
Match: score34.8 dist5.2m area292 margin27.5; includes rear addition. Anchor=footprint ring vertex-mean, never NRHP point.
Frame: u width 21.98m at 85.6deg, v depth 19.26m, front facade at +v, centre offset (-1.54,-3.93).
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="06000798"; NAME='American Legion Hut'; GERS="8a950e00-5396-4b00-8fe7-b99aa5a0ea9d"
ANG=85.6; EAVE=4.6; TOTAL=6.8; W=21.98; D=19.26; CU=-1.54; CV=-3.93
WALL=[0.58, 0.48, 0.38, 1]; ROOF=[0.36, 0.34, 0.32, 1]; ACCENT=[0.85, 0.8, 0.7, 1]; TEXTURE="stone"
ANCHOR=(-94.96790005,35.91345562)
FOOTPRINTS=[{"gersId": "8a950e00-5396-4b00-8fe7-b99aa5a0ea9d", "version": 2, "outline": [[-94.9679423, 35.9134459], [-94.9679725, 35.9133826], [-94.9678198, 35.9133349], [-94.9677432, 35.9134955], [-94.9678959, 35.9135432], [-94.9679205, 35.9134917], [-94.9679422, 35.9134985], [-94.967964, 35.9134527], [-94.9679423, 35.9134459]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000900000090ba42c4f2bd57c0289595cbebf441405abbed42f3bd57c023de95b8e9f44140f65a75c2f0bd57c0d1e57228e8f441404abb2c81efbd57c087c5a86bedf44140ae1ba501f2bd57c0d9bdcbfbeef441403128d368f2bd57c06f55c84bedf44140c55ad7c3f2bd57c0f838d384edf4414024ed461ff3bd57c0b178a004ecf4414090ba42c4f2bd57c0289595cbebf44140",-94.96790005,35.91345562)
T,_th=uv_transform(ANG)
U0,U1,V0,V1=CU-W/2,CU+W/2,CV-D/2,CV+D/2
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.roof_gable(U0,U1,V0,V1,EAVE,TOTAL,axis="u",over=0.45)
    # Stage 2: openings/features (bay rhythm from evidence)
    for t in [0.1, 0.3, 0.5, 0.7, 0.9]:  # front floor 1
        if abs(t-0.5)>0.6/5: s.win(F,t,1.05,0.95,4.05)
    for t in [0.25, 0.75]: s.win(Lf,t,0.95,0.95,4.05); s.win(Rt,t,0.95,0.95,4.05)  # sides floor 1
    for t in [0.25, 0.75]: s.win(Bk,t,0.95,0.95,4.05)  # rear floor 1
    s.win(F,0.5,1.25,0.12,2.7,'door')  # main entry
    # Stage 3: materials/refinement + documented features
    s.box(CU-10.11,CU+10.11,V1,V1+1.9,0,0.22,mat="trim")  # porch deck
    s.box(CU-10.11,CU+10.11,V1,V1+2.0,2.92,3.1,mat="roof")  # porch roof tier 1
    for i in range(7): s.column(CU-10.11+20.22*(i+0.5)/7,V1+1.75,0.0,2.92,0.11,mat="trim")
    s.chimney(3.96,-3.93,3.9999999999999996,7.55,0.75,mat="wall")
    s.steps(F,0.5,w=2.6,top=0.65,n=4)
    # Stage 5 judge fix: central entry-porch gable and entablature over existing porch columns; ribbon/clerestory glazing band across front; entry transom light and continuous sill band
    import math as _math
    _F = F; _Bk = Bk
    _fm = ((_F[0][0] + _F[1][0]) / 2, (_F[0][1] + _F[1][1]) / 2)
    _bm = ((_Bk[0][0] + _Bk[1][0]) / 2, (_Bk[0][1] + _Bk[1][1]) / 2)
    _c = ((_fm[0] + _bm[0]) / 2, (_fm[1] + _bm[1]) / 2)
    _ox, _oy = _fm[0] - _c[0], _fm[1] - _c[1]
    _ol = _math.hypot(_ox, _oy) or 1.0; _ox, _oy = _ox / _ol, _oy / _ol
    _fl = _math.hypot(_F[1][0] - _F[0][0], _F[1][1] - _F[0][1]) or 6.0
    def _pt(t, off=0.0):
        return (_F[0][0] + (_F[1][0] - _F[0][0]) * t + _ox * off,
                _F[0][1] + (_F[1][1] - _F[0][1]) * t + _oy * off)
    def _sub(t0, t1, off=0.0):
        return (_pt(t0, off), _pt(t1, off))
    _pc = _pt(0.5, 1.15)  # central entry-porch gable emphasis
    _hu, _hv = (1.9, 1.15) if abs(_F[1][0] - _F[0][0]) >= abs(_F[1][1] - _F[0][1]) else (1.15, 1.9)
    s.pyramid(_pc[0], _pc[1], _hu, _hv, min(3.15, EAVE - 0.35), min(4.15, EAVE + 0.45), mat='roof')
    s.seg(*_sub(0.36, 0.64, 1.55), min(2.75, EAVE - 0.75), min(3.15, EAVE - 0.35), mat='trim', off=0.1)  # porch entablature
    s.win(_F, 0.5, max(2.4, _fl * 0.72), max(1.7, EAVE - 1.35), max(2.3, EAVE - 0.75), 'rect')  # ribbon/clerestory glazing band
    s.seg(*_sub(0.4, 0.6), min(2.52, EAVE - 0.85), min(2.86, EAVE - 0.5), mat='accent', off=0.13)  # entry transom light
    s.seg(*_sub(0.1, 0.9), 0.82, 1.0, mat='trim', off=0.12)  # sill band
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.6m/total 6.8m from nomination form, story count and photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
